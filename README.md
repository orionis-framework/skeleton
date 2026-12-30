# Orionis Full Application Skeleton

This starter provides a server-rendered application with account registration, email verification, session authentication, password recovery and permission checks. It also registers the API, console, WebSocket and MCP route files for your application. It requires Python 3.14 or later and Orionis Framework `>=1.24.0,<2.0`.

## Getting started

From the project root, install the dependencies with uv and list the commands available in your application.

```shell
uv sync
uv run orionis list
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

On first startup, Orionis creates a local `.env` file and generates an `APP_KEY` if one is missing. Keep this key across restarts. Consult `.env.reference` for the available settings and add the overrides your application needs to `.env`.

Create the SQLite tables and start the development server.

```shell
uv run orionis migrate
uv run orionis auth:migrate
uv run orionis serve
```

Open [the welcome page](http://127.0.0.1:8000/) or [the health check](http://127.0.0.1:8000/up). The welcome page displays runtime versions only in development with debugging enabled.

## Browser accounts

1. Create an account at `/sign-up`. In development, the default file mailer writes messages to `storage/mail/`. Open the latest `.eml` file in a mail reader and follow the activation link. The account stays inactive until verification.
2. Sign in at `/login` and open `/home`. Persistent login requires HTTPS by default. The form hides the option on plain HTTP.
3. Change the password at `/profile`. A successful change renews the session and clears the persistent login cookie.
4. Sign out and request a single-use reset link at `/forgot-password`. The form returns a generic notice for both known and unknown email addresses.

The pages at `/admin/roles` and `/admin/users` demonstrate the `full_access` permission check. They are placeholders for your own administration screens. Ordinary authenticated accounts receive HTTP 403.

After both migrations, `uv run orionis seed` creates the admin role and its permissions. To create the `admin@example.com` account as well, set `SEED_ADMIN_PASSWORD` in the process environment **before the first seed run**. Use a unique password of 8 to 1024 characters with at least one uppercase letter, one lowercase letter and one digit. Remove the variable afterwards. The seeder validates the password before writing roles. Orionis skips completed seeders on subsequent runs.

Browser routes use sessions and the default API guard uses personal access tokens. To enable JWT, run `uv add "orionis[jwt]>=1.24.0,<2.0"` and follow the installed guide with `uv run python -I -B -m orionis.guidelines auth/docs/en/jwt.md`.

## Configuration

Set `APP_URL` to the public HTTPS origin used for account verification and password recovery, for example `https://app.example.com`. Omit paths, credentials, queries and fragments. [AccountOrigin](app/services/account_origin.py) receives `IApplication` and reads the settings loaded by [config/app.py](config/app.py). Account mail never uses the incoming Host header.

In development, an empty `APP_URL` uses the loopback listener configured by `APP_HOST` and `APP_PORT` (by default `http://127.0.0.1:8000`). When overriding the listener on the command line, also set `APP_URL` to the address used in the browser. Orionis adds a non-local hostname from `APP_URL` to the HTTP host allowlist. If a health check returns HTTP 400, send the expected host or include the additional trusted hostname in `ALLOWED_HOSTS`.

Explicit `MAIL_MAILER` settings take precedence. Existing development installations can select `MAIL_MAILER=file`. Keep stored messages outside the public disk. Other environments default to SMTP. Configure the sender and transport before accepting registrations.

In production, use HTTPS, set `APP_DEBUG=False`, `SESSION_SECURE=True` and `AUTH_REMEMBER_SECURE=True`, and configure a shared session store for multiple workers. If using SQL Server, install a trusted server certificate. Encryption and certificate verification are enabled by default.

Set `APP_VERSION` in `.env` to identify your application release. It defaults to `1.0.0`. Set `APP_HOST` and `APP_PORT` to change the development listener. Explicit `--host` and `--port` options take precedence.

## Optional integrations

The starter leaves [API routes](routes/api.py), [WebSockets](routes/websocket.py), [MCP servers](routes/ai.py), [console routes](routes/console.py) and [scheduled tasks](app/console/scheduler.py) empty. Inspect the current registrations with `uv run orionis route:list`, `uv run orionis mcp:list` and `uv run orionis schedule:list`.

The shared `CORS_ALLOW_ORIGINS` setting affects three transports. With the default empty list, HTTP allows all origins for CORS with credentials disabled, WebSockets accept same-origin browser requests, and MCP rejects requests carrying an Origin header. Review all three policies before adding explicit trusted origins.

To enable Swagger UI, uncomment `docs="/docs"` in [bootstrap/app.py](bootstrap/app.py) and restart the server. The UI at `/docs` reads `/openapi.json`. The contract uses `APP_NAME` and `APP_VERSION`. Set optional metadata in [config/openapi.py](config/openapi.py). Protect both endpoints before exposing them outside development.

Outside development or with debugging disabled, only explicitly public operations appear. Use `visibility="public"` in `.document()` with a concrete response schema and a security policy matching the operation. This controls documentation visibility independently of route permissions. Read `uv run --no-sync python -I -B -m orionis.guidelines http/docs/en/openapi.md` for details.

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

The suite checks startup configuration, routing, scheduler registration, MCP origins, account validation, route permissions, mail settings, administrator seeding and user factory behavior without writing to the application database. `UserFactory().create()` generates a random password hash for each batch unless you provide an existing hash for a login test.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
