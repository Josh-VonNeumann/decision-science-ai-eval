---
description: Turn a simulation from a weekly notebook into a Statistical Intuition Gallery page (gallery/<slug>.py) with reader controls, preview it, and publish when approved. Use when the user says "publish", "make a gallery page", or works on the weekend side project.
argument-hint: "<NOTEBOOK>"
---

# Publish to the gallery

1. Read the notebook. Ask the user, in one message:
   - Which simulation (cell) should become the page?
   - Which parameters should a reader be able to change, and over what ranges?
   - The slug: a lowercase-hyphen English name, e.g. `clt`, `p-value-null`, `peeking`.
2. Create `gallery/<slug>.py` as a marimo app with this header at the very top:

   ```
   # /// page
   # title = "…"
   # summary = "…one sentence…"
   # week = N
   # tags = ["…"]
   # draft = true
   # ///
   ```

3. Copy the user's simulation code **verbatim**. Your only additions:
   - `mo.ui` controls (sliders, dropdowns) wired to its parameters
   - a fixed random seed, if the user's code has none (say so)
   - markdown headings for the user to fill: "What you're seeing", "Try this", "Why it happens"

   Do not improve the statistics. Point out problems instead (tutor rule).
4. Check that it can run in the browser (Pyodide).
   - NumPy, SciPy, pandas, matplotlib and Altair are fine.
   - PyMC is not. Suggest a NumPy version (grid approximation, hand-written Metropolis) or precomputed results.
   - Prefer Altair or English labels in matplotlib, because there are no CJK fonts in the browser.
5. Run `uv run marimo check gallery/<slug>.py` and fix any structural errors.
6. Tell the user to preview with `uv run marimo run gallery/<slug>.py`. It's a local server, so they run it themselves.
7. When the user approves:
   - set `draft = false`
   - run `uv run python scripts/build_site.py`
   - show the result line, then ask "Commit and push?"

   Pushing publishes the page.
