# Contributing

## Development

```bash
uv sync --dev
uv run ruff check src tests
uv run ruff format src tests
uv run mypy
uv run pytest
```

CI runs these on Python 3.11 through 3.15, plus a Markdown lint. The `echo` backend exercises the server without an API key.

## Releasing

The build takes its version from `pyproject.toml`, not from the tag, and CI installs with `uv sync --locked`. Update both files before tagging:

```bash
# edit pyproject.toml: version = "X.Y.Z"
uv lock
git commit -am "chore(release): bump version to X.Y.Z"
git tag vX.Y.Z
git push origin main vX.Y.Z
```

Pushing a `v*` tag creates the GitHub release, publishes to PyPI, and pushes the container image to GHCR.
