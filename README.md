<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis Server-Rendered Application</strong><br />
  Render Jinja pages on the server and protect browser routes with session authentication.
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#browser-accounts"><strong>Accounts</strong></a> &nbsp;&nbsp;
  <a href="#running-the-tests"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/views/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/views/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/ssr_1.x"><img src="https://img.shields.io/badge/Template-SSR-007b91?style=flat-square&amp;labelColor=152746" alt="SSR template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/ssr_1.x/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="getting-started"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/install/). This template requires Orionis `>=1.24.0,<2.0`.

To start a new project, clone the [`ssr_1.x`](https://github.com/orionis-framework/skeleton/tree/ssr_1.x) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch ssr_1.x --single-branch https://github.com/orionis-framework/skeleton.git my-web-app
cd my-web-app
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

Open [the welcome page](http://127.0.0.1:8000/) and check that the [health endpoint](http://127.0.0.1:8000/up) returns HTTP 200.

Browser routes use sessions and the default API guard uses personal access tokens. To enable JWT, run `uv add "orionis[jwt]>=1.24.0,<2.0"` and follow the installed guide with `uv run python -I -B -m orionis.guidelines auth/docs/en/jwt.md`.

After the migrations, `uv run orionis seed` creates the admin role and its permissions. To also create the `admin@example.com` account, set `SEED_ADMIN_PASSWORD` in the process environment before the first seed run. Use a unique password of 8 to 1024 characters with at least one uppercase letter, one lowercase letter and one digit. Remove it from the environment after seeding. Orionis validates the password before writing the role and skips completed seeders on subsequent runs.

## Browser accounts

1. Open `/sign-up` and create an account. In development, the default file mailer writes a private message to `storage/mail/`. Open the latest `.eml` file in a mail reader and follow the verification link. New accounts remain inactive until verification.
2. Sign in at `/login` and open `/profile` to change the password. Persistent login requires HTTPS by default. Over plain HTTP the form omits that option. Changing the password renews the session and revokes persistent login.
3. Sign out and use `/forgot-password` to request a single-use recovery link. The form returns the same notice for registered and unknown addresses.
4. Verify that regular accounts cannot access `/admin/roles` or `/admin/users`. Both pages require the `full_access` permission.

## Configuration

SQLite is the default database. If you switch to SQL Server, use a certificate
trusted by the client. [Database configuration](config/database.py) enables
encryption and certificate verification by default.

Set `APP_URL` to the public HTTPS origin used for account verification and password recovery, for example `https://app.example.com`. At startup, [config/app.py](config/app.py) loads `app.url`, `app.env`, `app.host` and `app.port`. The `AccountOrigin` service reads these settings from the injected application. Account mail never uses the request's Host header.

In development, an empty `APP_URL` uses the loopback listener configured by `APP_HOST` and `APP_PORT` (by default `http://127.0.0.1:8000`). When overriding the listener on the command line, also set `APP_URL` to the address used in your browser.

Orionis adds the non-local hostname from `APP_URL` to the host allowlist. With this setting, a request to another host, including a health check on `127.0.0.1`, can return HTTP 400. Send the configured host name or explicitly list any additional trusted hosts in `ALLOWED_HOSTS`. Use an origin without a path, query string or fragment for account links.

An explicit `MAIL_MAILER` setting takes precedence. Existing development installations can select `MAIL_MAILER=file` for local delivery. Outside development the default is SMTP. Configure the transport, sender and credentials before accepting registrations. Keep mail files outside the public disk. In production use HTTPS, set `APP_DEBUG=False`, `SESSION_SECURE=True` and `AUTH_REMEMBER_SECURE=True`, and configure a shared session store for multiple workers.

Set `APP_VERSION` in `.env` to identify your application release. It defaults to `1.0.0`. Set `APP_HOST` and `APP_PORT` to change the development listener. Explicit `--host` and `--port` options take precedence.

To enable Swagger UI, uncomment `docs="/docs"` in [bootstrap/app.py](bootstrap/app.py) and restart the server. The UI at `/docs` reads `/openapi.json`. The contract uses `APP_NAME` and `APP_VERSION`. Set optional metadata in [config/openapi.py](config/openapi.py). Protect both endpoints before exposing them outside development.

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

The suite checks the application root and account link origins, including the development listener and production HTTPS requirements. These tests do not write to the application database.

`UserFactory().create()` generates a random password hash for each batch unless you provide an existing hash for a login test.

## Documentation

| Explore this template | Guides |
| :--- | :--- |
| **[Welcome page](resources/views/welcome.html)** · Edit the HTML served at the root URL. | [English](https://docs.orionis-framework.com/en/views/template-language/) · [Español](https://docs.orionis-framework.com/es/views/template-language/) |
| **[Page actions](app/http/controllers/home_controller.py)** · Pass data from a controller to a Jinja template. | [English](https://docs.orionis-framework.com/en/views/rendering-templates/) · [Español](https://docs.orionis-framework.com/es/views/rendering-templates/) |
| **[Sessions](routes/web.py)** · Require a signed-in user for private pages. | [English](https://docs.orionis-framework.com/en/authentication/session-authentication/) · [Español](https://docs.orionis-framework.com/es/authentication/session-authentication/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/ssr_1.x/LICENCE">MIT license</a>.
</p>
