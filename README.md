# (Stateless) Semantic Router

A lightweight semantic routing API built with **FastAPI**, **Docker Model Runner (DMR)**, and **embedding models**.

The service evaluates an incoming natural-language query against a list of available routes and ranks them according to semantic similarity. This allows applications to select the most relevant route based on meaning rather than exact keyword matching.


## How It Works

The semantic router uses embeddings to represent text as numerical vectors.

For each incoming request, it generates:

- One embedding for the user's query.
- One embedding for each candidate route, based on its name and description.

It then calculates **cosine similarity**.

A higher score indicates greater semantic similarity between the query and the route description.

The API returns all candidate routes ordered from the highest to the lowest similarity score.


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

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/<your-repository>.git
cd <your-repository>
```


### 2. Start the application

```bash
docker compose up --build -d
```

### 3. Check the application

The API will be available at:

```text
http://localhost:8000
```

Interactive API documentation:

```text
http://localhost:8000/docs
```

OpenAPI specification:

```text
http://localhost:8000/openapi.json
```

## API Usage

### Endpoint

```http
POST /router
```

The endpoint receives a natural-language query and a list of candidate routes.

### Example request

```json
{
  "query": "I want to know the weather forecast for tomorrow",
  "routes": [
    {
      "name": "weather",
      "description": "Handles weather forecasts, current weather conditions, and temperature information."
    },
    {
      "name": "news",
      "description": "Handles news, current events, and information about recent developments."
    },
    {
      "name": "shopping",
      "description": "Handles product searches, price comparisons, and shopping recommendations."
    }
  ]
}
```

### Example response

```json
{
  "message": "Semantic routing completed successfully.",
  "query": "I want to know the weather forecast for tomorrow",
  "routes": [
    {
      "route": {
        "name": "weather",
        "description": "Handles weather forecasts, current weather conditions, and temperature information."
      },
      "score": 0.87
    },
    {
      "route": {
        "name": "news",
        "description": "Handles news, current events, and information about recent developments."
      },
      "score": 0.42
    },
    {
      "route": {
        "name": "shopping",
        "description": "Handles product searches, price comparisons, and shopping recommendations."
      },
      "score": 0.18
    }
  ]
}
```

*The similarity scores above are illustrative and may vary depending on the embedding model and input text.*

### Example using cURL

```bash
curl -X POST "http://localhost:8000/router" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What will the weather be like tomorrow?",
    "routes": [
      {
        "name": "weather",
        "description": "Provides weather forecasts and current weather conditions."
      },
      {
        "name": "news",
        "description": "Provides news and information about current events."
      }
    ]
  }'
```

## Future Improvements

Potential improvements include:

- Configurable minimum similarity thresholds.
- Route filtering based on similarity scores.
- Embedding caching to reduce repeated computation.
- Support for additional embedding providers.
- Automated tests and performance benchmarks.
- Request logging and monitoring.

## License

License Apache-2.0

