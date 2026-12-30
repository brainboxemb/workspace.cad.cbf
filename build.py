"""Checks that every model in models/ can be built. The catalog checks much more.

    python build.py                      # all models, in SolidCraft
    python build.py hub --cad mitcad     # models with "hub" in their name, in MitCAD

A model can import the other models here, and those in the catalog.
"""

import argparse
import sys
import time
from pathlib import Path

from cbf.backends import BACKENDS
from cbf.errors import CbfError
from cbf.forge import Forge

ROOT = Path(__file__).resolve().parent
MODELS = ROOT / "models"
CATALOG = ROOT.parent / "catalog.cad.cbf" / "models"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("word", nargs="?", default="", help="part of a model name")
    parser.add_argument("--cad", choices=BACKENDS, default="solidcraft")
    asked = parser.parse_args()

    if not CATALOG.is_dir():
        print(f"The catalog is not in {CATALOG.parent}. See README.md.")
        return 1
    folders = sorted(path for path in MODELS.iterdir() if path.is_dir())
    folders = [path for path in folders if path.name[0] not in "._"]
    folders = [path for path in folders if asked.word in path.name]
    if not folders:
        print(f"No model has {asked.word!r} in its name.")
        return 1
    # Build all of them, also after a failure.
    return 0 if all([_report(folder, asked.cad) for folder in folders]) else 1


def _report(folder: Path, cad: str) -> bool:
    start = time.monotonic()
    try:
        solids = _build(folder / f"{folder.name}.py", cad)
        answer = f"ok, {solids} solid{'s' if solids > 1 else ''}"
    except Exception as error:  # A model or a program can fail in any way; go on.
        answer = f"FAILED\n  {error or type(error).__name__}"
        solids = 0
    seconds = time.monotonic() - start
    print(f"{folder.name} in {cad} ({seconds:.1f} s): {answer}", flush=True)
    return solids > 0


def _build(file: Path, cad: str) -> int:
    """Build a model in a program of its own, and return the number of solids."""
    if not file.is_file():
        raise CbfError(f"{file.relative_to(ROOT)} does not exist.")
    forge = Forge(BACKENDS[cad](), model_path=[MODELS, CATALOG])
    model = forge.load_model(file)
    with forge:
        forge.build(model)
        solids = len(forge.measure())
    if not solids:
        raise CbfError("Nothing is left of the model.")
    return solids


if __name__ == "__main__":
    sys.exit(main())
