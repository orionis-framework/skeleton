# Orionis Application Skeleton

Use this project to build a Python application with Orionis Framework. It requires Python 3.14 or later and supports Orionis 1.x (`>=1.0,<2.0`).

## Getting started

From the project root, install the dependencies with uv and list the commands available in your application.

```shell
uv sync
uv run orionis list
```

On first startup, Orionis creates a local `.env` file and generates an `APP_KEY` if one is missing. Keep this key across restarts. Consult `.env.reference` for the available settings and add the overrides your application needs to `.env`.

## Running the tests

```shell
uv run orionis test
```

The example test checks that the application and its directory service resolve the same project root. Add your application's tests in `tests/`.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
