# Orionis Slim Worker

Run background jobs and schedule console commands with Python 3.14 or later and Orionis `>=1.19.1,<2.0`. The starter uses a database queue backed by SQLite. The producer and worker run as separate CLI processes.

## Process your first job

From the project root, install the dependencies, prepare the queue tables and dispatch a message. Use a dedicated development database and queue.

```shell
uv sync
uv run orionis queue:migrate
uv run orionis app:dispatch-example --message "Hello from the worker"
uv run orionis queue:work database --stop-when-empty
```

The command prints the job ID. The worker processes ready jobs on the default queue and exits when none are ready. Delayed jobs may still be waiting. Check `storage/logs/stack.log` for the following entry.

```text
Worker message: Hello from the worker
```

On first startup Orionis creates a local `.env` and generates an `APP_KEY` if one is missing. Keep the key private and stable. If you already have a local environment, check that `QUEUE_CONNECTION=database` and that both processes use the same database and queue.

## Run the scheduler and worker

The [scheduler](app/console/scheduler.py) registers `app:dispatch-example` once per minute. Inspect the schedule and start the producer in one terminal.

```shell
uv run orionis schedule:list
uv run orionis schedule:work
```

Start the worker in a second terminal.

```shell
uv run orionis queue:work database
```

Leave both processes running for at least one minute. Look for `Worker message: Hello from Orionis worker.` in the log. Stop each process with **Ctrl+C**.

Run one scheduler for a given schedule. `TASKS_MAX_INSTANCES` limits overlapping executions of the same scheduled task within that scheduler. Each dispatch creates a separate job. The worker uses `QUEUE_WORKER_CONCURRENCY` to control how many jobs it can execute at once.

## Customize the application

Orionis discovers [DispatchExampleCommand](app/console/commands/dispatch_example_command.py) in `app/console/commands`. It passes the message to [LogMessageJob](app/jobs/log_message_job.py). Only the message is stored in the job payload. The worker injects `ILogger` into `handle` when it executes the job.

To add a job, run `uv run orionis make:job process_invoice`. Register a command to dispatch it and update the schedule if it should recur. When removing the sample command, remove its scheduled entry too.

See [.env.reference](.env.reference) for the settings used by this starter.

| Setting | Effect |
| --- | --- |
| `QUEUE_CONNECTION` | Choose `database` for SQL, `redis` for Redis or `sync` for inline execution without a worker. |
| `QUEUE_DB_QUEUE` | Select the default logical queue for the database driver. |
| `QUEUE_REDIS_PREFIX` | Isolate Redis queue keys by application and environment. Start a Redis worker with `uv run orionis queue:work redis`. |
| `TASKS_STORE` | Choose where the scheduler stores task definitions. The default is `memory`. Run `uv run orionis schedule:migrate` when selecting `database`. |
| `LOG_CHANNEL` and `LOG_LEVEL` | Select the log destination and severity. The example uses the `stack` channel and logs at `info`. |

[Queue configuration](config/queue.py) selects the database driver and inherits the connection, failure storage and worker settings from Orionis. [Scheduler configuration](config/scheduler.py) controls scheduling independently. [Database configuration](config/database.py) enables SQL Server certificate verification by default. Use a database that enforces unique keys for SQL queues and failed jobs, including failures from Redis jobs.

Set `APP_VERSION` in `.env` to identify your application release. If migrating existing cache entries, set `CACHE_PREFIX` explicitly to reuse their namespace. Orionis defaults to `orionis`. Restart long-running workers and the scheduler after changes to code or configuration.

## Inspect failures and retry a job

The example job allows three attempts in total, with a 30-second timeout per attempt and delays of one and five seconds after the first two failures. Keep the reservation time above the execution timeout. The database connection defaults to a 90-second reservation.

List jobs that exhausted their attempts.

```shell
uv run orionis queue:failed
```

After correcting the cause, replace `FAILURE_ID` with the failure record ID shown by that command. Run the worker again if it has stopped.

```shell
uv run orionis queue:retry FAILURE_ID
uv run orionis queue:work database --stop-when-empty
```

## Run the tests

```shell
uv run orionis tests
```

[The example tests](tests/test_example.py) demonstrate synchronous dependency injection and asynchronous service resolution. They run independently of the example job and command. Use the first-job workflow above to verify queue processing after making changes.

For IDEs, launch the project interpreter with the full path to [reactor](reactor) and the command arguments. `uv run python reactor list` is equivalent to `uv run orionis list`.

## Documentation

- [Orionis guides](https://docs.orionis-framework.com/)
- [Framework API reference](https://api.orionis-framework.com/)
