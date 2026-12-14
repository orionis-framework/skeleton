# Orionis Realtime Skeleton

Serve a realtime hub and a raw WebSocket endpoint from a Python application. This skeleton requires Python 3.14 or later and Orionis Framework `>=1.16.0,<2.0`.

## Run the server

From the project root, install the dependencies and start the development server.

```shell
uv sync
uv run orionis serve
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

The endpoints are registered in [routes/websocket.py](routes/websocket.py). Check the running server at `http://127.0.0.1:8000/up`.

| WebSocket endpoint | Exchange |
| --- | --- |
| `ws://127.0.0.1:8000/realtime/echo` | Wait for the server's `ready` message, then invoke the hub's `echo` method using JSON text frames. |
| `ws://127.0.0.1:8000/ws/echo` | Send a text frame and receive the same text. |

Once the hub sends `ready`, send this message.

```json
{"type":"invoke","id":"call-1","target":"echo","args":["hello"]}
```

The hub returns a completion with the same ID.

```json
{"type":"completion","id":"call-1","result":"hello"}
```

## Configuration and tests

On first startup, Orionis creates a local `.env` and generates an `APP_KEY` if one is missing. Keep the key across restarts. Consult [.env.reference](.env.reference) for available settings and [config/realtime.py](config/realtime.py) for connection and invocation limits.

```shell
uv run orionis tests
```

The suite checks the application root and exercises the example echo handlers.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
