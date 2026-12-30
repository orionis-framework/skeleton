<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis Slim API</strong><br />
  Build a JSON API with typed responses, a sample endpoint and interactive OpenAPI documentation.
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#interactive-api-documentation"><strong>OpenAPI</strong></a> &nbsp;&nbsp;
  <a href="#running-the-tests"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/openapi/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/openapi/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/slim_api_1.x"><img src="https://img.shields.io/badge/Template-Slim%20API-007b91?style=flat-square&amp;labelColor=152746" alt="Slim API template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/slim_api_1.x/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="getting-started"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/install/). This template requires Orionis `>=1.24.0,<2.0`.

To start a new project, clone the [`slim_api_1.x`](https://github.com/orionis-framework/skeleton/tree/slim_api_1.x) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch slim_api_1.x --single-branch https://github.com/orionis-framework/skeleton.git my-api
cd my-api
```

Install the dependencies and list the commands available in your application.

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

Open [Swagger UI](http://127.0.0.1:8000/docs) to explore the API or call [the example endpoint](http://127.0.0.1:8000/api/example) directly. It returns HTTP 200 with an `application/json` body.

```json
{
  "message": "Orionis API is working",
  "status": "healthy"
}
```

[routes/api.py](routes/api.py) registers the named route `api.example` under the `/api` prefix. [HomeController.health](app/http/controllers/home_controller.py) returns a [HealthResponse](app/http/schemas/health_response.py) instance. Orionis uses this schema to serialize the result and describe both required fields in OpenAPI.

The example returns a fixed message and requires no database or credentials. Use [the built-in health check](http://127.0.0.1:8000/up) for the server. The root URL `/` returns HTTP 404 because the starter registers no browser pages.

## Configuration

Set `APP_VERSION` in `.env` to identify your application release. It defaults to `1.0.0`. Set `APP_HOST` and `APP_PORT` to change the listener. Explicit `--host` and `--port` options take precedence for that server process.

[config/app.py](config/app.py) loads the public origin and listener settings at startup. Inject `IApplication` into a service or controller and read `app.config("app.url")`, `app.config("app.host")` or `app.config("app.port")`.

The project supplies settings for the application, HTTP, authentication, database connections and OpenAPI. Other services use Orionis defaults. Set `CACHE_PREFIX` explicitly if you need to reuse an existing cache namespace. Orionis creates runtime storage on demand and supplies the default favicon and robots file.

Place migrations in `database/migrations/` and run `uv run orionis migrate` when your API needs a database. To add a model or custom middleware, use `uv run orionis make:model Product` or `uv run orionis make:http-middleware Audit`. The generators create their target directories. Register custom middleware in [bootstrap/app.py](bootstrap/app.py) before `app.create()`.

Setting `APP_URL` to a public origin adds its hostname to the HTTP host allowlist. If a local health check receives HTTP 400, use the configured host name or include the additional trusted hostname in `ALLOWED_HOSTS`. Host entries omit schemes and ports.

For cross-origin browser clients, set `CORS_ALLOW_ORIGINS` to the origins you trust. Empty HTTP origin, method and header lists are treated as wildcards. Credentials are disabled by default. If you use SQL Server, configure a trusted server certificate. Encryption and certificate verification are enabled by default.

## Interactive API documentation

[Swagger UI](http://127.0.0.1:8000/docs) loads the [OpenAPI contract](http://127.0.0.1:8000/openapi.json) from the running application. Orionis generates it from the registered routes and schemas. Both endpoints are enabled by default.

Under **Status**, expand `GET /api/example`, select **Try it out** and then **Execute**. Compare the HTTP 200 response with the field descriptions and example values in `HealthResponse`.

[config/app.py](config/app.py) supplies the title and version from `APP_NAME` and `APP_VERSION`. [config/openapi.py](config/openapi.py) defaults to OpenAPI 3.2.1. Set `OPENAPI_SPEC_VERSION="3.1.0"` for tools that require OpenAPI 3.1. Customize `OPENAPI_SUMMARY` and `OPENAPI_DESCRIPTION` in `.env`. See [.env.reference](.env.reference) for the optional public contact, terms and license settings.

With `APP_ENV=development` and `APP_DEBUG=True`, the contract includes internal API operations. Other configurations publish only operations marked `visibility="public"`. The example declares `security=()` because it accepts anonymous requests. Documentation metadata leaves middleware and permissions in effect.

Before deployment, decide who can reach both documentation endpoints. To disable them together, remove `docs="/docs"` from [bootstrap/app.py](bootstrap/app.py) and restart the application.

## Running the tests

```shell
uv run orionis tests
```

[The example tests](tests/test_example.py) demonstrate synchronous dependency injection and asynchronous service resolution. You can replace the sample routes, controllers and schemas without changing these tests.

## Optional JWT authentication

The default API guard uses personal access tokens. The slim starter leaves identity models and authentication routes to your application. Configure `AUTH_MODEL` and apply authentication middleware to protected routes. Keep their OpenAPI security metadata consistent with the authentication policy.

JWT is disabled by default. To use it, install the extra with `uv add "orionis[jwt]>=1.24.0,<2.0"`. Read the installed guide for key configuration, refresh migrations and route protection.

```shell
uv run --no-sync python -I -B -m orionis.guidelines auth/docs/en/jwt.md
```

## Documentation

| Explore this template | Guides |
| :--- | :--- |
| **[API routes](routes/api.py)** · Register a new endpoint under `/api`. | [English](https://docs.orionis-framework.com/en/http/routing/) · [Español](https://docs.orionis-framework.com/es/http/routing/) |
| **[Controller](app/http/controllers/home_controller.py)** · Handle a request and return a typed response. | [English](https://docs.orionis-framework.com/en/http/controllers/) · [Español](https://docs.orionis-framework.com/es/http/controllers/) |
| **[Response schema](app/http/schemas/health_response.py)** · Describe the fields returned by `/api/example`. | [English](https://docs.orionis-framework.com/en/openapi/responses/) · [Español](https://docs.orionis-framework.com/es/openapi/responses/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/slim_api_1.x/LICENCE">MIT license</a>.
</p>
