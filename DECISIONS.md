# Decisions

| Date | Decision | Reason | Status |
|---|---|---|---|
| 2026-12-13 | Dependency manager: uv (`pyproject.toml` + `uv.lock`) | Fast, manages the Python version itself | Approved |
| 2026-12-13 | Python 3.12 | Stable, supported by all planned libraries | Approved |
| 2026-12-13 | Layered layout: `src/jobradar/{sources,adapters,enrichment,matching,bot,db,scheduler}` | Mirrors the pipeline components | Approved |
| 2026-12-13 | Tooling: ruff (lint + format), pytest | Single fast linter/formatter, standard test runner | Approved |
| 2026-12-13 | No runtime dependencies yet | Telegram library and LLM provider not chosen | Proposed |
