"""Script-free animated edition of the integrated desktop Metro SVG.

Works on the rendered SVG's own data attributes, so reviewed images can be
corrected and animated without their raw snapshot. Recorded counts, dates and
station positions are never altered. Trains illustrate routes; they pause only
at observed stations and never add one.
"""
from __future__ import annotations

from html import unescape
import re
import xml.etree.ElementTree as ET

from .compact_profile import COLOURS
from .contribution_calendar import contribution_intensity

LOOP_SECONDS = 16
MAX_STOPS = 8
MOTION_DESC = (" Animation is illustrative: trains shuttle along observed tracks and pause only at observed"
               " stations. Their position, direction and speed between stations do not represent activity."
               " The moving calendar highlight is a reading aid and is not synchronised with the trains.")
MOTION_NOTE = "Trains are illustrative · only stations mark observed activity"

# Weekly columns are 19 units apart, which limits month labels to 15 units.
TEXT_SIZES = {"metric": 20, "tag": 16, "label": 17, "name": 18, "month": 15}


def _root(svg: str, theme: str) -> ET.Element:
    if theme not in COLOURS:
        raise ValueError("Unknown theme")
    root = ET.fromstring(svg)
    if root.get("data-design") != "network":
        raise ValueError("Expected integrated Metro SVG")
    return root


def _desktop_root(svg: str, theme: str) -> ET.Element:
    root = _root(svg, theme)
    if root.get("width") != "1360":
        raise ValueError("Only the 53-week desktop layout is supported")
    return root


def _routes(root: ET.Element) -> dict[str, list[tuple[int, float, float, int]]]:
    """Observed (week, x, y, route index) stations by repository, in week order."""
    routes: dict[str, list[tuple[int, float, float, int]]] = {}
    for node in root.iter():
        if node.get("class") == "network-station":
            routes.setdefault(node.get("data-repo"), []).append(
                (int(node.get("data-week")), float(node.get("data-x")),
                 float(node.get("data-y")), int(node.get("data-route-index"))))
    return {name: sorted(stations) for name, stations in routes.items()}


def correct_shades(svg: str, *, theme: str) -> str:
    """Recompute reported day colours from the counts recorded in the SVG."""
    root = _root(svg, theme)
    counts = sorted(int(node.get("data-count")) for node in root.iter()
                    if node.get("data-calendar-status") == "reported" and node.get("data-count") != "0")
    greens = COLOURS[theme]["greens"]

    def shade(match):
        level = contribution_intensity(int(match[2]), counts)
        return f"{match[1]}{greens[level-1]}{match[4]}" if level else match[0]

    return re.sub(r'(<rect class="network-day"[^>]* data-count="(\d+)" data-calendar-status="reported"'
                  r'[^>]* fill=")([^"]+)(")', shade, svg)


def enlarge_text(svg: str, *, theme: str) -> str:
    """Raise small desktop text; move labels and legend swatches, never data."""
    routes = _routes(_desktop_root(svg, theme))
    for kind, size in TEXT_SIZES.items():
        svg = re.sub(rf"(\.{kind}\{{font-size:)\d+px", rf"\g<1>{size}px", svg)
    svg = re.sub(r'(<text x="[\d.]+" y=")69\.00"', r'\g<1>73.00"', svg)
    # Calendar headings sit close above the month labels, so they grow less.
    svg = re.sub(r'(<text x="[\d.]+" y=")105\.00" class="tag"', r'\g<1>103.00" class="tag" style="font-size:14px"', svg)
    swatch = iter(range(4))
    svg = re.sub(r'<rect x="\d+"( y="\d+" width="14" height="11")',
                 lambda m: f'<rect x="{1185+next(swatch)*19}"{m[1]}', svg)
    svg = re.sub(r'<text x="[\d.]+"([^>]*>LOW<)', r'<text x="1177.00"\1', svg)

    def heading(match):
        repo = unescape(match["repo"])
        _, first_x, y, _ = routes[repo][0]
        name = match["repo"].split("/")[-1]
        badge = re.sub(r'<rect [^>]*rx="5"', f'<rect x="45" y="{y-10.5:.2f}" width="28" height="21" rx="5"', match["badge"])
        badge = re.sub(r'<text x="[\d.]+" y="[\d.]+" class="tag"(?: style="[^"]*")?',
                       f'<text x="59.00" y="{y+5:.2f}" class="tag" style="font-size:14px"', badge)
        colour = COLOURS[theme]["text"]
        # 0.75 em is a conservative advance for bold DejaVu Sans, the widest font in the stack.
        if 80+0.75*TEXT_SIZES["name"]*len(unescape(name)) < first_x-24:
            names = f'<text x="80.00" y="{y+6:.2f}" class="name" text-anchor="start" fill="{colour}">{name}</text>\n'
        else:
            names = re.sub(r'class="name"(?: style="[^"]*")?', 'class="name" style="font-size:11px"', match["names"])
        return match["open"]+badge+names

    return re.sub(r'(?P<open><g class="network-route" data-repo="(?P<repo>[^"]+)">.*\n)'
                  r'(?P<badge><rect .*\n<text .*\n)(?P<names>(?:<text [^>]*class="name".*\n)+)', heading, svg)


def _timetable(stations) -> list[tuple[float, float]]:
    """(loop fraction, x) keyframes for whole return trips between observed stops."""
    count = min(len(stations), MAX_STOPS)
    if count < 2:
        return []
    stops = [stations[round(i*(len(stations)-1)/(count-1))] for i in range(count)]
    circuit = stops + stops[-2::-1]
    circuit = [stops[0]] + circuit[1:]*max(1, round(14/(2*(count-1))))
    # A longer gap takes longer, but sub-linearly so that sparse routes stay lively.
    travel = [abs(b[0]-a[0])**0.5 for a, b in zip(circuit, circuit[1:])]
    total = sum(travel)+0.5*len(travel)
    frames, clock = [], 0.0
    for stop, duration in zip(circuit, travel):
        frames += [(clock/total, stop[1]), ((clock+0.5)/total, stop[1])]
        clock += 0.5+duration
    return frames+[(1.0, circuit[-1][1])]


def _train(index: int, repo: str, x: float, y: float, theme: str) -> str:
    t = COLOURS[theme]
    colour, ink = t["routes"][index], t["bg"] if theme == "midnight" else "#FFFFFF"
    # The train rides above the rail so that no station marker is ever covered.
    wheels = "".join(f'<circle cx="{x+dx:.2f}" cy="{y-5}" r="3" fill="{t["text"]}"/>' for dx in (-11, 11))
    windows = "".join(f'<rect x="{x+dx:.2f}" y="{y-18}" width="5" height="6" rx="1.2" fill="{ink}"/>' for dx in (-16, 11))
    return (f'<g class="metro-train train-{index}" data-repo="{repo}">{wheels}'
            f'<rect x="{x-19:.2f}" y="{y-22}" width="38" height="15" rx="5" fill="{colour}" stroke="{t["surface"]}"/>{windows}'
            f'<text x="{x:.2f}" y="{y-10}" text-anchor="middle" style="font-size:12px;font-weight:800" fill="{ink}">{index+1:02}</text></g>')


def animate(svg: str, *, theme: str) -> str:
    """Add looping trains and a calendar reading highlight to a desktop SVG."""
    root = _desktop_root(svg, theme)
    if "metro-train" in svg:
        raise ValueError("SVG is already animated")
    t = COLOURS[theme]
    css = [f".metro-train{{animation:{LOOP_SECONDS}s ease-in-out infinite}}",
           f".calendar-sweep{{opacity:0;animation:sweep {LOOP_SECONDS}s linear infinite}}",
           f".week-glow{{opacity:0;animation:glow {LOOP_SECONDS}s linear infinite}}",
           "@keyframes glow{0%{opacity:0}2%{opacity:1}5%{opacity:1}12%{opacity:0}}"]
    layer = []

    days = [node for node in root.iter() if node.get("class") == "network-day"]
    left, top = float(days[0].get("x")), float(days[0].get("y"))
    span = max(float(node.get("x")) for node in days)-left
    css.append(f"@keyframes sweep{{0%{{transform:translateX(0);opacity:0}}2%,98%{{opacity:1}}"
               f"100%{{transform:translateX({span:g}px);opacity:0}}}}")
    active: dict[float, list[str]] = {}
    for node in days:
        if node.get("data-count", "0") != "0":
            active.setdefault(float(node.get("x")), []).append(
                f'<rect x="{float(node.get("x"))-1:.2f}" y="{float(node.get("y"))-1:.2f}" width="15" height="15" rx="3.4"/>')
    for x, cells in active.items():
        delay = LOOP_SECONDS*(x-left)/span if span else 0
        layer.append(f'<g class="week-glow" style="animation-delay:{delay:.2f}s" fill="none" stroke="{t["text"]}" stroke-width="2">'
                     + "".join(cells)+"</g>")
    layer.append(f'<rect class="calendar-sweep" x="{left-3:.2f}" y="{top-3:.2f}" width="19" height="115" rx="4" '
                 f'fill="{t["text"]}" fill-opacity=".16" stroke="{t["text"]}" stroke-width="1.5"/>')

    for match in re.finditer(r'<g class="network-route" data-repo="([^"]+)"', svg):
        stations = _routes(root)[unescape(match[1])]
        _, x, y, index = stations[0]
        layer.append(_train(index, match[1], x, int(y), theme))
        frames = _timetable(stations)
        if frames:
            # Offsets keep routes with equal stop counts from moving in lockstep.
            css.append(f".train-{index}{{animation-name:train-{index};animation-delay:-{index*1.3:.1f}s}}")
            css.append(f"@keyframes train-{index}{{"+"".join(
                f"{at*100:.3f}%{{transform:translateX({stop-x:g}px)}}" for at, stop in frames)+"}")
    css.append("@media (prefers-reduced-motion:reduce){.metro-train,.calendar-sweep,.week-glow{animation:none}}")
    layer.append(f'<text x="230.00" y="{_heading_y(root):.2f}" class="label" text-anchor="start" fill="{t["muted"]}">{MOTION_NOTE}</text>')

    svg = svg.replace("</desc>", MOTION_DESC+"</desc>", 1)
    svg = svg.replace("]]></style>", "\n".join(css)+"\n]]></style>", 1)
    return svg.replace("</svg>", "\n".join(layer)+"\n</svg>")


def _heading_y(root: ET.Element) -> float:
    return next(float(node.get("y")) for node in root.iter() if node.text == "PROJECT ROUTES")
