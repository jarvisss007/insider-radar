"""INS-039: agent/regrade_ins039.py regrades RWAY and TROX and nothing else. Every write goes to a temp ledger."""
import csv
import importlib.util
import io
import os

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
_sp = importlib.util.spec_from_file_location("regrade_ins039", os.path.join(HERE, "..", "agent", "regrade_ins039.py"))
R = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(R)
if not R.Q._ATOM:
    pytest.skip("needs stock-radar/atomicio.py", allow_module_level=True)
COLS = ["date", "ticker", "call", "thesis", "price_at_call", "check_date", "price_at_check", "outcome", "stale_quote", "tags", "void_reason"]


def _ledger(tmp_path, **over):
    ruled = dict(R.RULED)
    rows = [dict(ruled.get(n, dict(date="2026-08-01", ticker=f"T{n}", call="long", price_at_call="2.00", check_date="2026-09-01", price_at_check="2.10",
                                   outcome="right")), thesis='[insider] a, "quoted" note', stale_quote="no", tags="fund") for n in range(2, 431)]
    rows[420 - 2].update(over)
    p = tmp_path / "ledger.csv"
    with open(p, "w", newline="") as f:
        w = csv.DictWriter(f, COLS); w.writeheader(); w.writerows(rows)
    return p


def _rows(b):
    return list(csv.DictReader(io.StringIO(b.decode())))


def test_dry_by_default(tmp_path, capsys):
    p = _ledger(tmp_path); before = p.read_bytes()
    assert R.main(["--ledger", str(p)]) == 0
    assert p.read_bytes() == before and "DRY RUN - 2 to regrade" in capsys.readouterr().out


def test_apply_changes_two_fields_on_two_lines_and_a_second_run_is_a_no_op(tmp_path):
    p = _ledger(tmp_path); before = p.read_bytes()
    assert R.main(["--ledger", str(p), "--apply"]) == 0
    after = p.read_bytes()
    a, b = before.split(b"\r\n"), after.split(b"\r\n")
    assert [i + 1 for i, (x, y) in enumerate(zip(a, b)) if x != y] == [85, 420] and len(a) == len(b)
    for line in (85, 420):
        x, y = _rows(before)[line - 2], _rows(after)[line - 2]
        assert {k for k in x if x[k] != y[k]} == {"outcome", "thesis"} and y["outcome"] == "wrong"
        assert y["thesis"].startswith(x["thesis"]) and "INS-039" in y["thesis"] and "2026-12-29" in y["thesis"] and "was right" in y["thesis"]
    assert R.main(["--ledger", str(p), "--apply"]) == 0 and p.read_bytes() == after


@pytest.mark.parametrize("over", [{"price_at_check": "1.87"}, {"ticker": "TROY"}, {"outcome": "wrong"}, {"call": "short"}])
def test_one_mismatch_writes_nothing_at_all(tmp_path, over, capsys):
    p = _ledger(tmp_path, **over); before = p.read_bytes()
    assert R.main(["--ledger", str(p), "--apply"]) == 1
    assert p.read_bytes() == before and "NOTHING WRITTEN" in capsys.readouterr().out
