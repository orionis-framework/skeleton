# Orionis Blank Skeleton

Start an Orionis application with empty route files for web, API, console, WebSocket and MCP handlers. Use Python 3.14 or later and Orionis `>=1.24.0,<2.0`.

## Getting started

From the project root, install the dependencies with uv and list the commands available in your application.

```shell
uv sync
uv run orionis list
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

On first startup, Orionis creates a local `.env` file and generates an `APP_KEY` if one is missing. Keep this key across restarts. Consult `.env.reference` for the available settings and add the overrides your application needs to `.env`.

Start the development server from the project root.

```shell
uv run orionis serve
```

Open [the health check](http://127.0.0.1:8000/up) to verify the default listener. The application responds with HTTP 200. The root URL `/` returns HTTP 404 until you define a browser route in [routes/web.py](routes/web.py).

Register scheduled commands in [Scheduler.tasks](app/console/scheduler.py) and inspect them with `uv run orionis schedule:list`. The initial schedule is empty.

## Configuration

Set `APP_VERSION` in `.env` to identify your application release. It defaults to `1.0.0`. Set `APP_HOST` and `APP_PORT` to change the listener. Explicit `--host` and `--port` options take precedence for that server process.

[config/app.py](config/app.py) loads the public origin and listener settings at startup. Inject `IApplication` into a controller or service and read `app.config("app.url")`, `app.config("app.host")` or `app.config("app.port")`. An unset host preserves the framework's environment-specific bind address.

Setting `APP_URL` to a public origin adds its hostname to the HTTP host allowlist. If a local health check returns HTTP 400, send the configured host name or list the additional trusted host in `ALLOWED_HOSTS`.

The default SQLite configuration needs no external database. For SQL Server, the starter enables encryption and certificate verification by default. Configure a certificate trusted by the client.

## Browser origins

`CORS_ALLOW_ORIGINS` is shared by HTTP, WebSocket and MCP. The default empty list has different effects for each transport.

| Transport | Default behavior |
| --- | --- |
| HTTP | Allow all origins for CORS with credentials disabled. |
| WebSocket | Accept the same browser origin only. |
| MCP | Reject requests with an `Origin` header. |

To allow a browser client, supply explicit trusted origins such as `CORS_ALLOW_ORIGINS="list:['https://client.example']"`. Review access for all three transports before changing this setting.

## Optional API documentation and assets

To enable Swagger UI, uncomment `docs="/docs"` in [bootstrap/app.py](bootstrap/app.py) and restart the server. The UI at `/docs` reads `/openapi.json`. The contract uses `APP_NAME` and `APP_VERSION`. Set optional metadata in [config/openapi.py](config/openapi.py). Protect both endpoints before exposing them outside development.

With the default development settings, the schema includes internal API routes. With debugging disabled or outside development, only operations marked with `visibility="public"` in `.document()` appear. Public documentation requires a concrete response schema and an unambiguous security policy. For an anonymous endpoint that returns an Orionis `Schema`, use `.document(visibility="public", security=())`. For protected endpoints, describe the actual authentication requirements. Documentation metadata does not grant access.

Read the installed guide for response models, security schemes and contract validation.

```shell
uv run --no-sync python -I -B -m orionis.guidelines http/docs/en/openapi.md
```

### Optional Vite assets for Jinja

This starter runs without Node.js. To build assets with Vite, use Node.js 24 and run `npm init -y` in the application root if you need a `package.json`. Install the build tools from npm.

```shell
npm install --save-dev --save-exact vite@8.4.1 @orionis-framework/vite-plugin@1.0.0
```

Follow the [Jinja and Vite guide](https://docs.orionis-framework.com/en/views/vite/#install-from-npm) to configure the scripts, JavaScript or TypeScript entries and template tags. Keep `package.json` and `package-lock.json` together in version control. Run `uv run orionis serve --hot` during development and `npm run build` for production. See [config/vite.py](config/vite.py) for the manifest and development server settings.

## Running the tests

```shell
uv run orionis tests
```

The tests check scheduler registration, route files, the health endpoint setting, application configuration and project root resolution. Add your application's tests in `tests/`.

## Optional JWT authentication

The blank starter leaves identity models, authentication routes and migrations to the application. Before enabling authentication, configure `AUTH_MODEL` and the appropriate redirect destinations. JWT is disabled by default. To use it, install the extra with `uv add "orionis[jwt]>=1.24.0,<2.0"`. Read the installed guide for key configuration, refresh migrations and route protection.

```shell
uv run --no-sync python -I -B -m orionis.guidelines auth/docs/en/jwt.md
```

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
