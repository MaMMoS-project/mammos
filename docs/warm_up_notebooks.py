"""Run one-time setup steps before the docs notebooks are executed.

Some libraries print a message the first time they are used. For example,
trame-vtklocal prints when it downloads its VTK WASM files on the first pyvista
plot. If that happens while the docs are built, the message ends up in a
notebook's output. This script executes a generated notebook that does the same
things twice, and fails if the second run still prints anything.
"""

import nbclient
import nbformat

# trame-vtklocal downloads in a background task of the kernel. Waiting for it
# in the same cell keeps the kernel alive until it is done and attributes its
# message to this cell; output arriving after a cell has finished is lost.
CELLS = [
    """\
import pyvista as pv
from trame_vtklocal.module.wasm import wasm_downloaded

pv.set_jupyter_backend("html")
pv.Sphere().plot()
await wasm_downloaded()
""",
]


def run() -> list[str]:
    """Execute the warm-up notebook once and return its stdout/stderr text."""
    nb = nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell(c) for c in CELLS])
    nbclient.NotebookClient(nb, timeout=600).execute()
    return [
        output["text"]
        for cell in nb.cells
        for output in cell.outputs
        if output["output_type"] == "stream"
    ]


def main() -> None:
    """Warm up, then check that a second run prints nothing."""
    print("".join(run()))
    if leftover := run():
        raise SystemExit(
            "The warm-up notebook still prints on a second run:\n" + "".join(leftover)
        )


if __name__ == "__main__":
    main()
