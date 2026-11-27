# /// page
# title = "Pipeline check"
# summary = "Proves the WASM export and deploy work."
# week = 0
# tags = ["meta"]
# draft = true
# ///

import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="Pipeline check")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    n = mo.ui.slider(1, 100, value=10, label="n")
    n
    return (n,)


@app.cell
def _(mo, n):
    mo.md(f"The slider is at **{n.value}**. If you can move it, Python is running in your browser.")
    return


if __name__ == "__main__":
    app.run()
