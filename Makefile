# Makefile

.PHONY: help install upgrade test

help:
	@echo "Getting Started Commands:"
	@echo "  make build	  - Build and start the Docker containers"
	@echo "  make destroy	- Stop and remove the Docker containers"

build:
	@echo "Building and starting the Docker containers..."
	docker compose -p semantic-router up --build -d

destroy:
	@echo "Stopping and removing the Docker containers..."
	docker compose -p semantic-router down