# Orionis Full application

Check `bootstrap/app.py` for middleware and providers. Follow the active entry in `routes/web.py`, `routes/api.py`, `routes/ai.py`, `routes/websocket.py` or `routes/console.py`. Scheduled tasks live in `app/console/scheduler.py`.

For browser accounts, start at `routes/web.py` and follow `Route.auth` into `app/http/controllers/auth/`. Form schemas live in `app/http/schemas/`. Check `app/services/account_origin.py` for verification and reset links. Read application settings through the injected `IApplication` and declare environment mappings in `config/`. Keep account mail outside the public disk.

Password fields share `resources/views/partials/password.html` and `storage/app/public/js/password.js`. Update both JSON catalogs in `resources/lang/` when changing user-facing text.

With Orionis 1.19.1 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find Route.get --lang es --module http
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines http/docs/es/routing.md --lines 19:36
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. For web changes, verify `/` and the authentication guard on `/home`. Report any gaps.
