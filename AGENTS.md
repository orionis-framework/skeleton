# Orionis Realtime

Follow `bootstrap/app.py` to `routes/websocket.py`. The hub at `/realtime/echo` uses `app/realtime/hubs/echo_hub.py`. The raw socket at `/ws/echo` uses `app/realtime/sockets/echo_socket.py`. Keep their protocols separate.

Check `config/http.py` for WebSocket origins, connection limits and message sizes. Hub invocation limits live in `config/realtime.py`. Read application settings from the injected `IApplication` outside configuration files.

With Orionis 1.19.3 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find Route.hub --lang es --module realtime
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines realtime/docs/es/hubs-and-methods.md --lines 12:25
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. The example tests are independent of the handlers. For endpoint changes, check the hub with an Orionis Realtime client and the text endpoint with a native WebSocket. Exercise both ASGI and RSGI when changing close behavior. Report any gaps.
