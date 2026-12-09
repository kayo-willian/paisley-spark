# Contributing to Paisley Spark

Keep changes focused on local Samsung TV control for Linux. Preserve the application ID, configuration compatibility and the supported English and Brazilian Portuguese interface.

## Development setup

Follow the [development instructions](README.md#development) to create a virtual environment with system GTK bindings and install the Python dependency. From the repository root, run:

```bash
.venv/bin/python -m compileall -q paisley_spark tests
.venv/bin/python -m unittest discover -s tests -v
shellcheck scripts/*.sh
git diff --check
```

Use mocked network responses for unit tests. Real-device testing is separate: record the TV model, firmware, desktop environment, installation method and the controls exercised. Test only on devices you are authorized to control.

Update relevant documentation and translations when behavior changes. Do not commit tokens, local configuration, personal device identifiers or unredacted network logs. Describe what was tested and what remains unverified. See [SECURITY.md](SECURITY.md) for vulnerability reporting.
