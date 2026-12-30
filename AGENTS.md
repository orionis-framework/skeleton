# Orionis Inertia with Svelte

Trace `bootstrap/app.py` to `routes/pages.py`, the relevant controller in
`app/http/controllers/` and its component in `resources/js/Pages/`. Add
`[Controller, "method"]` routes to the appropriate group and keep guest,
session and permission middleware in place. Preserve `.pageForm(back=...)`
for form redirects. Check route policies in `tests/test_page_routes.py`
when extending the application. Register conventional HTTP and API operations
in `routes/web.py` and `routes/api.py` respectively.

Use `from orionis.support.facades import Inertia` in page actions. Await
`Inertia.render(...)` and call `Inertia.flash(...).redirect(...)` synchronously.
The facade is available only during a page request. Keep authentication and
account services injected. Shared identity fields come from `app/http/shared.py`.
Keep authorization on the server. In `config/` use `Env.get(...)` directly.

## Client

The Svelte entry is `resources/js/app.ts`. Use `resources/js/Layouts/AppLayout.svelte`
for navigation and `resources/css/app.css` for styles. Orionis supplies the
base fonts and serves `/favicon.ico`. Inspect `config/inertia.py`,
`vite.config.ts` and `resources/views/app.html` for asset or layout changes.
The Vite configuration pairs `@orionis-framework/vite-plugin/inertia` with
`@sveltejs/vite-plugin-svelte`. Keep the project entry and the SSR build script aligned.

Use `useTranslations()` from `@orionis-framework/vite-plugin/i18n/svelte`
inside components.
Translate in the markup or a `$derived` expression to follow locale changes.
Keep public `ui.*` keys aligned in `resources/lang/{en,es}/ui.json`.
Keep server catalogs out of browser imports.

Keep the client manifest private at `storage/inertia/client/manifest.json`.
Browser assets belong in `storage/app/public/build/` by default. Keep SSR
private in `storage/inertia/ssr/`.

## Setup and checks

Use Python 3.14 or later, uv and Node.js 24. Run `uv sync` to install
Orionis `>=1.24.0,<2.0` from PyPI, then run `npm ci --include=dev` to install
`@orionis-framework/vite-plugin@1.0.0` and the other locked npm dependencies.
With `.env.reference` defaults, `uv run orionis serve --hot`
serves the application at `http://127.0.0.2:8002` and Vite on port 5175.

Use a targeted lookup in the installed package.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find pageForm --lang en --module inertia
```

Read only the lines you need with `--lines` and the returned path. Switch
to `--module auth` for sessions and authorization.

Preserve CSRF, account activation, trusted `APP_URL` origins and one-time
reset links. Never print `.env`, message bodies, credentials or tokens.
Preserve existing keys. Use isolated SQLite databases and the file mailer
for integration checks. Run `uv run orionis migrate` and
`uv run orionis auth:migrate` against the test database first. The optional
admin account needs `SEED_ADMIN_PASSWORD` before the first `uv run orionis seed`.
Use a unique secret of 8 to 1024 characters with uppercase and lowercase
letters and a digit. Unset it immediately afterwards.

Run `uv run --no-sync orionis tests`, `uv run --no-sync ruff check .`,
`uv run --no-sync ruff format --check .`, `npm run check`, `npm run build`
and `npm run build:ssr`. Keep `tests/test_example.py` independent of specific
routes and page content. After authentication changes, check guest redirects,
an authorized profile, denial to ordinary users on `/admin/users` and successful
sign-out. Report any checks you could not complete.
