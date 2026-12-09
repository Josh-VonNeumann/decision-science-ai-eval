"""The only tests that read the live plan files. They check validity, not progress, so a typo
in a Status cell or checkbox fails CI with a clear message while recorded progress never does."""

from checkpoints import parse_checkpoints
from config import plan_file, stage_config
from schedule import load_schedule


def test_live_schedule_is_valid():
    assert [w.number for w in load_schedule(stage_config(1).schedule)] == list(range(1, 59))


def test_live_plan_has_checkpoints_for_every_stage():
    counts = {s: len(cps) for s, cps in parse_checkpoints(plan_file().read_text(encoding="utf-8")).items()}
    assert counts == {1: 8, 2: 8, 3: 8, 4: 4, 5: 5}
