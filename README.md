<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis with Inertia and Svelte</strong><br />
  Build Svelte pages with TypeScript, Python controllers and session authentication.
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#change-the-frontend"><strong>Frontend</strong></a> &nbsp;&nbsp;
  <a href="#verification"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/inertia/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/inertia/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/inertia_svelte_1.x"><img src="https://img.shields.io/badge/Template-Inertia%20Svelte-007b91?style=flat-square&amp;labelColor=152746" alt="Inertia Svelte template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/inertia_svelte_1.x/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="start-the-application"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/), [Git](https://git-scm.com/install/) and [Node.js](https://nodejs.org/en/download) with npm. Node.js 24 is recommended and 22.12 is the minimum.

To start a new project, clone the [`inertia_svelte_1.x`](https://github.com/orionis-framework/skeleton/tree/inertia_svelte_1.x) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch inertia_svelte_1.x --single-branch https://github.com/orionis-framework/skeleton.git my-svelte-app
cd my-svelte-app
```

The Python dependency is `orionis>=1.24.0,<2.0` from PyPI. The client uses Svelte 5.62.0,
`@inertiajs/svelte` 3.12.0 and Vite 8.4.1.

Install Python dependencies first so Vite can query Orionis for the public disk. `npm ci` installs
[`@orionis-framework/vite-plugin@1.0.0`](https://docs.orionis-framework.com/en/inertia/rendering/)
from npm with the versions and integrity hashes in `package-lock.json`.
The plugin includes TypeScript declarations for the Vite configuration
and translation helpers.

```sh
uv sync
npm ci --include=dev
npm ls @orionis-framework/vite-plugin
```

On a fresh checkout, copy `.env.reference` to `.env` before running an Orionis
command. Preserve any existing `.env` and `APP_KEY`. Orionis generates a missing
key on first startup. Keep it private and stable across workers and restarts.

The reference settings use SQLite at `database/database.sqlite`. Make sure
the database directory is writable. Create the users table and the framework
authentication tables, then start the HTTP and Vite servers together.

```sh
uv run orionis migrate
uv run orionis auth:migrate
uv run orionis serve --hot
```

Open [the application](http://127.0.0.2:8002/) or
[the health check](http://127.0.0.2:8002/up). Follow the HTTP server's address
if you changed the ports. Press Ctrl+C to stop both servers.

## Accounts

- Register at `/sign-up`. New accounts stay inactive until the recipient
  opens the verification link. The default file mailer stores private
  `.eml` files in `storage/mail/`. Open the latest message in a mail reader
  and follow the link in the same browser. Keep these files out of Git.
- Sign in at `/login` with an activated account. You can remember the device.
  Both `/home` and `/profile` require a session. Changing the password from
  the profile requires the current password and a matching new password
  confirmation. It rotates the session and revokes persistent login.
  Sign out with the POST action on `/logout`.
- Request a reset at `/forgot-password`. The response is identical for known
  and unknown addresses. The link opens `/reset-password`. Orionis exchanges
  the email token for a session-bound challenge before showing the form.
  Finish in the same browser. A later link in that session supersedes the
  previous one. Orionis checks expiry and consumes the token once.

`APP_URL` is the trusted public origin used for verification and recovery
emails. Match it to the address you open, including a custom port. Use an
origin without credentials, a path, a query or a fragment. HTTP is allowed
only on loopback in development. If `APP_URL` is empty in development,
`app/services/account_origin.py` uses the configured host and port. In
production supply an explicit HTTPS origin. Mail defaults to local files in
every environment. Set `MAIL_MAILER=smtp` and configure the server, sender
and credentials before accepting registrations. Keep email tokens, cookies
and passwords out of logs and page props.

### Seed permissions and an optional administrator

The pages at `/admin/roles` and `/admin/users` require `full_access`. After
both migrations, run the seeder to create the `admin` role, create the
permission and grant it to that role. These pages provide protected entry
points for your own role and user management tools.

```sh
uv run orionis seed
```

To create an active `admin@example.com` account with that role, supply
`SEED_ADMIN_PASSWORD` in the process environment **before the first seed**.
Use a unique secret of 8 to 1024 characters containing an uppercase letter,
a lowercase letter and a digit. Remove it from the environment immediately
after seeding. An invalid password stops the seeder before it writes data.
If the password is absent or empty, it creates only the role and permission.
Completed seeders are skipped on subsequent runs.

## Translate the interface

Use `APP_LOCALE=es` for Spanish or `APP_LOCALE=en` for English. Set
`APP_FALLBACK_LOCALE` to choose the fallback language. Restart the application
after changing these settings.
Read the current catalog in a Svelte component.

```svelte
<script lang="ts">
  import { useTranslations } from '@orionis-framework/vite-plugin/i18n/svelte'

  const { __ } = useTranslations()
</script>

<h1>{__('ui.login.title')}</h1>
```

For interpolation, call `__('ui.greeting', { name: user.name })`.
`trans` is an alias of `__`. The same helper exposes `choice`, `locale`
and `locales`.
Translate in the markup or a `$derived` expression to follow locale changes.

Edit `resources/lang/en/ui.json` and `resources/lang/es/ui.json` together.
The filename supplies the `ui.` prefix. In `config/inertia.py`, `translations`
is enabled and `translation_groups` contains only `ui`. Everything in a
selected group is public. Keep mail and server messages in the root locale
files `resources/lang/en.json` and `resources/lang/es.json`. Account fields
translate known schema messages under `ui.validation` and display other server
messages as received. With `serve --hot`, saving a grouped JSON file reloads
the page with fresh messages from Orionis.

## Change the frontend

To upgrade an existing starter to the same plugin version, run the following
command and commit both `package.json` and `package-lock.json`.

```sh
npm install --save-dev --save-exact @orionis-framework/vite-plugin@1.0.0
```

### Use hot module replacement in one terminal

Run `uv run orionis serve --hot` and edit a component in `resources/js/Pages/`.
Set `APP_ENV=development` and `APP_DEBUG=True`. Leave `INERTIA_DEV_ORIGIN` unset.
Use these local settings from `.env.reference` to match the development URLs.

```dotenv
APP_HOST="127.0.0.2"
APP_PORT=8002
VITE_PORT=5175
APP_URL="http://${APP_HOST}:${APP_PORT}"
```

Restart the command after changing the ports. To override them for a single
session, use `uv run orionis serve --hot --port=8012 --vite-port=5185`.
Update `APP_URL` to `http://127.0.0.2:8012` for that session if testing
email links. An explicit Vite port must be available, between 1 and 65535 and
different from the HTTP port. Leave `VITE_PORT` empty and omit `--vite-port`
to find a free port starting at 5173. The `--vite-port` option requires `--hot`.

The **Orionis HTTP Server** panel shows both the application URL and the
**Vite HMR** URL. Open the application URL. Editing a component or a template
in `view.paths` keeps the HTTP worker running. With `view.auto_reload`
enabled, refresh the full page to see changes to `resources/views/app.html`.

Saving `routes/pages.py` or a watched controller restarts the HTTP worker
and keeps Vite running. Customize the watched paths through
`app.compile(invalidation_paths=...)` in `bootstrap/app.py`. Run
`uv run orionis serve --hot --no-reload` to disable HTTP worker restarts
while keeping HMR active.

Separate loopback addresses isolate cookies when several starters run
together. Use the exact address `127.0.0.2` in the browser and in `APP_URL`.

### Use compiled assets

Run `uv run orionis serve`. In trusted development projects Orionis can
prepare the locked client and build browser assets. With automatic reload
enabled, it watches the client sources and rebuilds them on save. Refresh the
browser to see updates. With `--no-reload`, restart the server after edits.
Orionis ignores `VITE_PORT` during compiled starts.

To manage builds yourself, set `INERTIA_AUTO_BUILD=False` and run `npm ci`
and `npm run build` before starting Orionis. The Orionis plugin runs
`reactor vite:paths --json` to resolve the public disk and
`vite.build_directory`. The browser output defaults to
`storage/app/public/build/`. Keep the private manifest at
`storage/inertia/client/manifest.json` and remove obsolete `INERTIA_MANIFEST`
overrides when migrating. In development, Orionis serves assets listed in the
manifest under `/build/assets/`. The public disk is also available under `/static/`.

### Run Vite independently

Start `uv run orionis serve` without `--hot` in one terminal. In a second
PowerShell terminal at the project root, start Vite with the same ports.

```powershell
$env:BACKEND_ORIGIN = "http://127.0.0.2:8002"
$env:VITE_PORT = "5175"
npm run dev
```

The plugin writes a private marker in `storage/framework/vite.hot`. Orionis
detects Vite when it starts and returns to compiled assets when it stops.
Refresh the browser after each switch. With `--no-reload`, restart Orionis
after switching.

## Extend the application

### Routes and page actions

`bootstrap/app.py` registers `routes/pages.py` separately from conventional
HTTP routes in `routes/web.py` and API operations in `routes/api.py`. It also
registers the health check at `/up`. The server selects HTML or Inertia JSON
after routing. To enable OpenAPI, uncomment `docs="/docs"` in `bootstrap/app.py`,
register API operations in `routes/api.py` and review `config/openapi.py`.

Register a page with its controller class and method. This route belongs to
the authenticated group in `routes/pages.py`.

```python
Route.get("/home", [HomeController, "home"]).name("home")
```

Follow the same pattern when adding pages. Choose the appropriate guest,
session or permission middleware. Use `.pageForm(back="/profile")` on a form
POST that should return to the profile after validation fails. Keep nested
administrative routes under `RequireAdminPermission`. Check the routes you
depend on in `tests/test_page_routes.py`.

Import `Inertia` from `orionis.support.facades` in a `BaseController` action
under `app/http/controllers/`. The facade resolves the renderer bound to the
current page request. Use `return await Inertia.render("Home")` for a page or
`return Inertia.flash("notice", "Saved").redirect("/home")` for a redirect.
Keep authentication and account services injected.

`app/services/account_service.py` handles account persistence. The container
injects the mail service and trusted account origin for email delivery.
`app/http/shared.py` projects the user's public fields and permission decision.
Enforce access on the server even when the client hides links.

### Pages and assets

- `config/app.py` reads `APP_NAME` and `APP_VERSION` for application metadata.
  The welcome page shows the installed framework version.
- `resources/views/app.html` is the Jinja document for full page loads,
  including SSR. Keep `{{ inertia_head }}` in the head and `{{ inertia_app }}`
  in the body exactly once. Orionis supplies scripts and the mount. To use
  another view, set `INERTIA_ROOT_VIEW` to its view name, such as
  `layouts.app` for `resources/views/layouts/app.html`.
- `resources/js/Pages/` contains public, account and workspace pages.
  Keep component names and case synchronized with Python. For example,
  `Inertia.render("Home")` resolves to `resources/js/Pages/Home.svelte`.
- `resources/js/Layouts/AppLayout.svelte` wraps every page, including the error
  page. Put shared navigation here. The layout stays mounted during Inertia visits.
- `resources/css/app.css` extends the Orionis stylesheet and its local fonts.
  The welcome page, dashboard and account forms share `resources/css/orionis.svg`.
  The root template uses `/favicon.ico`, served by Orionis.
- `vite.config.ts` pairs `@orionis-framework/vite-plugin/inertia` with
  `@sveltejs/vite-plugin-svelte`. The Orionis plugin registers the Inertia plugin.
  Development, browser builds and optional SSR use `resources/js/app.ts`.
  `config/inertia.py` already selects this entry. Override `INERTIA_ENTRY`
  only if you also change the Vite input and the `build:ssr` script.
- Use `Env.get(...)` directly in `config/`. Orionis parses the environment
  values. Keep `.env` private and rebuild cached configuration after changes.

## Verification

Run these checks from the project root, using an isolated SQLite database
and the file mailer for integration work.

```sh
uv run orionis tests
uv run ruff check .
uv run ruff format --check .
npm run check
npm run build
npm run build:ssr
```

`npm run check` runs `svelte-check --tsconfig ./tsconfig.json`. The Python suite covers
account flows, schema validation, trusted origins, route policies,
administrator seeding and the user factory. The Inertia tests check entry
points, manifest location, history encryption and matching translation keys
and placeholders. `tests/test_example.py` checks path resolution and service
injection independently of the sample pages and database.

After authentication changes, verify guest redirects, an authorized profile,
denial to ordinary users on `/admin/users` and successful sign-out. Test
hydration when serving the renderer bundle.

## Production

If you expose an MCP server over HTTP, list trusted browser origins explicitly
in `CORS_ALLOW_ORIGINS`. By default, MCP rejects requests that carry an
`Origin` header. This also applies to the Inspector. Review the same setting
for HTTP and WebSocket routes before changing it.

Remove `INERTIA_DEV_ORIGIN`, set `APP_ENV=production` and `APP_DEBUG=False`.
Set `APP_URL` to an HTTPS origin, `AUTH_REMEMBER_SECURE=True` and
`SESSION_SECURE=True`. Serve over HTTPS. Use a shared session backend suited
to your worker topology.

Build with `npm ci` and `npm run build` before switching the server to the
release. With the default disk settings, map `/build/assets/` to
`storage/app/public/build/assets/`. Preserve hashed assets during rollout.
Keep the client manifest readable by Orionis and `storage/inertia/ssr/`
accessible to the renderer. Keep both private. Never expose the entire
`storage/` tree, hidden files, source maps or configuration. Proxy application
routes to Orionis. Keep dynamic pages, messages, cookies and redirects out
of shared caches. Exclude query strings from access logs so one-time transfer
identifiers never enter telemetry.

### Optional server rendering

Build the browser bundle first, then run `npm run build:ssr` in the project
root. Use the same locked dependencies for both builds. Keep the Node runtime
dependencies alongside the client. Start the foreground renderer under a
separate supervisor.

```sh
uv run orionis inertia:start-ssr
```

Orionis sets `NODE_ENV=production` and passes `--optimize-for-size` to Node.
Check the managed process with `uv run orionis inertia:status` and stop it
with `uv run orionis inertia:stop-ssr`. Check HTTP readiness separately.

The renderer listens on loopback port 13714. To change it, set `SSR_PORT`
when running `npm run build:ssr` and update both origins below. Restrict
network access to the renderer. Never expose its administrative, health or
render endpoints through a public proxy. Set the following in the application
environment, retaining any other allowed outbound origins, and restart Orionis.

```dotenv
HTTP_CLIENT_ALLOWED_ORIGINS="list:['http://127.0.0.1:13714']"
INERTIA_SSR_URL="http://127.0.0.1:13714"
INERTIA_SSR_REQUIRED=False
```

A renderer outage falls back to browser rendering. Choose
`INERTIA_SSR_REQUIRED=True` to require a 503 instead. Keep SSR off when
using only Vite's development server.

## Documentation

| Explore this template | Guides |
| :--- | :--- |
| **[Page routes](routes/pages.py)** · Map URLs to Python controllers and guard private pages. | [English](https://docs.orionis-framework.com/en/inertia/configuration/) · [Español](https://docs.orionis-framework.com/es/inertia/configuration/) |
| **[Welcome page](resources/js/Pages/Welcome.svelte)** · Display page data and translated messages in Svelte. | [English](https://docs.orionis-framework.com/en/inertia/properties/) · [Español](https://docs.orionis-framework.com/es/inertia/properties/) |
| **[Vite](vite.config.ts)** · Build the browser client and the optional server renderer. | [English](https://docs.orionis-framework.com/en/inertia/rendering/) · [Español](https://docs.orionis-framework.com/es/inertia/rendering/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/inertia_svelte_1.x/LICENCE">MIT license</a>.
</p>
