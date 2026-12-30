<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis Full Application</strong><br />
  Build a web application with Jinja views, user accounts, an HTTP API and WebSocket routes.
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#browser-accounts"><strong>Accounts</strong></a> &nbsp;&nbsp;
  <a href="#running-the-tests"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/authentication/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/authentication/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/master"><img src="https://img.shields.io/badge/Template-Full-007b91?style=flat-square&amp;labelColor=152746" alt="Full template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/master/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="getting-started"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/install/). This template requires Orionis `>=1.24.0,<2.0`.

To start a new project, clone the [`master`](https://github.com/orionis-framework/skeleton/tree/master) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch master --single-branch https://github.com/orionis-framework/skeleton.git my-app
cd my-app
```

Install the dependencies and list the commands available in your application.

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

| Explore this template | Guides |
| :--- | :--- |
| **[Browser routes](routes/web.py)** · Connect a URL to a controller and apply middleware. | [English](https://docs.orionis-framework.com/en/http/routing/) · [Español](https://docs.orionis-framework.com/es/http/routing/) |
| **[Welcome page](resources/views/welcome.html)** · Change the first page visitors see. | [English](https://docs.orionis-framework.com/en/views/rendering-templates/) · [Español](https://docs.orionis-framework.com/es/views/rendering-templates/) |
| **[Accounts](app/services/account_origin.py)** · Check the trusted origin used for email verification and password recovery. | [English](https://docs.orionis-framework.com/en/authentication/account-recovery/) · [Español](https://docs.orionis-framework.com/es/authentication/account-recovery/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/master/LICENCE">MIT license</a>.
</p>
