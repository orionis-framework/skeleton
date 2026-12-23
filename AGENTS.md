# Orionis MCP server

Follow `bootstrap/app.py` to `routes/ai.py` and `app/mcp/servers/example.py`. The same server handles HTTP at `POST /mcp` and stdio via `uv run orionis mcp:start example`. Use `uv run orionis mcp:list` to check both registrations. Keep stdout reserved for JSON-RPC during stdio sessions.

Check `config/mcp.py` for the MCP origin policy and `config/http.py` for HTTP CORS. Both read `CORS_ALLOW_ORIGINS`. Use the injected `IApplication` to read settings outside configuration files.

With Orionis 1.19.1 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find Mcp.web --lang es --module mcp
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines mcp/docs/es/transports-and-configuration.md --lines 23:36
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. Keep the starter tests independent of the sample server. For MCP changes, exercise discovery and the affected operations on both transports. See `test/docs/en/mcp-testing.md` for in-process checks. Report any gaps.
