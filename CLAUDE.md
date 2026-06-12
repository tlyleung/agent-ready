# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Setup

```bash
uv sync                    # install dependencies
uv run pre-commit install  # install the git pre-commit hook (once per clone)
```

## Pre-commit

`.pre-commit-config.yaml` runs `ruff` (lint with `--fix`) and `ruff-format`, plus standard
hooks. All three run as `local` hooks via `uv run …`, so they share the single uv-pinned dev
dependency — there's no hook `rev` to keep in step with `pyproject.toml`. Run on demand with
`uv run pre-commit run --all-files`.

Type checking is `ty` (still pre-1.0) — a blocking `local` hook runs `uv run ty check` over the
whole project; check by hand with the same command. `ty` is a dev dependency, so the hook and
the manual command stay on one pinned version.

The ruff hooks receive the staged files and `require_serial` (they rewrite files, so they stay
scoped to the commit and let ruff self-parallelize); `ty` runs once over the whole project
(`pass_filenames: false`) because type-checking is whole-program and read-only. The hooks
lint/format/type-check only — pytest is left out and runs separately.

## CI and Claude Code hooks

Two more layers enforce the same ruff/ty gates outside pre-commit:

- **Claude Code hooks** (`.claude/settings.json`): a `PostToolUse` hook auto-formats Python
  after every edit (files may change under you), and a `Stop` hook blocks the turn when
  `ruff check`, `ruff format --check`, or `ty check` fail — leave them green before finishing.
- **CI** (`.github/workflows/ci.yml`): re-runs ruff, ty, and pytest, plus `uv audit` (a CVE
  scan of the locked dependency tree). CI installs with `uv sync --locked`, so **commit
  `uv.lock`** alongside any dependency change or the run fails.

## Development workflow — TDD

Work test-first. For each new unit of behavior:

1. Write the test in `tests/` first, expressing the intended behavior.
2. Run it (`uv run pytest tests/test_foo.py::test_bar`) and confirm it fails for the *right*
   reason — not an import error or typo.
3. Write the minimum code to make it pass.
4. Refactor with the test green.

The test drives the implementation, not the reverse. A commit may include both, but the test must have come first. The ruff and ty gates apply to test code too — though `tests/` are exempt from the annotation (`ANN`) and docstring (`D`) rules (see the per-file ignores in `pyproject.toml`).

## Coding conventions

Write code that passes `ruff` and `ty` on the first try — don't emit a violation and fix it
after the hook complains. The rules that bite at write-time:

- **Line length is 100.** When a trailing `# comment` would push a line past 100, put the
  comment on its own line *above* the code instead of letting the formatter wrap the statement.
- **Annotate every function signature** (ruff `ANN`). These feed `ty`, so make them accurate,
  not just present. `typing.Any` is allowed where genuinely dynamic (e.g. JSONL row dicts).
- **Google-style docstrings on all public API** (ruff `D` + pydocstyle convention) — `Args:` /
  `Returns:` / `Raises:` sections. Magic methods and `__init__` are exempt.
- **Use `pathlib.Path`**, not `os.path`, for filesystem work.
- **No insecure shortcuts** (ruff `S`). Don't use `shell=True`, `eval`/`exec`, `yaml.load`
  without `SafeLoader`, hardcoded secrets, or `assert` for runtime validation — bandit blocks
  the patterns agents tend to copy from training data.
- **No blanket suppressions** (ruff `PGH`). A `# noqa` must carry a rule code, and never silence
  `ty` with a bare `# type: ignore` — narrow it or fix the cause.
- The full lint set lives in `pyproject.toml` under `[tool.ruff.lint]` (each rule is commented
  there); it's a deliberately bug- and security-focused set. `ruff-format` owns layout — don't
  hand-format around it.
