# CBF workspace

Here we work on new CAD models made with [CBF](https://github.com/brainboxemb/lib.py.cad.cbf).
A model may be half done. When it is finished, it goes to the
[catalog](https://github.com/brainboxemb/catalog.cad.cbf).

**[See all models, with pictures](https://github.com/brainboxemb/workspace.cad.cbf/tree/build/main)**

| | Workspace | Catalog |
| --- | --- | --- |
| Models | being worked on | finished |
| Must build in SolidCraft and MitCAD | yes | yes |
| Expected volume and size in the header | compared when they are there | needed |
| A model that fails | is shown as refused | stops the output |

After every merge, GitHub writes the output to
[`build/main`](https://github.com/brainboxemb/workspace.cad.cbf/tree/build/main): for each model a
page with its source, pictures, measurements, commands and STEP files. It is made with
[the tools of the catalog](https://github.com/brainboxemb/catalog.cad.cbf/blob/main/docs/architecture/workspace.md),
so it looks the same. To see the pages of a pull request, start the workflow `Check` under Actions
with its number. That writes `build/pr-N`.

## Set up

Put the catalog beside this repository. Its models can then be used here, and it brings the
tools and the right version of CBF.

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

1. Copy the folder `models/example/` to `models/<name>/`, and call the file `<name>.py`, as in the
   catalog.
2. Write `design.md` beside it. Keep it short: the choices and why, the calculations, and what was
   not checked. A calculation that is more than a few lines goes in a Python file beside it, such as
   [`calculation.py`](models/hub75_tube_clamp/calculation.py) of the tube clamp.
3. Check that it builds:

   ```sh
   .venv/bin/python workspace.py measure                      # all models, in both programs
   .venv/bin/python workspace.py measure hub --cad mitcad     # models with "hub" in their name
   .venv/bin/python workspace.py output                       # make the pages, in build/output/
   ```

**Use a model from the catalog** with its name: `import star_knob`, and then
`star_knob.StarKnob(bore=12)`. The file `proj.yml` beside your model says where to find it:

```yaml
import_paths:
  - ../../../catalog.cad.cbf/models
```

A model that uses no other model does not need this file. Give a model a name that is not in the
catalog yet, so that it is clear which one an import means.

## Move a finished model to the catalog

1. Move the folder `models/<name>/` to `models/` in the catalog. The code and its imports stay
   the same, but it needs no `proj.yml` there. Models from here that it imports must go too.
2. Complete the header with `expected`: the volume and size, and how you know them.
   [What the fields mean](https://github.com/brainboxemb/catalog.cad.cbf/blob/main/docs/architecture/model-folder.md).
3. Follow [the steps of the catalog](https://github.com/brainboxemb/catalog.cad.cbf/blob/main/CONTRIBUTING.md#add-or-change-a-model).
4. When it is merged there, remove the folder here. Models here that import it keep working.

[License](LICENSE.md): the models CC BY-NC-SA 4.0, the other code MIT.
