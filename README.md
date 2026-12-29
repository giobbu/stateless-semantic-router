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



## License

License Apache-2.0

