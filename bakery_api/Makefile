.PHONY: build up down migrate makemigrations test

build:
	docker-compose build

up:
	docker-compose up -d --remove-orphans

down:
	docker-compose down

# crear migration (debe editar alembic env para target_metadata)
makemigrations:
	docker-compose run --rm web alembic revision --autogenerate -m "auto"

migrate:
	docker-compose run --rm web alembic upgrade head

test:
	pytest -q
