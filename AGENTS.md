# Application instructions

This Orionis application uses the full skeleton. See [bootstrap/app.py](bootstrap/app.py) for its routes, scheduler and middleware. Follow project instructions and flag any conflict with the framework guides or safety requirements.

Run guide commands from the project root using the existing uv environment. Use `uv run --no-sync` so reading documentation does not sync dependencies. Do not rely on `python` from PATH: it may successfully load guides for a different Orionis release.

```sh
uv run --no-sync python -I -B -m orionis.guidelines INDEX.md
uv run --no-sync python -I -B -m orionis.guidelines APPLICATION.md
```

Follow the index to the affected module's `docs/llms.txt`, then open the relevant chapter or API reference. Pass the path relative to the installed `orionis` package. For application startup and shutdown, read these resources.

```sh
uv run --no-sync python -I -B -m orionis.guidelines foundation/docs/llms.txt
uv run --no-sync python -I -B -m orionis.guidelines foundation/docs/en/application-lifecycle.md
```

Choose the English (`en/`) or Spanish (`es/`) chapter referenced in the module summary. Before relying on a guide, verify that its header reports the Orionis version in [uv.lock](uv.lock) and a resource from the project's installation.

If the reader is missing or its header is unexpected, check the interpreter and distribution in the same environment:

```sh
uv run --no-sync python -I -c "import sys; from importlib.metadata import version; print(sys.executable); print(version('orionis'))"
```

Report a missing or mismatched installation rather than falling back to global Python. If the locked release lacks the reader or a bundled document, use a framework checkout or versioned documentation for that exact release. Report any reference or API detail you could not verify.

Run the relevant application checks in [README.md](README.md) and report their results. If the test banner raises `UnicodeEncodeError` in a Windows terminal, retry with UTF-8 output (PowerShell):

```powershell
$env:PYTHONIOENCODING = 'utf-8'
uv run --no-sync orionis test
```
