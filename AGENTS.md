# Orionis Server-rendered views

Trace `bootstrap/app.py` through `routes/web.py` to `app/http/controllers/` and `resources/views/`. The `/` route renders `resources/views/welcome.html`. API and console registrations live in `routes/api.py` and `routes/console.py`.

With Orionis 1.19.1 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find Route.view --lang es --module view
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines view/docs/es/rendering-templates.md --lines 32:45
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. For view changes, check the initial HTML and guest access to `/home`. Report any gaps.
