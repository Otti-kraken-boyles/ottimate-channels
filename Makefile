.PHONY: run test lint typecheck coverage migrate

run:
	uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest

coverage:
	coverage run -m pytest
	coverage report

lint:
	ruff check app tests

typecheck:
	mypy app

migrate:
	alembic upgrade head

docker-up:
	docker compose up --build

docker-down:
	docker compose down
