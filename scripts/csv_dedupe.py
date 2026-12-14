#!/usr/bin/env python3
"""Deduplicate a lead CSV by email address or email domain.

Usage:
    python3 csv_dedupe.py leads.csv --dry-run
    python3 csv_dedupe.py leads.csv --out leads_clean.csv
    python3 csv_dedupe.py leads.csv --by domain --out leads_one_per_company.csv

By default keeps the first row for each email address (case-insensitive).
With --by domain it keeps only the first row per email domain, which is
useful when you want at most one contact per company. Rows without a
usable email address are always kept, and the duplicate count is reported.
"""
import argparse
import csv
import sys


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="input CSV file")
    parser.add_argument("--email-column", default="email")
    parser.add_argument("--by", choices=["email", "domain"], default="email",
                        help="deduplicate by full email address (default) "
                             "or by email domain")
    parser.add_argument("--out", help="output CSV (default: stdout)")
    parser.add_argument("--dry-run", action="store_true",
                        help="only report counts, write nothing")
    args = parser.parse_args()

    with open(args.input, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames is None or args.email_column not in reader.fieldnames:
            print(f"column '{args.email_column}' not found", file=sys.stderr)
            return 1
        rows = list(reader)
        fieldnames = reader.fieldnames

    seen = set()
    kept = []
    duplicates = 0
    for row in rows:
        email = (row.get(args.email_column) or "").strip().lower()
        if args.by == "domain":
            key = email.rsplit("@", 1)[-1] if "@" in email else ""
        else:
            key = email
        if key and key in seen:
            duplicates += 1
            continue
        if key:
            seen.add(key)
        kept.append(row)

    print(f"total={len(rows)} kept={len(kept)} duplicates={duplicates}",
          file=sys.stderr)
    if args.dry_run:
        return 0

    out = open(args.out, "w", newline="", encoding="utf-8") if args.out else sys.stdout
    try:
        writer = csv.DictWriter(out, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(kept)
    finally:
        if args.out:
            out.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
