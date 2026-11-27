Frozen copies of the plan files (English, as of 2026-11-27, nothing started) and a demo page.
Tests read these instead of the live files, so recording progress in `plans/` never breaks CI.
`test_live_plans.py` is the only test that reads the live plan files, and it checks only that they parse.
