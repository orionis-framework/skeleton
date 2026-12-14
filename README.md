# Orionis Slim API Skeleton

Build an HTTP API with Orionis. The skeleton includes an API route, a controller and global middleware. Use Python 3.14 or later and Orionis `>=1.16.0,<2.0`.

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

The built-in health check is available at `/up`. Send a GET request to `/api/example` to run the sample controller and receive its JSON health response.

## Running the tests

```shell
uv run orionis tests
```

The example test checks that the application and its directory service resolve the same project root. Add your application's tests in `tests/`.

## Optional JWT authentication

JWT is disabled by default. To use it, install the extra with `uv add "orionis[jwt]>=1.16.0,<2.0"` and set up your application's identity model. Read the installed guide for key configuration, refresh migrations and route protection.

```shell
uv run --no-sync python -I -B -m orionis.guidelines auth/docs/en/jwt.md
```

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
