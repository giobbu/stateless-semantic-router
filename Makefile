# Makefile

.PHONY: help build destroy dev-up dev-again dev-down

COMPOSE= docker compose -p semantic-router -f docker/docker-compose.yml
COMPOSE_DEV= docker compose -p semantic-router-dev -f docker/docker-compose.dev.yml

help:
	@echo "Getting Started Commands:"
	@echo "  make build	  - Build and start the Docker containers"
	@echo "  make destroy	- Stop and remove the Docker containers"
	@echo "  make dev-up	  - Start the Docker containers in development mode"
	@echo "  make dev-again - Restart the Docker containers in development mode"
	@echo "  make dev-down  - Stop the Docker containers in development mode"

build:
	@echo "Building and starting the Docker containers..."
	$(COMPOSE) up --build -d

destroy:
	@echo "Stopping and removing the Docker containers..."
	$(COMPOSE) down

dev-up:
	@echo "Starting the Docker containers in development mode..."
	$(COMPOSE_DEV) up --build -d

dev-again:
	@echo "Restarting the Docker containers in development mode..."
	$(COMPOSE_DEV) restart semantic-router

dev-down:
	@echo "Stopping the Docker containers in development mode..."
	$(COMPOSE_DEV) down