[![CI](https://github.com/giobbu/stateless-semantic-router/actions/workflows/ci.yml/badge.svg)](https://github.com/giobbu/stateless-semantic-router/actions/workflows/ci.yml)
[![codecov](https://codecov.io/gh/giobbu/stateless-semantic-router/graph/badge.svg)](https://codecov.io/gh/giobbu/stateless-semantic-router)

# Semantic Router

Semantic routing API built with **FastAPI**, **Docker Model Runner (DMR)** and **Qdrant**. It matches a natural-language query to routes by meaning, not exact keywords.

## Requirements

- Docker Desktop, or Docker Engine with Compose
- Docker Model Runner enabled and reachable from containers
- Embedding model: `ai/qwen3-embedding` (default)
- [uv](https://docs.astral.sh/uv/) (tests only)

## Quick start

```bash
git clone https://github.com/giobbu/stateless-semantic-router.git
cd stateless-semantic-router
cp .env.example .env
docker model pull ai/qwen3-embedding
make build
```

API docs: <http://localhost:8000/docs>

> DMR URL on Docker Desktop: `http://model-runner.docker.internal/engines/v1`. Other setups may differ: set it in the Compose file, whose `environment` values override `.env`.

## API

| Method | Path | Purpose |
|---|---|---|
| GET | `/` | Health check |
| POST | `/router` | Rank the routes sent in the request (stateless) |
| POST | `/register` | Store routes in a Qdrant collection |
| POST | `/routing` | Return the best stored route |
| GET | `/collections` | List collections |

### Stateless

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

### Stateful

```bash
curl -X POST http://localhost:8000/register \
  -H "Content-Type: application/json" \
  -d '{
    "collection_name": "routes_collection",
    "routes": [{"name": "Route A", "description": "A scenic route through the mountains."}]
  }'

curl -X POST http://localhost:8000/routing \
  -H "Content-Type: application/json" \
  -d '{"collection_name": "routes_collection", "query": "I want a scenic drive."}'
```

## Monitoring

Stack: **cAdvisor** (container metrics) → **Prometheus** (storage) → **Grafana** (dashboards). Requires Docker Compose 2.23.1+.

```bash
docker compose -p monitoring -f docker/docker-compose.monitoring.yml up -d
```

| Service | URL |
|---|---|
| cAdvisor | <http://localhost:8080> |
| Prometheus | <http://localhost:9090/targets> (`cadvisor` must be **UP**) |
| Grafana | <http://localhost:3000> |

### Import the Grafana dashboard

1. Log in with `admin` / `admin` and set a new password.
2. Go to **Dashboards → New → Import**.
3. Enter ID `19792` and click **Load**.
4. Select **Prometheus** as `DS_PROMETHEUS`.
5. Click **Import**.

No data? Set the time range to **Last 15 minutes** and wait a couple of minutes. Disk panels may stay empty because `disk` metrics are disabled.

Stop monitoring:

```bash
docker compose -p monitoring -f docker/docker-compose.monitoring.yml down
```

> **Security:** cAdvisor runs privileged with access to the Docker socket. Use it for local development; ports are bound to `127.0.0.1`.
>
> On macOS, host metrics refer to the Docker Desktop Linux VM.

## Development

| Command | Action |
|---|---|
| `make dev-up` | Build and start in development mode |
| `make dev-again` | Restart the router service |
| `make dev-down` | Stop development containers |
| `make destroy` | Stop and remove containers |
| `make help` | List commands |

## Tests

```bash
uv sync
uv run pytest --cov=app --cov-report=term-missing
```

## License

Apache-2.0

