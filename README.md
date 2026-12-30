# CBF workspace

Here we work on new CAD models made with [CBF](https://github.com/brainboxemb/lib.py.cad.cbf).
A model may be half done. When it is finished, it goes to the
[catalog](https://github.com/brainboxemb/catalog.cad.cbf).

| | Workspace | Catalog |
| --- | --- | --- |
| Models | being worked on | finished |
| GitHub checks | that it builds in SolidCraft and MitCAD | also its volume and size, and makes pictures |
| Expected values in the header | not needed | needed |

## Set up

Put the catalog beside this repository. Its models can then be used here, and it brings the
right version of CBF.

```sh
git clone https://github.com/brainboxemb/workspace.cad.cbf
git clone https://github.com/brainboxemb/catalog.cad.cbf
cd workspace.cad.cbf
python -m venv .venv
.venv/bin/python -m pip install -e ../catalog.cad.cbf
```

On Windows the program is `.venv\Scripts\python`. SolidCraft comes by itself, the first time
that you use it. For MitCAD, put `mitcad-cli` on the PATH.

## Make a model

1. Copy `models/example/example.py` to `models/<name>/<name>.py`, the same place as in the
   catalog.
2. Check that it builds:

   ```sh
   .venv/bin/python build.py                    # all models, in SolidCraft
   .venv/bin/python build.py hub --cad mitcad   # models with "hub" in their name, in MitCAD
   ```

**Use a model from the catalog** with its name: `import star_knob`, and then
`star_knob.StarKnob(bore=12)`. Models here can import each other in the same way. So give a
model a name that is not in the catalog yet; with two the same, the import gives an error.

## Move a finished model to the catalog

1. Move the folder `models/<name>/` to `models/` in the catalog. The code and its imports stay
   the same. Models from here that it imports must go too.
2. Complete the header with `expected`: the volume and size, and how you know them.
   [What the fields mean](https://github.com/brainboxemb/catalog.cad.cbf/blob/main/docs/architecture/model-folder.md).
3. Follow [the steps of the catalog](https://github.com/brainboxemb/catalog.cad.cbf/blob/main/CONTRIBUTING.md#add-or-change-a-model).
4. When it is merged there, remove the folder here. Models here that import it keep working.

[License](LICENSE.md): the models CC BY-NC-SA 4.0, the other code MIT.
