# Orionis Blank application

Start in `bootstrap/app.py`. Follow the selected registration into `routes/`, `bootstrap/lifespan.py` or `app/providers/app_service_provider.py`. The starter registers route files even when they are empty.

With Orionis 1.19.3 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find app.create --lang es --module foundation
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines foundation/docs/es/application-lifecycle.md --lines 6:17
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. For HTTP changes, verify `/up` and the affected route. Report any gaps.
