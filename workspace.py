"""Builds the models in models/ with the tools of the catalog, and makes their pages.

    python workspace.py measure                        # all models, in both programs
    python workspace.py measure hub --cad solidcraft   # models with "hub" in their name
    python workspace.py output                         # the pages, in build/output/
    python workspace.py changes                        # what differs from build/main

How it works: https://github.com/brainboxemb/catalog.cad.cbf/blob/main/docs/architecture/workspace.md
"""

import sys
from pathlib import Path

from catalog.__main__ import main
from catalog.models import CATALOG, Repository

WORKSPACE = Repository(
    name="workspace",
    root=Path(__file__).resolve().parent,
    url="https://github.com/brainboxemb/workspace.cad.cbf",
    uses=CATALOG,
)

if __name__ == "__main__":
    sys.exit(main(WORKSPACE, prog="python workspace.py"))
