# Application instructions

This Orionis application serves WebSocket connections. Start with [WebSocket routes](routes/websocket.py) and their registration in [bootstrap/app.py](bootstrap/app.py). Follow project instructions and flag any conflict with the framework guides or safety requirements.

Before changing a component, select this project's existing Python environment. Run each command and read its output.

```sh
python -I -B -m orionis.guidelines INDEX.md
python -I -B -m orionis.guidelines APPLICATION.md
```

Follow the index to the affected module's `docs/llms.txt`, then open the relevant chapter or API reference. Pass the path relative to the installed `orionis` package. For realtime hubs, read these resources.

```sh
python -I -B -m orionis.guidelines realtime/docs/llms.txt
python -I -B -m orionis.guidelines realtime/docs/en/hubs-and-methods.md
```

Choose the English (`en/`) or Spanish (`es/`) chapter referenced in the module summary. Check the release and resource origin printed by the reader and use documentation for the project's installed Orionis release.

If the module is missing, check the active interpreter and installed distribution. If this project uses that interpreter's user-site installation, use `-P` in place of `-I` for both reading and diagnosis, and confirm the guide origin belongs to that installation.

```sh
python -I -c "import sys; from importlib.metadata import distributions; print(sys.executable); print(next((d.version for d in distributions(name='orionis')), 'Orionis is absent from this interpreter.'))"
```

Select the project's interpreter if the path is unexpected. If the installed release lacks the reader or a bundled document, use the matching framework checkout or versioned documentation. Report missing references and any API details you could not verify. Keep project dependencies unchanged when looking up documentation.

Run the relevant application checks in [README.md](README.md) and report their results.
