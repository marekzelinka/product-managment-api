start:
    uv run uvicorn src.main:app

dev:
    uv run uvicorn src.main:app --reload

test:
    uv run pytest

typecheck:
    uv run ty check

lint:
    uv run ruff check --fix

format:
    uv run ruff format
