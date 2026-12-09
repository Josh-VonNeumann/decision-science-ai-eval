import ast
import dataclasses

import pytest

from config import stage_config
from helpers import FIX_SCHEDULE, ROOT, copy_repo_bits
from new_week import create_week_notebook, render_notebook
from schedule import ScheduleError, load_schedule

TPL = (ROOT / "notebooks/_template.py").read_text(encoding="utf-8")
S1 = stage_config(1)


def test_week1_renders_and_parses(tmp_path):
    path, created = create_week_notebook(1, root=copy_repo_bits(tmp_path))
    src = path.read_text(encoding="utf-8")
    assert created and path.name == "w01.py" and "Linear algebra intuition (I)" in src and "2026-11-30" in src
    ast.parse(src)
    assert "{{" not in src


def test_template_has_derivation_and_exercises_before_concepts():
    # The plan: theory first. Derive the key result and work exercises, then simulate.
    assert "## Derivation and exercises" in TPL
    assert TPL.index("## Derivation and exercises") < TPL.index("## Concept 1")
    assert "**Redone from memory:**" in TPL


def test_never_overwrites(tmp_path):
    root = copy_repo_bits(tmp_path)
    path, _ = create_week_notebook(1, root=root)
    path.write_text("mine", encoding="utf-8")
    assert create_week_notebook(1, root=root) == (path, False) and path.read_text(encoding="utf-8") == "mine"


def test_all_26_weeks_parse():
    for w in load_schedule(FIX_SCHEDULE):
        ast.parse(render_notebook(TPL, w, 1))


def test_hostile_cell_text_still_parses():
    w = dataclasses.replace(load_schedule(FIX_SCHEDULE)[0], exercise='say """hi""" \\')
    ast.parse(render_notebook(TPL, w, 1))


def test_unknown_week(tmp_path):
    with pytest.raises(ScheduleError):
        create_week_notebook(99, root=copy_repo_bits(tmp_path))
