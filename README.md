[![CI](https://github.com/giobbu/stateless-semantic-router/actions/workflows/ci.yml/badge.svg)](https://github.com/giobbu/stateless-semantic-router/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/giobbu/stateless-semantic-router/graph/badge.svg)](https://codecov.io/gh/giobbu/stateless-semantic-router)

# Semantic Router

A lightweight semantic routing API built with **FastAPI**, **Docker Model Runner (DMR)**, and **embedding models**.

The service evaluates an incoming natural-language query against a list of available routes and ranks them according to semantic similarity. This allows applications to select the most relevant route based on meaning rather than exact keyword matching.

## Requirements

- Docker Desktop or Docker Engine
- Docker Model Runner enabled and accessible from the application container
- An embedding model available in Docker Model Runner

The default configuration uses:

```text
ai/qwen3-embedding
```

Make sure the model is available in Docker Model Runner before starting the application.

### Docker Desktop configuration

For Docker Desktop, the application can access Docker Model Runner through:

```text
http://model-runner.docker.internal/engines/v1
```

The exact URL may differ depending on your Docker environment and Model Runner configuration.

## Getting Started

Clone the repository and create your environment file:

```bash
git clone https://github.com/giobbu/stateless-semantic-router.git
cd stateless-semantic-router
cp .env.example .env
```

Pull the embedding model, then build and start the containers:

```bash
docker model pull ai/qwen3-embedding
make build
```

The interactive API docs are available at <http://localhost:8000/docs>.

### Example request

```bash
curl -X POST http://localhost:8000/router \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Find the best route for a scenic drive.",
    "routes": [
      {"name": "Route A", "description": "A scenic route through the mountains."},
      {"name": "Route B", "description": "A fast highway between two cities."}
    ]
  }'
```

The `query` must be at least 5 characters long.

### Development

```bash
make dev-up     # build and start in development mode
make dev-again  # restart the router service
make dev-down   # stop the development containers
```

### Tests

With [uv](https://docs.astral.sh/uv/) installed:

```bash
uv sync
uv run pytest --cov=app --cov-report=term-missing
```

### Stopping the service

```bash
make destroy
```

Run `make help` to list the available commands.



## License

License Apache-2.0

