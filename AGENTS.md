# Application instructions

This Orionis application serves WebSocket connections. Start with [WebSocket routes](routes/websocket.py) and their registration in [bootstrap/app.py](bootstrap/app.py). Follow project instructions and flag any conflict with the framework guides or safety requirements.

Before changing a component, select this project's existing Python environment. Run each command and read its output.

```sh
python -I -B -m orionis.guidelines INDEX.md
python -I -B -m orionis.guidelines APPLICATION.md
```

Read the guides the index lists for the task with the same command and the corresponding filename. Check the installed version and resource origin printed by the reader.

If the module is missing, check the active interpreter and installed distribution. If this project uses that interpreter's user-site installation, use `-P` in place of `-I` for both reading and diagnosis, and confirm the guide origin belongs to that installation.

```sh
python -I -c "import sys; from importlib.metadata import distributions; print(sys.executable); print(next((d.version for d in distributions(name='orionis')), 'Orionis is absent from this interpreter.'))"
```

Select the project's interpreter if the path is unexpected. If that environment has Orionis but lacks the reader, report that the installed release has no accessible guides. Leave dependencies untouched and use only guidance available for this project and version.

Run the relevant application checks in [README.md](README.md) and report their results.
