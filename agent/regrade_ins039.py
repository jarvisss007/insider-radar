#!/usr/bin/env python3
"""INS-039 regrade of two tied rows - ruled by Anupam 2026-12-29 ("All recommended", question 29).

    /opt/anaconda3/bin/python agent/regrade_ins039.py            # dry run: prints before -> after, writes nothing
    /opt/anaconda3/bin/python agent/regrade_ins039.py --apply    # writes, under the book lock (BOOK-001)
    --ledger PATH                                                # work on a copy

RULED: compare at the precision the entry was written in; a tie is WRONG; TROX and RWAY are regraded through the lab's writer. That is his explicit
ruling under BENCH-002, for these two rows and no other. Both had been graded right on the residue of Yahoo's 32-bit close (1.86 served as
1.8600000143051147, 6.69 as 6.690000057220459).

WHAT IS WRITTEN. On each row: `outcome` right -> wrong, and a stamp at the end of `thesis` that keeps the old outcome. No other field, row or column.
A row must match every value below, at its line, or nothing at all is written. A row that already carries the stamp is skipped, so a second run is a no-op.
"""
import argparse
import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import stale_quote as Q  # noqa: E402  (write-path helpers: the book lock and the atomic csv)

LEDGER = os.path.join(HERE, "ledger.csv")
MARK = "[REGRADED under INS-039"
RULED = [   # file line, then the row exactly as recorded
    (85, dict(date="2026-08-19", ticker="RWAY", call="long", price_at_call="6.69", check_date="2026-09-18", price_at_check="6.69", outcome="right")),
    (420, dict(date="2026-11-24", ticker="TROX", call="long", price_at_call="1.86", check_date="2026-12-24", price_at_check="1.86", outcome="right")),
]


def stamp(want):
    return (f" {MARK}, ruled by Anupam 2026-12-29: outcome was right, now wrong. {want['price_at_call']} -> {want['price_at_check']} is a tie at the "
            f"precision the entry was written in, and a tie is wrong; it had been graded right on 32-bit float residue.]")


def regrade(rows):
    """(done, skipped, refused); edits `rows` in place. rows[0] is file line 2."""
    done, skipped, refused = [], [], []
    for line, want in RULED:
        name = f"line {line} {want['ticker']} {want['date']}"
        r = rows[line - 2] if line - 2 < len(rows) else None
        if r is None:
            refused.append(f"{name}: no such line"); continue
        if MARK in (r.get("thesis") or "") and all(r.get(k) == (v if k != "outcome" else "wrong") for k, v in want.items()):
            skipped.append(f"{name}: already regraded"); continue
        off = [f"{k} is {r.get(k)!r}, expected {v!r}" for k, v in want.items() if r.get(k) != v]
        if off or MARK in (r.get("thesis") or ""):
            refused.append(f"{name}: {'; '.join(off) or 'carries the stamp but is not regraded'}"); continue
        r["outcome"] = "wrong"
        r["thesis"] += stamp(want)
        done.append(f"{name}: outcome right -> wrong")
    return done, skipped, refused


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--ledger", default=LEDGER)
    a = ap.parse_args(argv)
    if a.apply:
        if not Q._ATOM:
            print("REFUSED: stock-radar/atomicio.py did not load, so the book cannot be locked; nothing written"); return 1
        Q._ATOM.hold_book(a.ledger)
    with open(a.ledger, newline="") as fh:
        text = fh.read()
    header = next(csv.reader(io.StringIO(text)))
    rows = list(csv.DictReader(io.StringIO(text)))
    same = io.StringIO()
    w = csv.DictWriter(same, fieldnames=header); w.writeheader(); w.writerows(rows)
    if same.getvalue() != text:
        print("REFUSED: the ledger does not round-trip byte for byte, so other rows could change; nothing written"); return 1
    done, skipped, refused = regrade(rows)
    write = a.apply and bool(done) and not refused
    if write:
        Q._atomic_csv(a.ledger, header, rows)
    print(f"INS-039 regrade {'APPLIED' if write else 'DRY RUN' if not a.apply else 'NOTHING WRITTEN'} - {len(done)} to regrade, {len(skipped)} already done, "
          f"{len(refused)} refused ({a.ledger})")
    for tag, xs in (("REGRADE", done), ("SKIPPED", skipped), ("REFUSED", refused)):
        for x in xs:
            print(f"  {tag}  {x}")
    n = {o: sum(r["outcome"] == o for r in rows) for o in ("right", "wrong")}
    print(f"  book {'after' if write or not a.apply else 'as computed'}: {n['right']} right / {n['wrong']} wrong")
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main())
