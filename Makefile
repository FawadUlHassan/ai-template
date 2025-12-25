.PHONY: sync lint fmt test run api

sync:
	uv sync --extra dev

lint:
	uv run ruff check .

fmt:
	uv run ruff format .

test:
	uv run pytest -q

run:
	uv run python -m aitemplate.cli data/sample.log

api:
	uv run uvicorn aitemplate.api:app --host 0.0.0.0 --port 8000 --reload
