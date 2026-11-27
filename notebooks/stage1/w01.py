import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="Week 1")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Week 1 — 線性代數直觀（上）

    Stage 1 · starts 2026-11-30

    **Reading:** 3Blue1Brown《線性代數的本質》前半：向量、線性變換、矩陣乘法、行列式、反矩陣與零空間、內積

    **Simulation exercise:** 用 NumPy 把幾個 2×2 矩陣作用在網格上畫出來，確認行列式就是面積的縮放倍數

    **Gallery task:** 開 repo，選定做互動頁面的工具

    > Rewrite these lines in English in your own words.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Concept 1: _name_

    **What I expect to see:**
    """)
    return


@app.cell
def _():
    # Design this simulation yourself.
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What I actually saw:**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Concept 2: _name_

    **What I expect to see:**
    """)
    return


@app.cell
def _():
    # Design this simulation yourself.
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **What I actually saw:**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## One figure

    The single figure that best sums up this week.
    """)
    return


@app.cell
def _():
    # Your one figure.
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## 30-second explanation

    1.
    2.
    3.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Still unclear

    -
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Gallery candidate

    Which simulation deserves a gallery page, and what should a reader be able to change?
    """)
    return


if __name__ == "__main__":
    app.run()
