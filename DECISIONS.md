# Decisions

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-12-13 | Dependency manager: uv (`pyproject.toml` + `uv.lock`) | Fast, manages the Python version itself | Approved |
| 2026-12-13 | Python 3.12 | Stable, supported by all planned libraries | Approved |
| 2026-12-13 | Layered layout: `src/jobradar/{sources,adapters,enrichment,matching,bot,db,scheduler}` | Mirrors the pipeline components | Approved |
| 2026-12-13 | Tooling: ruff (lint + format), pytest | Single fast linter/formatter, standard test runner | Approved |
| 2026-12-13 | pre-commit (ruff, basic file checks, import-linter) + GitHub Actions CI (ruff, import-linter, pytest) | Catch issues before commit and on every push | Approved |
| 2026-12-13 | Layer contract: `bot \| scheduler` → `matching \| enrichment \| adapters` → `sources \| db`; siblings don't import each other | Keep pipeline components decoupled | Proposed |
| 2026-12-13 | Interface language: English by default; translations in `src/jobradar/i18n/locales/<code>.json`, fallback to English, user locale from Telegram `language_code` | App must be in English but extensible to other languages | Approved (format proposed) |
| 2026-12-13 | No runtime dependencies yet | Telegram library and LLM provider not chosen | Proposed |
