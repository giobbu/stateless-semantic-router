
# Stage 1: Build dependencies
FROM python:3.12.10-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:0.7.8 /uv /uvx /bin/

WORKDIR /app

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# Copy dependency definitions
COPY pyproject.toml uv.lock ./

# Install dependencies without installing the project
RUN uv sync --frozen --no-install-project --no-dev


# Stage 2: Runtime
FROM python:3.12.10-slim

WORKDIR /app

ENV PATH="/app/.venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy virtual environment
COPY --from=builder /app/.venv /app/.venv

# Copy application
COPY app/ ./app/

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
