"""The only tests that read the live plan files. They check validity, not progress, so a typo
in a Status cell or checkbox fails CI with a clear message while recorded progress never does."""

from checkpoints import parse_checkpoints
from config import plan_file, stage_config
from schedule import load_schedule


def test_live_schedule_is_valid():
    assert [w.number for w in load_schedule(stage_config(1).schedule)] == list(range(1, 27))


def test_live_plan_has_four_stage1_checkpoints():
    assert len(parse_checkpoints(plan_file().read_text(encoding="utf-8"))[1]) == 4
