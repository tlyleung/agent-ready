# Agent Ready

A minimal Python agent-ready repository for AI-assisted development:
[uv](https://docs.astral.sh/uv/) for dependency management, [ruff](https://docs.astral.sh/ruff/)
for linting and formatting, and [ty](https://docs.astral.sh/ty/) for type checking.
Quality is enforced in three layers: pre-commit hooks, Claude Code hooks,
and CI, so generated code is checked no matter how it lands.

## Using this template

GitHub templates copy files, not repository settings, so after creating a repo
from this one:

1. **Rename the project** — `name` and `description` in `pyproject.toml`, and the
   title of this README.
2. **Install dependencies and git hook** (see Setup below).

## Setup

```bash
uv sync                    # install dependencies into .venv
uv run pre-commit install  # install git pre-commit hook (once per clone)
```

## Common commands

```bash
uv run ruff check --fix .      # lint (and auto-fix)
uv run ruff format .           # format
uv run ty check                # type-check
uv run pytest                  # run tests
```

## Layout

```
tests/   # pytest tests (TDD: write the test first)
```

See [`CLAUDE.md`](./CLAUDE.md) for the full conventions an AI coding assistant
should follow in this repo.
