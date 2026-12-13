# Job-Radar

[![CI](https://github.com/qperjkee/Job-Radar/actions/workflows/ci.yml/badge.svg)](https://github.com/qperjkee/Job-Radar/actions/workflows/ci.yml)

## Development

```bash
uv sync                          # install dependencies
uv run pre-commit install        # enable git hooks (once per clone)

uv run pytest                    # tests
uv run ruff check . --fix        # lint
uv run ruff format .             # format
uv run lint-imports              # check layer boundaries
uv run pre-commit run --all-files  # everything the hook runs
```
