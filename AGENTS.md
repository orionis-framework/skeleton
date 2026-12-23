# Orionis Slim API

Trace `bootstrap/app.py` to `routes/api.py`. The `/api` group maps `GET /api/example` to `HomeController.health` in `app/http/controllers/home_controller.py`. The response schema lives in `app/http/schemas/health_response.py`. `/up` is the separate health endpoint.

Read settings through an injected `IApplication` and declare environment mappings in `config/`. Swagger UI at `/docs` loads `/openapi.json` by default. See `config/openapi.py` for metadata. Keep the API route's `.document()` metadata consistent with its middleware and response schema. See `tests/test_example.py` for synchronous and asynchronous tests independent of the sample API.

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

Verify changes with `uv run --no-sync orionis tests`. For endpoint changes, verify the status, content type and JSON body. Report any gaps.
