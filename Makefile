# Makefile

.PHONY: help install upgrade test

help:
	@echo "Getting Started Commands:"
	@echo "  make build	  - Build and start the Docker containers"
	@echo "  make destroy	- Stop and remove the Docker containers"
	@echo "  make dev-up	  - Start the Docker containers in development mode"
	@echo "  make dev-again - Restart the Docker containers in development mode"
	@echo "  make dev-down  - Stop the Docker containers in development mode"

build:
	@echo "Building and starting the Docker containers..."
	docker compose -p semantic-router up --build -d

destroy:
	@echo "Stopping and removing the Docker containers..."
	docker compose -p semantic-router down

dev-up:
	@echo "Starting the Docker containers in development mode..."
	docker compose -p semantic-router-dev -f docker-compose.dev.yml  up -d

dev-again:
	@echo "Restarting the Docker containers in development mode..."
	docker compose -p semantic-router-dev -f docker-compose.dev.yml restart semantic-router

dev-down:
	@echo "Stopping the Docker containers in development mode..."
	docker compose -p semantic-router-dev -f docker-compose.dev.yml down