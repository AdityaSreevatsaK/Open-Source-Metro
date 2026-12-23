"""Rebuild the owner previews from the committed SVGs, without account data.

Corrects day shades, enlarges desktop text and writes the animated editions.
Safe to repeat: rebuilding from corrected images gives the same files. Not a
data refresh; counts, dates and routes stay those of the reviewed snapshot.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/"src"))
from open_source_metro.network_motion import animate, correct_shades, enlarge_text  # noqa: E402

OWNER = ROOT/"assets/owner"


def build() -> dict[str, str]:
    """File name to expected content for every derived owner SVG."""
    files = {}
    for theme in ("midnight", "paper"):
        name = f"metro-{theme}.svg"
        still = enlarge_text(correct_shades((OWNER/name).read_text(encoding="utf-8"), theme=theme), theme=theme)
        files[name] = still
        files[f"metro-{theme}-animated.svg"] = animate(still, theme=theme)
    mobile = (OWNER/"metro-mobile.svg").read_text(encoding="utf-8")
    files["metro-mobile.svg"] = correct_shades(mobile, theme="midnight")
    return files


def main() -> None:
    parser = argparse.ArgumentParser(description="Rebuild reviewed owner previews offline")
    parser.add_argument("--check", action="store_true", help="Report drift without writing")
    args = parser.parse_args()
    drift = []
    for name, content in build().items():
        path = OWNER/name
        if not path.exists() or path.read_text(encoding="utf-8") != content:
            drift.append(name)
            if not args.check:
                path.write_text(content, encoding="utf-8", newline="\n")
    print(("Drift: " if args.check else "Updated: ")+", ".join(drift) if drift else "Owner previews are up to date")
    if args.check and drift:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
