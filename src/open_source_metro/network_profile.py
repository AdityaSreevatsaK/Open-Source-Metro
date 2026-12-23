"""Integrated metro profile candidate: a common calendar and route week axis.

A static, deterministic alternative to the reviewed compact and mobile
presets. The two input sources remain independent; shared weeks are not
project dependencies and unobserved intervals are not activity.
"""
from __future__ import annotations

from collections import Counter
from datetime import timedelta
from html import escape
from textwrap import wrap

from .compact_profile import COLOURS, compact_plan
from .mobile_profile import mobile_plan
from .contribution_calendar import normalise_calendar_for_snapshot, contribution_intensity
from .living_network import _density


def _e(value):
    return escape(str(value), quote=True)


def _text(x, y, value, kind="label", anchor="start", fill=None):
    colour = f' fill="{fill}"' if fill else ""
    return f'<text x="{x:.2f}" y="{y:.2f}" class="{kind}" text-anchor="{anchor}"{colour}>{_e(value)}</text>'


def _name_lines(name, limit):
    lines = wrap(name, width=limit, break_long_words=True, break_on_hyphens=True) or [name]
    if len(lines) > 2:
        lines = [lines[0], lines[1][:limit-1] + "…"]
    return lines


def render_network(raw: dict, *, layout: str = "compact", theme: str = "midnight") -> str:
    """Render an annual desktop or recent portrait candidate; no I/O."""
    if theme not in COLOURS or layout not in ("compact", "mobile"):
        raise ValueError("Unknown network layout or theme")
    mobile = layout == "mobile"
    p = mobile_plan(raw) if mobile else compact_plan(raw)
    official = normalise_calendar_for_snapshot(raw, p["snap"])
    mismatch = official is not None and raw["_calendar"].get("reconciliation") == "mismatch"
    t = COLOURS[theme]
    routes = p["routes"]
    demo = p["snap"]["source"] == "demo"
    weeks = 16 if mobile else 53
    width = 460 if mobile else 1360
    left = 26 if mobile else 35
    right = width-left
    x0, step, cell = (77, 22.6, 16) if mobile else (274, 19, 13)
    day_y, day_step = (170, 19) if mobile else (128, 16)
    day_bottom = day_y + 6*day_step + cell
    calendar_legend = day_bottom+23
    route_heading = calendar_legend+29
    lane_first = route_heading+(55 if mobile else 28)
    lane_step = 63 if mobile else 30
    route_bottom = lane_first + max(0, len(routes)-1)*lane_step + (14 if routes else 10)
    shared_y = route_bottom+19
    footer = shared_y+30
    height = footer+(48 if mobile else 29)
    center = lambda w: x0+w*step+cell/2
    coactive = Counter(w for route in routes for w in route["weeks"])
    counts = sorted(v for d,v in (official or {}).items() if p["start"] <= d <= p["today"] and v>0)
    total = sum(counts) if official is not None else sum(e["count"] for e in p["events"])
    provenance = ("GITHUB PROFILE COUNTS · PARTIAL PUBLIC ROUTES" if official is not None else
                  "SYNTHETIC DEMONSTRATION · NOT REAL ACTIVITY" if demo else "OBSERVED PUBLIC EVENTS · PARTIAL HISTORY")
    metrics = (f"{total:,} GitHub contributions" if official is not None else f"{total:,} observed units")
    if mismatch:
        provenance = "DAILY SUM ≠ API TOTAL · PUBLIC ROUTES PARTIAL"
        metrics = f"{total:,} returned day counts"
    route_metrics = f"{len(p['events']):,} public events · {len(routes)} routes" if not demo else f"{len(p['events']):,} demo events · {len(routes)} routes"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="network-title network-desc" data-design="network">',
        '<title id="network-title">Open Source Metro / Integrated network</title>',
        f'<desc id="network-desc">{_e(provenance)}. {weeks} Sunday-first weeks. Day counts and repository events are independent when GraphQL is present. Routes represent observed repository weeks; dashed gaps are unobserved. Shared-week guides indicate co-activity only, never dependencies. Merge rings and release diamonds are recorded milestones. Outlined calendar dates are unknown.</desc>',
        '<defs><style><![CDATA[',
        'text{font-family:DejaVu Sans,Segoe UI,Arial,sans-serif}',
        '.heading{font-size:26px;font-weight:800;letter-spacing:-.8px}',
        '.metric{font-size:15px;font-weight:700}',
        '.tag{font-size:10px;font-weight:700;letter-spacing:.45px}',
        '.label{font-size:11px;font-weight:600}',
        '.name{font-size:11px;font-weight:700}',
        '.month{font-size:10px;font-weight:650}',
        ']]></style></defs>',
        f'<rect width="{width}" height="{height}" fill="{t["bg"]}"/>',
        f'<rect x="12" y="12" width="{width-24}" height="{height-24}" rx="21" fill="{t["panel"]}" stroke="{t["rule"]}"/>',
        f'<rect x="{left}" y="29" width="5" height="43" rx="2.5" fill="{t["routes"][0]}"/>',
        _text(left+15,50,"OPEN SOURCE METRO","heading",fill=t["text"]),
        _text(left+15,69,provenance,"tag",fill=t["muted"]),
    ]
    if mobile:
        out += [_text(left,92,metrics,"metric",fill=t["text"]),
                _text(left,111,route_metrics,"label",fill=t["muted"])]
    else:
        out += [_text(right,49,metrics,"metric","end",t["text"]),
                _text(right,69,route_metrics,"label","end",t["muted"])]
    panel_y = 129 if mobile else 88
    out += [
        f'<rect x="{left}" y="{panel_y}" width="{right-left}" height="{shared_y+17-panel_y}" rx="13" fill="{t["surface"]}" stroke="{t["rule"]}"/>',
        _text(left+13,panel_y+17,"CONTRIBUTION CALENDAR","tag",fill=t["muted"]),
    ]
    if not mobile:
        out.append(_text(right-13,panel_y+17,f"{weeks} WEEKS · UTC","tag","end",t["muted"]))
    # Guides align the calendar and stations on precisely the same week axis.
    for w in range(weeks):
        date = p["start"]+timedelta(weeks=w)
        month_start = w == 0 or date.month != (date-timedelta(weeks=1)).month
        if coactive[w] >= 2:
            x = center(w)
            out.append(f'<rect class="shared-week-band" data-week="{w}" data-repos="{coactive[w]}" x="{x-cell/2-2:.2f}" y="{day_y-3}" width="{cell+4}" height="{shared_y-day_y+9}" rx="4" fill="{t["muted"]}" opacity=".09"><title>{coactive[w]} featured repositories active in the same week, not a dependency</title></rect>')
        if month_start:
            x = center(w)
            out.append(f'<line class="month-guide" data-week="{w}" x1="{x:.2f}" x2="{x:.2f}" y1="{day_y-3}" y2="{shared_y+3}" stroke="{t["rule"]}" stroke-width=".8" opacity=".65"/>')
            out.append(_text(x,day_y-9,date.strftime("%b").upper(),"month","middle",t["muted"]))
    for row,label in ((0,"Sun"),(2,"Tue"),(4,"Thu"),(6,"Sat")):
        out.append(_text(x0-10,day_y+row*day_step+11,label,"label","end",t["muted"]))
    for offset in range(weeks*7):
        date = p["start"]+timedelta(days=offset)
        if date>p["today"]:
            continue
        week,row = divmod(offset,7)
        observed = p["by_day"].get(date,())
        units = official.get(date,0) if official is not None else sum(e["count"] for e in observed)
        level = contribution_intensity(units,counts) if official is not None else _density(units)
        unknown = official is not None and date not in official
        fill = "none" if unknown else t["greens"][level-1] if level else t["empty"]
        status = ' data-calendar-status="unknown"' if unknown else f' data-count="{units if official is not None else len(observed)}"' + (' data-calendar-status="reported"' if official is not None else '')
        source = f' data-source-count="{len(observed)}"' if official is not None else ""
        stroke = f' stroke="{t["muted"]}" stroke-dasharray="2 2"' if unknown else ""
        desc = f"{date}: unknown calendar date" if unknown else f"{date}: {units} " + ("GitHub contributions" if official is not None else "observed units")
        out.append(f'<rect class="network-day" data-week="{week}" data-date="{date}"{status}{source} x="{x0+week*step:.2f}" y="{day_y+row*day_step:.2f}" width="{cell}" height="{cell}" rx="2.6" fill="{fill}"{stroke}><title>{_e(desc)}</title></rect>')
    # Dedicated legend row below the last day cell.
    legend = "Outlined = unknown · filled blank = zero" if official is not None else "Blank = unobserved, not confirmed inactivity"
    out.append(_text(left+13,calendar_legend,legend,"label",fill=t["muted"]))
    if not mobile:
        out.append(_text(right-132,calendar_legend,"LOW","tag","end",t["muted"]))
        for i,colour in enumerate(t["greens"]):
            out.append(f'<rect x="{right-124+i*19}" y="{calendar_legend-10}" width="14" height="11" rx="2" fill="{colour}"/>')
        out.append(_text(right-13,calendar_legend,"HIGH","tag","end",t["muted"]))
    out += [
        f'<line x1="{left+13}" x2="{right-13}" y1="{calendar_legend+12}" y2="{calendar_legend+12}" stroke="{t["rule"]}"/>',
        _text(left+13,route_heading,"PROJECT ROUTES","tag",fill=t["text"]),
        _text(right-13,route_heading,"◉ Merge   ◆ Release","label","end",t["muted"]),
    ]
    if not routes:
        out.append(_text(left+13,lane_first,"No observed public repository routes in this window.","label",fill=t["muted"]))
    for route in routes:
        i = route["index"]
        colour = t["routes"][i]
        y = lane_first+i*lane_step
        name = route["repo"]["name"]
        fullname = route["repo"]["full_name"]
        lines = _name_lines(name, 31 if mobile else 24)
        label_y = y-32 if mobile else y-4 if len(lines)>1 else y+4
        label_x = left+43
        out.append(f'<g class="network-route" data-repo="{_e(fullname)}"><title>{_e(fullname)} · {len(route["weeks"])} observed weeks</title>')
        out.append(f'<rect x="{left+12}" y="{label_y-11}" width="24" height="17" rx="5" fill="{colour}"/>')
        out.append(_text(left+24,label_y+1,f"{i+1:02}","tag","middle",t["bg"] if theme=="midnight" else "#FFFFFF"))
        for j,line in enumerate(lines):
            out.append(_text(label_x,label_y+12*j,line,"name",fill=t["text"]))
        out.append(_text(right-12,label_y+1 if mobile else y+4,f"{len(route['weeks'])}w","label","end",t["muted"]))
        # Schematic gaps are dotted, consecutive observed weeks are solid.
        for a,b in zip(route["weeks"],route["weeks"][1:]):
            dash = ' stroke-dasharray="3 5" opacity=".65"' if b-a>1 else ""
            out.append(f'<line class="network-track" data-from-week="{a}" data-to-week="{b}" x1="{center(a):.2f}" x2="{center(b):.2f}" y1="{y}" y2="{y}" stroke="{colour}" stroke-width="3.8" stroke-linecap="round"{dash}/>')
        for stop in route["stations"]:
            week,kind = stop["week"],stop["kind"]
            x = center(week)
            out.append(f'<g class="network-station" data-week="{week}" data-repo="{_e(fullname)}" data-kind="{kind}" data-x="{x:.2f}" data-y="{y}" data-route-index="{i}"><title>{_e(fullname)}: {_e(kind)}, {stop["events"]} observed events; {_e(", ".join(stop["ids"]))}</title>')
            if kind=="release":
                out.append(f'<path d="M{x:.2f} {y-6}l6 6 -6 6 -6 -6Z" fill="{colour}" stroke="{t["surface"]}" stroke-width="1.2"/>')
            else:
                radius = 6 if kind=="pr_merged" else 3.8
                out.append(f'<circle cx="{x:.2f}" cy="{y}" r="{radius}" stroke="{colour}" stroke-width="2.2" fill="{t["surface"]}"/>')
                if kind=="pr_merged":
                    out.append(f'<circle cx="{x:.2f}" cy="{y}" r="2.3" fill="{colour}"/>')
            out.append("</g>")
        out.append("</g>")
    # Shared-week interchange markers are separate from the rails and source-backed.
    for w,n in sorted(coactive.items()):
        if n>=2:
            x=center(w)
            out.append(f'<g class="network-interchange" data-week="{w}" data-repos="{n}"><title>{n} repositories have observed events in this week; not a project dependency</title><circle cx="{x:.2f}" cy="{shared_y}" r="4.3" fill="{t["surface"]}" stroke="{t["muted"]}" stroke-width="1.5"/><circle cx="{x:.2f}" cy="{shared_y}" r="1.6" fill="{t["muted"]}"/></g>')
    if not mobile:
        out.append(_text(left+13,shared_y+4,"SHARED ACTIVITY WEEKS","tag",fill=t["muted"]))
    else:
        out.append(_text(left+10,shared_y+4,"Shared","label",fill=t["muted"]))
    out.append(_text(left,footer,"Shared weeks ≠ dependencies · dotted rail = gap","label",fill=t["muted"]))
    range_text = f"{p['start']:%d %b %Y} – {p['today']:%d %b %Y}"
    omissions = f"{p['omitted_repos']} unrouted repos · {p['omitted_events']} outside window"
    if mobile:
        out.append(_text(left,footer+16,range_text,"label",fill=t["muted"]))
        out.append(_text(right,footer+31,omissions,"label","end",t["muted"]))
    else:
        out.append(_text(right,footer,range_text+"  |  "+omissions,"label","end",t["muted"]))
    out.append("</svg>")
    return "\n".join(out)+"\n"
