<p align="center">
  <a href="https://orionis-framework.com/">
    <img src="https://raw.githubusercontent.com/orionis-framework/.github/main/profile/assets/orionis.jpg" width="100%" alt="Orionis Framework — Cosmo reaches for a shooting star" />
  </a>
</p>

<p align="center">
  <strong>Orionis Slim Worker</strong><br />
  Dispatch background jobs to a SQLite queue and schedule recurring commands.
</p>

<p align="center">
  <a href="#installation"><strong>Get started</strong></a> &nbsp;&nbsp;
  <a href="#run-the-scheduler-and-worker"><strong>Scheduler</strong></a> &nbsp;&nbsp;
  <a href="#run-the-tests"><strong>Tests</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/en/queues/"><strong>Documentation</strong></a> &nbsp;&nbsp;
  <a href="https://docs.orionis-framework.com/es/queues/"><strong>En español</strong></a> &nbsp;&nbsp;
  <a href="https://github.com/orionis-framework/framework"><strong>Framework</strong></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/orionis/"><img src="https://img.shields.io/pypi/v/orionis?label=PyPI&amp;style=flat-square&amp;labelColor=152746&amp;color=007b91" alt="Latest Orionis release on PyPI" /></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/Python-3.14%2B-26659a?style=flat-square&amp;labelColor=152746&amp;logo=python&amp;logoColor=white" alt="Python 3.14 or later" /></a>
  <a href="https://github.com/orionis-framework/skeleton/tree/slim_worker_1.x"><img src="https://img.shields.io/badge/Template-Slim%20Worker-007b91?style=flat-square&amp;labelColor=152746" alt="Slim Worker template" /></a>
  <a href="https://github.com/orionis-framework/skeleton/blob/slim_worker_1.x/LICENCE"><img src="https://img.shields.io/badge/License-MIT-ffce54?style=flat-square&amp;labelColor=152746" alt="MIT license" /></a>
</p>

<a id="process-your-first-job"></a>

## Installation

Use Python 3.14 or later, [uv](https://docs.astral.sh/uv/getting-started/installation/) and [Git](https://git-scm.com/install/). This template requires Orionis `>=1.24.0,<2.0`.

To start a new project, clone the [`slim_worker_1.x`](https://github.com/orionis-framework/skeleton/tree/slim_worker_1.x) branch. If you already have a checkout, skip this step and work from its root directory.

```bash
git clone --branch slim_worker_1.x --single-branch https://github.com/orionis-framework/skeleton.git my-worker
cd my-worker
```

The producer and worker run as separate CLI processes. Use a dedicated development database and queue. Install the dependencies, prepare the queue tables and dispatch your first message.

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

| Explore this template | Guides |
| :--- | :--- |
| **[Producer](app/console/commands/dispatch_example_command.py)** · Dispatch a job with a message from the command line. | [English](https://docs.orionis-framework.com/en/queues/jobs-and-dispatch/) · [Español](https://docs.orionis-framework.com/es/queues/jobs-and-dispatch/) |
| **[Job](app/jobs/log_message_job.py)** · Handle a queued message in a worker. | [English](https://docs.orionis-framework.com/en/queues/workers/) · [Español](https://docs.orionis-framework.com/es/queues/workers/) |
| **[Scheduler](app/console/scheduler.py)** · Choose when a recurring task runs. | [English](https://docs.orionis-framework.com/en/console/task-scheduling/) · [Español](https://docs.orionis-framework.com/es/console/task-scheduling/) |

[All templates](https://github.com/orionis-framework/skeleton/branches/all) · [Orionis guides](https://docs.orionis-framework.com/en/getting-started/) · [Guías en español](https://docs.orionis-framework.com/es/getting-started/) · [API reference](https://api.orionis-framework.com/)

---

<p align="center">
  Created and maintained by <a href="https://github.com/rmunate">Raúl Mauricio Uñate Castro</a><br />
  Released under the <a href="https://github.com/orionis-framework/skeleton/blob/slim_worker_1.x/LICENCE">MIT license</a>.
</p>
