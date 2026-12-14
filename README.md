# Orionis Worker Skeleton

Run background jobs and scheduled console commands with Orionis Framework. This starter requires Python 3.14 or later and Orionis `>=1.16.0,<2.0`.

## Run the example worker

From the project root, install the dependencies and create the queue tables in the default SQLite database. Dispatch a message, then process it in a separate command.

```shell
uv sync
uv run orionis queue:migrate
uv run orionis app:dispatch-example --message "Hello from the worker"
uv run orionis queue:work database --stop-when-empty
```

The dispatch command returns a job ID. The worker writes the message to the application log and exits when the queue has no ready jobs. Omit `--stop-when-empty` to keep listening.

This profile defaults to `QUEUE_CONNECTION=database`. Configure overrides in the local `.env` and consult `.env.reference` for available settings. If an existing `.env` selects `sync`, set `QUEUE_CONNECTION=database` to run the example across processes.

## Inspect the application

```shell
uv run orionis list
uv run orionis schedule:list
uv run orionis tests
```

`uv run python reactor list` runs the same command as `uv run orionis list`. An IDE can launch this application from another working directory using its Python interpreter and the full path to `reactor`.

The [scheduler](app/console/scheduler.py) registers the example producer once per minute. The [job](app/jobs/log_message_job.py) stores the message and receives its logger when the worker executes it.

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
