"""Optional native GIF replay of integrated Metro, using observed stops only."""
from __future__ import annotations

from io import BytesIO
from pathlib import Path
import xml.etree.ElementTree as ET

from .compact_profile import COLOURS
from .network_profile import render_network

SVG = "{http://www.w3.org/2000/svg}"
ET.register_namespace("", SVG)


def frame_svg(svg: str, week: int, *, layout="compact", theme="midnight") -> bytes:
    if layout not in ("compact", "mobile") or theme not in COLOURS:
        raise ValueError("Unknown layout or theme")
    last = 15 if layout == "mobile" else 52
    if type(week) is not int or not 0 <= week <= last:
        raise ValueError("Replay week outside window")
    root = ET.fromstring(svg)
    if root.get("data-design") != "network":
        raise ValueError("Expected integrated Metro SVG")
    t = COLOURS[theme]
    recent = {}
    for node in root.iter():
        cls = node.get("class")
        index = node.get("data-week")
        if cls == "network-track" and int(node.get("data-to-week")) > week:
            node.set("visibility", "hidden")
        elif cls in ("network-station", "network-interchange", "shared-week-band", "network-day") and index is not None:
            if int(index) > week:
                node.set("visibility", "hidden")
            elif cls == "network-station":
                name = node.get("data-repo")
                if name not in recent or int(index) > int(recent[name].get("data-week")):
                    recent[name] = node
    # Mark only a last observed station; never interpolate fictitious events.
    for name,node in recent.items():
        x,y = float(node.get("data-x")),float(node.get("data-y"))
        colour = t["routes"][int(node.get("data-route-index"))]
        group = ET.SubElement(root, SVG+"g", {"class":"network-train", "data-repo":name,
                              "data-week":node.get("data-week")})
        ET.SubElement(group, SVG+"rect", {"x":str(x-6), "y":str(y-5), "width":"12",
            "height":"10","rx":"3","fill":colour,"stroke":t["surface"],"stroke-width":"1.4"})
        for dx in (-3,1):
            ET.SubElement(group, SVG+"rect", {"x":str(x+dx),"y":str(y-2.5),
                "width":"2.5","height":"3","rx":".5","fill":t["bg"]})
    # Header metrics refer to the full snapshot, not the elapsed frame.
    width = int(root.get("width"))
    ET.SubElement(root, SVG+"text", {"x":str(width/2),"y":"17","text-anchor":"middle",
        "font-family":"DejaVu Sans,Arial,sans-serif","font-size":"9","fill":t["muted"]}).text = (
        f"REPLAY {week+1:02d}/{last+1} WEEKS · HEADER TOTALS = FULL WINDOW")
    return ET.tostring(root, encoding="utf-8")


def render_gif(raw: dict, target: Path, *, layout="compact", theme="midnight",
               frames: int | None = None, duration_ms: int = 150) -> Path:
    """Rasterise chronological SVG frames with optional existing dependencies."""
    try:
        import cairosvg
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError('Install the optional animation extra: pip install -e ".[animation]"') from exc
    if layout not in ("compact", "mobile"):
        raise ValueError("Unknown layout")
    last = 15 if layout == "mobile" else 52
    frames = frames if frames is not None else min(last+1, 27)
    if type(frames) is not int or not 8 <= frames <= last+1 or not 65 <= duration_ms <= 1000:
        raise ValueError("Invalid frame count or duration")
    svg = render_network(raw, layout=layout, theme=theme)
    weeks = sorted({round(i*last/(frames-1)) for i in range(frames)})
    width = 460 if layout == "mobile" else 850
    images = []
    for week in weeks:
        png = cairosvg.svg2png(bytestring=frame_svg(svg, week, layout=layout, theme=theme), output_width=width)
        with Image.open(BytesIO(png)) as im:
            images.append(im.convert("RGB"))
    palette = images[-1].quantize(colors=96, method=Image.Quantize.FASTOCTREE)
    prepared = [im.quantize(palette=palette, dither=Image.Dither.NONE) for im in images]
    durations = [duration_ms]*len(prepared)
    durations[-1] = 2200
    buf = BytesIO()
    prepared[0].save(buf, format="GIF", save_all=True, append_images=prepared[1:],
                     duration=durations, loop=0, disposal=2, optimize=True)
    if buf.tell() > 3_000_000:
        raise ValueError("GIF exceeds 3 MB; use fewer frames")
    target = Path(target)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(buf.getvalue())
    return target
