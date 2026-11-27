import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="Week {{WEEK}}")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    # Week {{WEEK}} — {{TOPIC}}

    Stage {{STAGE}} · starts {{START}}

    **Reading:** {{READING}}

    **Simulation exercise:** {{EXERCISE}}

    **Gallery task:** {{SIDE_PROJECT}}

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
