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
    # Week 1 — Linear algebra intuition (I)

    Stage 1 · starts 2026-12-14

    **Reading:** 3Blue1Brown, *Essence of Linear Algebra*, first half: vectors, linear transformations, matrix multiplication, determinants, inverse matrices and null space, dot products

    **Simulation exercise:** Use NumPy to apply a few 2×2 matrices to a grid and plot the result; confirm that the determinant is the factor by which area scales

    **Gallery task:** Open the repo; choose the tool for interactive pages
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Derivation and exercises

    **Key result:** _the result this week rests on, and where it is in the book_

    **Derivation in my own notation** (`$...$` inline, `$$...$$` on its own line):

    **Exercises** (pen and paper, about an hour this week):

    | Exercise | Done | Where I got stuck |
    | --- | --- | --- |
    |  |  |  |

    **Redone from memory:** _in week 4 of the month, redo the key derivation with the book closed and note what I could not reconstruct_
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
