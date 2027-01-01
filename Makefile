# Makefile

.PHONY: help build destroy dev-up dev-again dev-down

# semantic router docker compose commands
COMPOSE= docker compose -p semantic-router -f docker/docker-compose.yml
COMPOSE_DEV= docker compose -p semantic-router-dev -f docker/docker-compose.dev.yml
# monitoring docker compose commands
COMPOSE_MONITOR=docker compose -p monitoring -f docker/docker-compose.monitor.yml

help:
	@echo "Getting Started Commands:"
	@echo "  make build	  - Build and start the Docker containers"
	@echo "  make destroy	- Stop and remove the Docker containers"
	@echo "  make dev-up	  - Start the Docker containers in development mode"
	@echo "  make dev-again - Restart the Docker containers in development mode"
	@echo "  make dev-down  - Stop the Docker containers in development mode"
	@echo "Monitoring Commands:"
	@echo "  make monitor-up	  - Start the monitoring Docker containers"
	@echo "  make monitor-down  - Stop the monitoring Docker containers"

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

monitor-up:
	@echo "Starting the monitoring Docker containers..."
	$(COMPOSE_MONITOR) up --build -d

monitor-down:
	@echo "Stopping the monitoring Docker containers..."
	$(COMPOSE_MONITOR) down