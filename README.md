# Orionis Full Application Skeleton

This skeleton includes browser and API routes, the scheduler, MCP and WebSockets. It requires Python 3.14 or later and Orionis Framework `>=1.16.0,<2.0`.

## Getting started

From the project root, install the dependencies with uv and list the commands available in your application.

```shell
uv sync
uv run orionis list
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

On first startup, Orionis creates a local `.env` file and generates an `APP_KEY` if one is missing. Keep this key across restarts. Consult `.env.reference` for the available settings and add the overrides your application needs to `.env`.

To create the database tables and start the development server, run:

```shell
uv run orionis migrate
uv run orionis auth:migrate
uv run orionis serve
```

Browser routes use sessions and the default API guard uses personal access tokens. To enable JWT, run `uv add "orionis[jwt]>=1.16.0,<2.0"` and follow the installed guide with `uv run python -I -B -m orionis.guidelines auth/docs/en/jwt.md`.

After the migrations, `uv run orionis seed` creates the admin role and its permissions. To also create the `admin@example.com` account, set `SEED_ADMIN_PASSWORD` to a unique password in the local environment before the first seed run. Remove the password from the environment after seeding. Orionis records each completed seeder and skips it on later runs.

## Running the tests

```shell
uv run orionis tests
```

The example test checks that the application and its directory service resolve the same project root. Add your application's tests in `tests/`.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
