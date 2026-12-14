# Orionis MCP Skeleton

Serve an MCP tool, resource and prompt from a Python application. This skeleton requires Python 3.14 or later and Orionis Framework `>=1.16.0,<2.0`.

## Run the server

From the project root, install the dependencies and start the development server.

```shell
uv sync
uv run orionis serve
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

Open the [Orionis MCP Inspector](https://inspector.orionis-framework.com/) and connect to `http://127.0.0.1:8000/mcp` over HTTP. The server exposes the `echo` tool, the `docs://example/guide` resource and the `greeting` prompt. The health endpoint is `GET /up`.

## Connect over standard input and output

To enable a local client, uncomment `Mcp.local("example", ExampleServer)` in [routes/ai.py](routes/ai.py). Configure your client to launch the following command from the project root.

```shell
uv run orionis mcp:start example
```

Use `uv run orionis mcp:list` to check the registered servers. Send application diagnostics to stderr so stdout stays available for JSON-RPC messages.

## Configuration and tests

On first startup, Orionis creates a local `.env` and generates an `APP_KEY` if one is missing. Keep the key across restarts. Consult [.env.reference](.env.reference) for available settings. The HTTP and MCP configurations allow the Inspector origin by default.

```shell
uv run orionis tests
```

The suite exercises application bootstrapping and the example MCP tool.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
