"""Build the static site into _site/: export gallery pages and articles, render the index.

Usage (from the repo root):
    uv run python scripts/build_site.py               # full build
    uv run python scripts/build_site.py --no-export   # index only (fast preview)
    uv run python -m http.server -d _site 8000        # then open http://localhost:8000/
"""

import argparse
import html
import os
import shutil
import stat
import subprocess
import sys
from pathlib import Path
from string import Template
from typing import Literal
from urllib.parse import quote

from config import ROOT, plan_file
from pages import PageMeta, PageMetaError, read_page_meta
from progress import Summary, headline, summarize_repo
from schedule import ScheduleError
from textio import read_exact, write_exact

REPO_URL = "https://github.com/Josh-VonNeumann/decision-science-ai-eval"


class BuildError(Exception):
    pass


def collect(directory: Path) -> list[PageMeta]:
    pages = []
    for path in sorted(directory.glob("*.py")):
        if path.name.startswith("_"):
            continue
        meta = read_page_meta(path)
        if meta is None:
            print(f"Warning: {path.name} has no '# /// page' header; skipped", file=sys.stderr)
            continue
        pages.append(meta)
    return pages


def _e(text: str) -> str:
    return html.escape(text, quote=True)


def _progress_html(s: Summary) -> str:
    return (
        f'<p class="stage">{_e(s.stage_name)}</p>\n'
        f'<progress value="{s.done_weeks}" max="{s.total_weeks}">{s.done_weeks} of {s.total_weeks} weeks</progress>\n'
        f'<p class="facts"><span class="now">{_e(headline(s))}</span>'
        f"<span>Weeks {s.done_weeks} / {s.total_weeks}</span>"
        f"<span>Hours {s.hours:g} / {s.hours_target}</span>"
        f"<span>Checkpoints {s.checkpoints_passed} / {s.checkpoints_total}</span></p>"
    )


def _gallery_html(pages: list[PageMeta], repo_url: str) -> str:
    if not pages:
        return '<p class="empty">Coming soon</p>'
    items = []
    for p in pages:
        week = f'<span class="meta">Week {p.week}</span>' if p.week is not None else ""
        source = f"{repo_url}/blob/main/gallery/{quote(p.path.name)}"
        items.append(
            f'<li class="card"><a class="card-link" href="gallery/{_e(p.slug)}.html">'
            f"<h3>{_e(p.title)}</h3><p>{_e(p.summary)}</p></a>"
            f'<div class="card-foot">{week}<a class="source" href="{_e(source)}">Source</a></div></li>'
        )
    return '<ul class="cards">\n' + "\n".join(items) + "\n</ul>"


def _articles_html(pages: list[PageMeta]) -> str:
    if not pages:
        return '<p class="empty">Coming soon</p>'
    items = []
    for p in pages:
        when = f"<time>{_e(p.date)}</time>" if p.date else ""
        items.append(
            f'<li>{when}<a href="articles/{_e(p.slug)}.html">{_e(p.title)}</a><p>{_e(p.summary)}</p></li>'
        )
    return '<ul class="writing">\n' + "\n".join(items) + "\n</ul>"


def render_index(gallery: list[PageMeta], articles: list[PageMeta], summary: Summary, repo_url: str = REPO_URL) -> str:
    shown = sorted((p for p in gallery if not p.draft), key=lambda p: (p.week is None, p.week or 0, p.title))
    posts = [p for p in articles if not p.draft]
    posts = sorted((p for p in posts if p.date), key=lambda p: p.date, reverse=True) + [p for p in posts if not p.date]
    template = Template(read_exact(ROOT / "site" / "index.html"))
    return template.substitute(
        progress=_progress_html(summary),
        gallery=_gallery_html(shown, repo_url),
        articles=_articles_html(posts),
        repo_url=_e(repo_url),
        plan_url=_e(f"{repo_url}/blob/main/plans/{quote(plan_file().name)}"),
        updated=summary.today.isoformat(),
    )


def export_page(meta: PageMeta, kind: Literal["gallery", "article"], out: Path) -> Path:
    folder = "gallery" if kind == "gallery" else "articles"
    dest = out / folder / f"{meta.slug}.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    if kind == "gallery" or meta.interactive:
        args = ["export", "html-wasm", str(meta.path), "-o", str(dest), "--mode", "run", "--single-file", "-f"]
    else:
        args = ["export", "html", str(meta.path), "-o", str(dest), "--no-include-code", "-f"]
    env = {**os.environ, "PYTHONIOENCODING": "utf-8", "PYTHONUTF8": "1"}
    r = subprocess.run(
        [sys.executable, "-m", "marimo", *args],
        capture_output=True, text=True, encoding="utf-8", errors="replace", env=env,
    )
    if r.returncode != 0 or not dest.exists():
        tail = "\n".join((r.stderr or r.stdout).splitlines()[-20:])
        raise BuildError(f"{meta.path.name}: marimo export failed\n{tail}")
    return dest


def _make_writable_and_retry(func, path, exc) -> None:
    for p in (path, os.path.dirname(path)):
        try:
            os.chmod(p, stat.S_IREAD | stat.S_IWRITE | stat.S_IEXEC)
        except OSError:
            pass
    func(path)


def _clear(out: Path) -> None:
    """Delete a previous build. OneDrive marks synced folders read-only, which plain rmtree can't remove on Windows."""
    shutil.rmtree(out, onexc=_make_writable_and_retry)


def build(out: Path, export: bool = True) -> None:
    out = out.resolve()
    if out == ROOT or out in ROOT.parents:
        raise BuildError(f"refusing to delete {out}")
    if out.is_dir() and any(out.iterdir()) and not (out / ".nojekyll").exists():
        raise BuildError(f"refusing to write into {out}: it is not empty and is not a previous site build")
    if export and out.exists():  # a full build starts clean; --no-export keeps earlier exports
        _clear(out)
    out.mkdir(parents=True, exist_ok=True)
    gallery = collect(ROOT / "gallery")
    articles = collect(ROOT / "articles")
    if export:
        for meta in gallery:
            export_page(meta, "gallery", out)
        for meta in articles:
            export_page(meta, "article", out)
    write_exact(out / "index.html", render_index(gallery, articles, summarize_repo()))
    shutil.copy2(ROOT / "site" / "style.css", out / "style.css")
    (out / ".nojekyll").write_bytes(b"")
    listed = sum(not p.draft for p in gallery), sum(not p.draft for p in articles)
    where = out.relative_to(ROOT).as_posix() if out.is_relative_to(ROOT) else out.as_posix()
    print(f"Built {listed[0]} gallery pages and {listed[1]} articles ({len(gallery) + len(articles)} exported incl. drafts) -> {where}")


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(prog="build_site.py", description="Build the static site into _site/.")
    p.add_argument("--out", type=Path, default=ROOT / "_site")
    p.add_argument("--no-export", action="store_true", help="only render the index")
    args = p.parse_args(argv)
    try:
        build(args.out, export=not args.no_export)
    except KeyError as e:
        print(e.args[0] if e.args else str(e), file=sys.stderr)
        return 1
    except (BuildError, PageMetaError, ScheduleError, ValueError, OSError) as e:
        print(e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    sys.stderr.reconfigure(errors="replace")
    sys.exit(main(sys.argv[1:]))
