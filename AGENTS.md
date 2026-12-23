# Orionis Slim Worker

Start with `bootstrap/app.py`. Orionis discovers commands in `app/console/commands`. Trace `app:dispatch-example` from `app/console/scheduler.py` through `app/console/commands/dispatch_example_command.py` to `app/jobs/log_message_job.py`.

Check `config/queue.py` for the queue connection, `config/scheduler.py` for the schedule store and `config/database.py` for persistence. Read settings through the injected `IApplication` outside configuration files. Keep the job payload serializable and inject services into `handle`.

With Orionis 1.19.3 or later, search from the project root in one language (`en` or `es`). The header shows the version and package root, so skip `--help` and the diagnostic below.

```sh
uv run --no-sync python -I -B -m orionis.guidelines --find Queue.dispatch --lang es --module queues
```

Use `--lines` only for missing context. Match the file and range to the reported line.

```sh
uv run --no-sync python -I -B -m orionis.guidelines queues/docs/es/jobs-and-dispatch.md --lines 78:96
```

For older or unknown versions and previews without `--find`, locate the installed package without starting the app.

```sh
uv run --no-sync python -I -B -c "import orionis; from orionis.metadata import VERSION; print(VERSION, orionis.__path__[0])"
```

Under that root, inspect only the relevant `MODULE/docs/en/` or `MODULE/docs/es/` chapter, `MODULE/*.py` or `support/facades/*.pyi`. Check the release against `pyproject.toml` when compatibility matters. For lookups, do not scan all of `.venv`, read secrets or change dependencies.

Verify changes with `uv run --no-sync orionis tests`. The starter tests are independent of the sample job. For queue or scheduler changes, run the workflow in `README.md` against an isolated test database and queue. Verify the log entry and check for failed jobs. Report any gaps.
