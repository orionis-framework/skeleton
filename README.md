<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis Slim MCP</strong><br />
  Serve tools, resources and prompts over HTTP or standard input and output (stdio).
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#connect-over-http"><strong>HTTP</strong></a> &nbsp;&nbsp;
  <a href="#run-the-tests"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/mcp/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/mcp/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/slim_mcp_1.x"><img src="https://img.shields.io/badge/Template-Slim%20MCP-007b91?style=flat-square&amp;labelColor=152746" alt="Slim MCP template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/slim_mcp_1.x/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="install-the-project"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/install/). This template requires Orionis `>=1.24.0,<2.0`.

To start a new project, clone the [`slim_mcp_1.x`](https://github.com/orionis-framework/skeleton/tree/slim_mcp_1.x) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch slim_mcp_1.x --single-branch https://github.com/orionis-framework/skeleton.git my-mcp-server
cd my-mcp-server
```

Install the dependencies and list the registered MCP transports. Orionis 1.24.0 implements MCP revision `2026-07-28` with stateless discovery via `server/discover`.

```shell
uv sync
uv run orionis mcp:list
```

On first startup Orionis creates a local `.env` and generates an `APP_KEY` if one is missing. Keep that key private and stable across restarts. An IDE can run the installed CLI from another working directory by launching the project interpreter with the full path to [reactor](reactor) and the command arguments.

[Both registrations](routes/ai.py) point to [ExampleServer](app/mcp/servers/example.py). The sample operations require no database or credentials.

| Capability | Identifier | What to try |
| --- | --- | --- |
| [Tool](app/mcp/tools/echo.py) | `echo` | Send `{"message":"  Hello  "}`. The result preserves whitespace. |
| [Resource](app/mcp/resources/guide.py) | `docs://example/guide` | Read the plain text guide. |
| [Prompt](app/mcp/prompts/greeting.py) | `greeting` | Send `{"name":"Ada"}` for a friendly greeting request or add `"style":"formal"`. |

## Connect over HTTP

Start the development server.

```shell
uv run orionis serve
```

Check [the health endpoint](http://127.0.0.1:8000/up) in a browser. Connect an MCP client to `http://127.0.0.1:8000/mcp`. The endpoint expects MCP messages over POST. Opening it in a browser tab sends GET and returns HTTP 405.

### Use the Orionis MCP Inspector

A standalone checkout trusts the [Orionis MCP Inspector](https://inspector.orionis-framework.com/) when `CORS_ALLOW_ORIGINS` is unset. Projects created by the Orionis installer start with an explicit empty list. To authorize the Inspector in that case, update the existing setting in `.env` and restart the server.

```dotenv
CORS_ALLOW_ORIGINS="list:['https://inspector.orionis-framework.com']"
```

Choose HTTP in the Inspector, enter the MCP endpoint, connect and call `echo`. To trust another browser client, add its exact origin with the scheme, hostname and optional port. Omit paths and trailing slashes.

[HTTP CORS](config/http.py) and [MCP](config/mcp.py) share the origin list. MCP rejects wildcard origins. An empty list blocks MCP requests that carry an `Origin` header. Clients without that header can still connect. The example is anonymous. Before exposing private operations, restrict `ALLOWED_HOSTS`, apply authentication to the HTTP route and enforce permissions in the handlers.

## Connect over stdio

Configure the local MCP client to launch the following command from the project root. The client starts its own process and keeps stdin open until it receives the replies. The HTTP server can remain stopped.

```shell
uv run orionis mcp:start example
```

Each line carries a UTF-8 JSON-RPC message. Reserve stdout for protocol messages and send diagnostics to stderr.

## Customize the server

Register tools, resources and prompts on the server class. Update the instructions and version there when the MCP interface changes. `APP_VERSION` identifies the application release separately. To rename a transport or remove one, edit [routes/ai.py](routes/ai.py).

Use [config/app.py](config/app.py) for application settings. `APP_HOST` and `APP_PORT` set the listener defaults. Explicit `--host` and `--port` options take precedence. A non-local `APP_URL` adds its hostname to the HTTP allowlist. Include any additional trusted health check hosts in `ALLOWED_HOSTS`.

See [.env.reference](.env.reference) for the inherited MCP request, pagination, concurrency, subscription and response limits. HTTP also enforces its own request limits. [Database configuration](config/database.py) is available for tools that need persistence. SQL Server certificate verification is enabled by default.

## Run the tests

```shell
uv run orionis tests
```

[The example tests](tests/test_example.py) cover dependency injection and asynchronous service resolution. They remain usable when you replace the example server. For application-specific checks, see the installed in-process MCP testing guide.

```shell
uv run --no-sync python -I -B -m orionis.guidelines test/docs/en/mcp-testing.md
```

## Documentation

| Explore this template | Guides |
| :--- | :--- |
| **[Server](app/mcp/servers/example.py)** · Choose the capabilities your server exposes. | [English](https://docs.orionis-framework.com/en/mcp/servers-and-routes/) · [Español](https://docs.orionis-framework.com/es/mcp/servers-and-routes/) |
| **[Echo tool](app/mcp/tools/echo.py)** · Define tool arguments and return a result. | [English](https://docs.orionis-framework.com/en/mcp/tools/) · [Español](https://docs.orionis-framework.com/es/mcp/tools/) |
| **[Transports](routes/ai.py)** · Connect a client over HTTP or stdio. | [English](https://docs.orionis-framework.com/en/mcp/stdio-and-configuration/) · [Español](https://docs.orionis-framework.com/es/mcp/stdio-and-configuration/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/slim_mcp_1.x/LICENCE">MIT license</a>.
</p>
