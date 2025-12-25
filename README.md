# ai-template

A minimal, job-ready template that demonstrates:
- src-layout packaging
- uv (lockfile-based reproducible deps)
- .env config via pydantic-settings
- shared core logic used by:
  - CLI
  - FastAPI API
  - Jupyter notebooks
- lint/format (ruff), tests (pytest), pre-commit, CI

## Quickstart
```bash
cp .env.example .env
uv sync --extra dev
uv pip install -e .
make test
make run
