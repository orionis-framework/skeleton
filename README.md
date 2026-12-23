# Orionis Slim Realtime

Serve an Orionis Realtime hub and a plain WebSocket endpoint from one Python application. The starter requires Python 3.14 or later and Orionis `>=1.19.1,<2.0`.

## Run the server

From the project root, install dependencies, inspect the routes and start the server.

```shell
uv sync
uv run orionis route:list
uv run orionis serve
```

On first startup Orionis creates a local `.env` and generates an `APP_KEY` if one is missing. Keep the key private and stable. An IDE can run the CLI from another directory using the project interpreter and the full path to [reactor](reactor).

Open [the health check](http://127.0.0.1:8000/up) in a browser. [The WebSocket routes](routes/websocket.py) accept connections on the same host and port.

| Endpoint | Client | Exchange |
| --- | --- | --- |
| `ws://127.0.0.1:8000/realtime/echo` | Orionis Realtime v1 | Invoke the typed `echo` method and await its result. |
| `ws://127.0.0.1:8000/ws/echo` | Native WebSocket | Send text and receive it unchanged. |

## Try the text socket

Run this snippet in the browser console on the health check page. It uses the page origin and closes after one reply.

```js
const url = new URL("/ws/echo", location.href);
url.protocol = location.protocol === "https:" ? "wss:" : "ws:";
const socket = new WebSocket(url);
socket.onopen = () => socket.send("Hello from the browser");
socket.onmessage = ({ data }) => {
  console.log(data);
  socket.close();
};
```

[EchoSocket](app/realtime/sockets/echo_socket.py) preserves whitespace, empty strings and Unicode. Binary messages close the connection. ASGI sends status 1003 when the transport supports close details. Granian RSGI uses the transport's default closure.

## Call the hub

The [EchoHub](app/realtime/hubs/echo_hub.py) class exposes `echo` through `@remote`. In a separate JavaScript project using Node.js 22 or later, install the official client.

```shell
npm install @orionis-framework/realtime-client@1.0.2
```

Save the following code as `echo.mjs` and run `node echo.mjs` while the Python server is running.

```js
import { RealtimeClient } from "@orionis-framework/realtime-client";

const client = new RealtimeClient("ws://127.0.0.1:8000/realtime/echo");
try {
  await client.connect();
  console.log(await client.invoke("echo", ["Hello from Orionis"]));
} finally {
  await client.dispose();
}
```

For manual testing with a WebSocket client, wait for the server's `ready` message before sending this JSON text frame.

```json
{"type":"invoke","id":"call-1","target":"echo","args":["hello"]}
```

Match the completion to the invocation by its ID.

```json
{"type":"completion","id":"call-1","result":"hello"}
```

## Configure access and limits

See [.env.reference](.env.reference) for environment settings. Restart the server after changing them.

- [Application](config/app.py) reads `APP_VERSION`, `APP_HOST` and `APP_PORT`. Explicit `--host` and `--port` options take precedence. A non-local `APP_URL` adds its hostname to the HTTP allowlist.
- [HTTP and WebSocket](config/http.py) configure trusted proxies, allowed hosts, handshake rate limits and the WebSocket budget. The defaults are 128 connections per kernel and 1 MiB per inbound message.
- [Realtime](config/realtime.py) limits hub messages, concurrent invocations, pending client results, group memberships and broadcasts. Both message size limits apply to hub input. The default 30-second invocation timeout applies to ordinary calls and leaves the connection open.

Browser connections from the same origin are allowed by default. To allow a frontend on a different development port, set its exact HTTP origin in `.env`.

```dotenv
CORS_ALLOW_ORIGINS="list:['http://localhost:5173']"
```

The list also configures HTTP CORS. Avoid wildcard origins. Clients that omit `Origin` can still connect. Both examples are anonymous. For private operations, restrict `ALLOWED_HOSTS`, authenticate connections before acceptance and authorize each sensitive hub method.

## Run the tests

```shell
uv run orionis tests
```

[The example tests](tests/test_example.py) demonstrate dependency injection and asynchronous service resolution. You can replace the hub and socket without changing those tests. To exercise the network endpoints under each interface, run the following commands one at a time and repeat the examples above.

```shell
uv run orionis serve --interface asgi --no-reload
uv run orionis serve --interface rsgi --no-reload
```

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
