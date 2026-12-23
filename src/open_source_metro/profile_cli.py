"""Self-service profile SVG exports from public history or local v1 snapshots.

Works offline with --input. The live path is public-only and bounded. No
profile repository is modified, and no demonstration events are fabricated.
"""
from __future__ import annotations

import argparse
import os
from datetime import datetime, timedelta
import json
from pathlib import Path

from .compact_profile import render_compact
from .mobile_profile import render_mobile
from .network_profile import render_network
from .validation import normalise, safe_url
from .contribution_calendar import fetch_contribution_calendar, normalise_calendar_for_snapshot
from .year_history import collect_year, repository_valid


def select_repositories(snapshot: dict, featured: list[str] | None) -> dict:
    """Create a non-mutating, explicit subset of already validated v1 data."""
    normalise(snapshot)
    if featured is None:
        return snapshot
    if not featured or len(featured) > 5 or any(not repository_valid(x) for x in featured):
        raise ValueError("Select between one and five valid repository names")
    canonical = {r["full_name"].casefold(): r["full_name"]
                 for r in snapshot["repositories"]}
    desired = [x.casefold() for x in featured]
    if len(set(desired)) != len(desired) or any(x not in canonical for x in desired):
        raise ValueError("Featured repositories must be unique and exist in the snapshot")
    names = {canonical[x] for x in desired}
    selected = dict(snapshot)
    selected["repositories"] = [r for r in snapshot["repositories"] if r["full_name"] in names]
    selected["activity"] = [e for e in snapshot["activity"] if e["repo_full_name"] in names]
    selected["_selection"] = {
        "featured_repositories": [canonical[x] for x in desired],
        "omitted_repositories": len(snapshot["repositories"]) - len(selected["repositories"]),
        "omitted_events": len(snapshot["activity"]) - len(selected["activity"]),
    }
    normalise(selected)
    return selected


def exportable_snapshot(data: dict) -> dict:
    """Discard undocumented extension fields rather than exporting raw input."""
    def pick(row, keys):
        return {key: row[key] for key in keys if key in row}
    result = pick(data, ("schema_version", "source", "generated_at"))
    result["user"] = pick(data["user"], ("login", "url"))
    result["repositories"] = [pick(row, ("full_name", "name", "url")) for row in data["repositories"]]
    result["activity"] = [pick(row, ("id", "kind", "repo_full_name", "occurred_at", "count", "url")) for row in data["activity"]]
    for row in [result["user"], *result["repositories"], *result["activity"]]:
        if "url" in row:
            row["url"] = safe_url(row["url"])
    calendar = data.get("_calendar")
    if isinstance(calendar, dict):
        result["_calendar"] = pick(calendar, ("provider", "kind", "username", "total_contributions", "daily_total_contributions", "reconciliation", "window_from", "window_to", "scope_note"))
        result["_calendar"]["days"] = [pick(day, ("date", "count")) for day in calendar["days"]]
    selection = data.get("_selection")
    if isinstance(selection, dict):
        result["_selection"] = pick(selection, ("featured_repositories", "omitted_repositories", "omitted_events"))
    coverage = data.get("_coverage")
    if isinstance(coverage, dict):
        result["_coverage"] = pick(coverage, (
            "collector", "source", "window", "window_start", "window_end", "days_requested",
            "complete_contribution_history", "public_repositories_only", "selection",
            "included_repositories", "repository_discovery_possibly_truncated", "requests",
            "retries", "repository_discovery_pages", "discovery_exclusions", "include_forks",
            "pages_per_endpoint_maximum", "commit_time_slices", "commit_pages_per_repository_maximum", "possible_history_truncation", "limitations",
            "api_events_supplied", "mapped_events", "skipped_by_reason", "pages_fetched",
            "possibly_truncated", "notes"))
        if isinstance(coverage.get("per_repository"), dict):
            result["_coverage"]["per_repository"] = {
                name: pick(row, ("fetched", "pages_fetched", "possibly_truncated",
                                 "default_branch_only_commits", "commit_windows", "mapped", "skipped_event_candidates",
                                 "first_observed_at", "last_observed_at"))
                for name, row in coverage["per_repository"].items()
                if repository_valid(name) and isinstance(row, dict)}
    return result


def export_profile(snapshot: dict, output: Path, *, layout: str = "both",
                   theme: str = "midnight", featured: list[str] | None = None,
                   design: str = "classic") -> list[Path]:
    """Generate static SVGs and honest embed instructions, without online access."""
    if layout not in ("compact", "mobile", "both"):
        raise ValueError("layout must be compact, mobile or both")
    if theme not in ("midnight", "paper"):
        raise ValueError("theme must be midnight or paper")
    if design not in ("classic", "network"):
        raise ValueError("design must be classic or network")
    data = select_repositories(snapshot, featured)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    produced = []
    svg_files = []
    if layout in ("compact", "both"):
        path = output / "profile-compact.svg"
        path.write_text(render_network(data, layout="compact", theme=theme) if design=="network" else render_compact(data, theme=theme), encoding="utf-8")
        svg_files.append(path)
        produced.append(path)
    if layout in ("mobile", "both"):
        path = output / "profile-mobile.svg"
        path.write_text(render_network(data, layout="mobile", theme=theme) if design=="network" else render_mobile(data, theme=theme), encoding="utf-8")
        svg_files.append(path)
        produced.append(path)
    snapshot_path = output / "source-snapshot.json"
    snapshot_path.write_text(json.dumps(exportable_snapshot(data), indent=2, ensure_ascii=False) + "\n",
                             encoding="utf-8")
    produced.append(snapshot_path)
    status = ("Synthetic demonstration data" if data["source"] == "demo"
              else "GitHub profile-visible contributions + partial public project routes"
              if data.get("_calendar") is not None else
              "Partial public GitHub event snapshot")
    snap = normalise(data)
    calendar = normalise_calendar_for_snapshot(data, snap)
    generated = snap["generated"].date()
    last_sunday = generated - timedelta(days=(generated.weekday() + 1) % 7)
    window_start = last_sunday - timedelta(weeks=52)
    observed = [e["date"].date() for e in snap["events"]
                if window_start <= e["date"].date() <= generated
                and e["date"] <= snap["generated"]]
    if calendar is not None:
        observed_days = sorted(day for day, amount in calendar.items()
                               if window_start <= day <= generated and amount > 0)
        calendar_total = sum(amount for day, amount in calendar.items()
                             if window_start <= day <= generated)
    else:
        observed_days = sorted(set(observed))
        calendar_total = None
    observed_weeks = {(day - window_start).days // 7 for day in observed_days}
    observed_range = (f"{observed_days[0].isoformat()} to {observed_days[-1].isoformat()}"
                      if observed_days else "No events in the displayed annual window")
    discrepancy_note = ""
    if calendar is not None and data["_calendar"].get("reconciliation") == "mismatch":
        provider_total = data["_calendar"]["total_contributions"]
        daily_total = data["_calendar"]["daily_total_contributions"]
        discrepancy_note = (f"**GitHub calendar discrepancy:** the provider reports {provider_total:,} aggregate contributions; "
                            f"the returned daily counts sum to {daily_total:,}. The SVGs show only the sum of returned days "
                            "within their own displayed windows. Neither provider value was altered; the cause is unverified.")
    text = [
        "# Open Source Metro | Generated profile assets",
        "",
        f"**Source:** {status}. This is not GitHub's official complete contribution calendar.",
        "",
        f"**Actually observed dates:** {observed_range}.",
        (f"**GitHub profile calendar:** {calendar_total} displayed GitHub contribution units on {len(observed_days)} days in {len(observed_weeks)} of 53 weeks."
         if calendar is not None else
         f"**Source event coverage:** {len(observed)} observed public events on {len(observed_days)} days in {len(observed_weeks)} of 53 weeks."),
        discrepancy_note,
        (f"**Public project routes:** {len(observed)} recorded public repository events; project routes are not a breakdown of the GitHub contribution totals."
         if calendar is not None else
         "Up to five featured project routes; all validated events contribute to the source-event calendar."),
        ("**Sparse history warning:** The selected source data covers fewer than eight active weeks; "
         "a nearly blank year is expected. Add older public repositories using --repos, "
         "or view the separate 16-week mobile layout." if data["source"] == "github"
         and len(observed_weeks) < 8 else ""),
        "",
        "Upload the chosen SVG to your own profile repository and update its README **manually**.",
        "This tool does not open PRs, commit to a profile, publish any token or change GitHub settings.",
        "",
    ]
    for svg in svg_files:
        text.append(f"![{status} | {svg.stem}](./{svg.name})")
        text.append("")
    text.extend([
        ("**Calendar scope:** The day squares use GitHub's profile-visible counts, which can include anonymous restricted contributions depending on profile settings. Missing dates outside the API query are not proof of zero; project routes show only observed public events."
         if calendar is not None else
         "**Coverage:** Blank squares are unobserved activity, not confirmed zero contributions."),
        "For public data, refer to source-snapshot.json → _coverage for API, pagination and omissions.",
        "Portrait image intentionally shows only the most recent 16 weeks.",
        "",
    ])
    instructions = output / "README_SNIPPET.md"
    instructions.write_text("\n".join(text), encoding="utf-8")
    produced.append(instructions)
    return produced


def main(argv=None) -> None:
    parser = argparse.ArgumentParser(description="Create a source-backed Open Source Metro profile pack")
    sources = parser.add_mutually_exclusive_group(required=True)
    sources.add_argument("--username", help="Collect public history for this GitHub account")
    sources.add_argument("--input", type=Path, help="Use an existing local v1 JSON snapshot (offline)")
    parser.add_argument("--output", type=Path, default=Path("output/profile"))
    parser.add_argument("--repos", help="Comma-separated public repository collection scope (live only)")
    parser.add_argument("--featured", help="Comma-separated repository names to include in the generated card")
    parser.add_argument("--days", type=int, default=365)
    parser.add_argument("--max-repos", type=int, default=10)
    parser.add_argument("--pages", type=int, default=2)
    parser.add_argument("--include-forks", action="store_true")
    parser.add_argument("--balanced-history", action="store_true", help="Fetch four commit time slices, each with the configured page cap")
    parser.add_argument("--animate", action="store_true", help="Generate an animated desktop SVG and optional integrated network GIFs alongside static SVGs")
    parser.add_argument("--layout", choices=("compact", "mobile", "both"), default="both")
    parser.add_argument("--theme", choices=("midnight", "paper"), default="midnight")
    parser.add_argument("--design", choices=("classic", "network"), default="classic", help="Opt-in integrated metro network candidate")
    parser.add_argument("--require-calendar", action="store_true", help="Fail without GraphQL credentials (live only)")
    args = parser.parse_args(argv)
    featured = ([name.strip() for name in args.featured.split(",")] if args.featured is not None else None)
    if featured is not None and (not 1 <= len(featured) <= 5 or any(not repository_valid(name) for name in featured) or len({name.casefold() for name in featured}) != len(featured)):
        parser.error("--featured must contain one to five unique repository names")
    if args.require_calendar and (args.input or not os.getenv("GITHUB_TOKEN")):
        parser.error("--require-calendar requires --username and GITHUB_TOKEN")
    if args.animate and args.design != "network":
        parser.error("--animate requires --design network")
    if args.input:
        if args.repos or args.include_forks or args.balanced_history:
            parser.error("--repos and --include-forks require --username")
        data = json.loads(args.input.read_text(encoding="utf-8"))
    else:
        repos = [name.strip() for name in args.repos.split(",")] if args.repos is not None else None
        data = collect_year(args.username, repos=repos, days=args.days,
                            max_repos=args.max_repos, pages=args.pages,
                            include_forks=args.include_forks, balanced_history=args.balanced_history)
        if os.getenv("GITHUB_TOKEN"):
            # Official GitHub profile daily totals complement, never replace,
            # the separately verified public repository event ledger.
            recorded = datetime.fromisoformat(data["generated_at"].replace("Z", "+00:00"))
            data["_calendar"] = fetch_contribution_calendar(args.username, generated_at=recorded)
        else:
            print("NOTE: No GITHUB_TOKEN: calendar shows only sampled public repository events.")
    files = export_profile(data, args.output, layout=args.layout,
                           theme=args.theme, featured=featured, design=args.design)
    if args.animate:
        from .network_motion import animate, enlarge_text
        from .network_replay import render_gif
        selected = select_repositories(data, featured)
        if args.layout != "mobile":
            still = enlarge_text(render_network(selected, theme=args.theme), theme=args.theme)
            animated = args.output / "profile-compact-animated.svg"
            animated.write_text(animate(still, theme=args.theme), encoding="utf-8")
            files.append(animated)
        for layout in (("compact", "mobile") if args.layout == "both" else (args.layout,)):
            files.append(render_gif(selected, args.output / f"profile-{layout}.gif", layout=layout, theme=args.theme))
    for file in files:
        print(file)
    if data.get("_calendar") is not None:
        if data["_calendar"].get("reconciliation") == "mismatch":
            print("WARNING: GitHub provider aggregate differs from returned daily sum; see README_SNIPPET.md and source-snapshot.json.")
        print("Day squares: GitHub's profile-visible contributions. Metro routes: partial public event history.")
    else:
        print("Partial source-event snapshot only. This is NOT GitHub's full contribution calendar.")


if __name__ == "__main__":
    main()
