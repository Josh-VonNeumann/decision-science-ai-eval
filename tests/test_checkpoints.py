import pytest

from checkpoints import parse_checkpoints, tick
from helpers import ROOT

PLAN = ROOT / "plans" / "統計與量化分析學習計畫.md"


def test_real_plan_checkpoints():
    cps = parse_checkpoints(PLAN.read_text(encoding="utf-8"))
    assert [len(cps[s]) for s in (1, 2, 3)] == [4, 4, 4]
    assert cps[1][0].text.startswith("不看書，能用模擬算出") and not any(c.done for c in cps[1])
    assert [c.number for c in cps[1]] == [1, 2, 3, 4]


def test_tick_marks_only_that_box():
    text = PLAN.read_text(encoding="utf-8")
    new = tick(text, 1, 3)
    assert sum(a != b for a, b in zip(text.splitlines(), new.splitlines())) == 1
    cps = parse_checkpoints(new)
    assert cps[1][2].done and sum(c.done for v in cps.values() for c in v) == 1


def test_uppercase_x_is_done():
    assert parse_checkpoints("## 階段一：x\n- [X] a\n")[1][0].done


def test_tick_unknown_raises():
    with pytest.raises(KeyError):
        tick(PLAN.read_text(encoding="utf-8"), 1, 9)
