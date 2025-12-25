# Lessons Learned (Module 0)

- Reproducibility comes from `pyproject.toml` + lockfile (`uv.lock`), not “works on my machine”.
- Keep logic in `src/`; notebooks are consumers, not the source of truth.
- Use the same core module for CLI + API to avoid duplicate implementations.
- Pre-commit + CI catch problems early and make repos look professional.
- Config belongs in `.env` + pydantic settings; never hardcode secrets.
