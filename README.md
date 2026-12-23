# Orionis Slim API Skeleton

Build a JSON API with one route, a controller and a typed response. Use Python 3.14 or later and Orionis `>=1.19.1,<2.0`.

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

JWT is disabled by default. To use it, install the extra with `uv add "orionis[jwt]>=1.19.1,<2.0"`. Read the installed guide for key configuration, refresh migrations and route protection.

```shell
uv run --no-sync python -I -B -m orionis.guidelines auth/docs/en/jwt.md
```

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
