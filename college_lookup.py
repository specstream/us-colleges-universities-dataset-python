#!/usr/bin/env python3
"""Look up and filter US colleges and universities from the IPEDS directory file in data/.

Python 3.9 or newer, standard library only.

    python3 college_lookup.py --name "state university" --state OH
    python3 college_lookup.py --sector "Public, 2 year" --state CA --format csv > ca_community_colleges.csv
    python3 college_lookup.py --hbcu --format json
    python3 college_lookup.py --unitid 100654
    python3 college_lookup.py --count-by state
"""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data" / "us_colleges_universities_ipeds_2026.csv"
SHOWN = ("unitid", "institution_name", "city", "state", "sector", "size", "website")


def load(path: Path = DATA) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def keep(row: dict, args: argparse.Namespace) -> bool:
    if not args.all and row["status"] != "Active":
        return False
    if args.unitid and row["unitid"] != args.unitid:
        return False
    if args.name and args.name.lower() not in f"{row['institution_name']} {row['alias']}".lower():
        return False
    if args.state and row["state"].upper() != args.state.upper():
        return False
    if args.city and row["city"].lower() != args.city.lower():
        return False
    if args.sector and args.sector.lower() not in row["sector"].lower():
        return False
    if args.control and args.control.lower() != row["control"].lower():
        return False
    if args.size and args.size.lower() not in row["size"].lower():
        return False
    if args.degree and args.degree.lower() not in row["highest_degree"].lower():
        return False
    for flag in ("hbcu", "tribal", "medical", "hospital"):
        if getattr(args, flag) and row[flag] != "Yes":
            return False
    if args.with_website and not row["website"]:
        return False
    return True


def table(rows: list[dict]) -> str:
    widths = {c: max([len(c)] + [len(r[c]) for r in rows]) for c in SHOWN}
    widths = {c: min(w, 48) for c, w in widths.items()}
    line = lambda r: "  ".join(str(r[c])[: widths[c]].ljust(widths[c]) for c in SHOWN)  # noqa: E731
    return "\n".join([line({c: c for c in SHOWN})] + [line(r) for r in rows])


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Filter the IPEDS directory of US colleges and universities.")
    ap.add_argument("--unitid", help="one institution by its IPEDS unit ID")
    ap.add_argument("--name", help="words in the name or alias")
    ap.add_argument("--state", help="two letter state code, for example TX")
    ap.add_argument("--city")
    ap.add_argument("--sector", help='words in the sector, for example "Public, 2 year"')
    ap.add_argument("--control", help="Public, Private nonprofit or Private for profit")
    ap.add_argument("--size", help='words in the size band, for example "20,000"')
    ap.add_argument("--degree", help='words in the highest degree, for example "Doctor"')
    for flag in ("hbcu", "tribal", "medical", "hospital"):
        ap.add_argument(f"--{flag}", action="store_true")
    ap.add_argument("--with-website", action="store_true", help="only rows with a website")
    ap.add_argument("--all", action="store_true", help="include institutions not active in 2024")
    ap.add_argument("--count-by", choices=("state", "sector", "control", "size", "highest_degree", "locale"))
    ap.add_argument("--limit", type=int, default=0, help="at most this many rows (0 for all)")
    ap.add_argument("--format", choices=("table", "csv", "json"), default="table")
    ap.add_argument("--data", type=Path, default=DATA)
    args = ap.parse_args(argv)

    rows = [r for r in load(args.data) if keep(r, args)]
    if args.count_by:
        for value, count in Counter(r[args.count_by] for r in rows).most_common():
            print(f"{count:6,}  {value}")
        return 0
    if args.limit:
        rows = rows[: args.limit]
    if args.format == "csv":
        if rows:
            writer = csv.DictWriter(sys.stdout, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
    elif args.format == "json":
        print(json.dumps(rows, indent=1, ensure_ascii=False))
    else:
        print(table(rows) if rows else "no institution matches")
        print(f"\n{len(rows):,} institutions", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
