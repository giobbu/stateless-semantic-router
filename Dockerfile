
# Stage 1: Build dependencies
FROM python:3.12.10-slim AS builder

COPY --from=ghcr.io/astral-sh/uv:0.7.8 /uv /uvx /bin/

WORKDIR /home

ENV UV_COMPILE_BYTECODE=1
ENV UV_LINK_MODE=copy

# Copy dependency definitions
COPY pyproject.toml uv.lock ./

# Install dependencies without installing the project
RUN uv sync --frozen --no-install-project --no-dev


# Stage 2: Runtime
FROM python:3.12.10-slim

RUN groupadd --system appuser \
    && useradd --system --gid appuser appuser \
    && chown appuser:appuser /home

WORKDIR /home

ENV PATH="/home/.venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy virtual environment
COPY --from=builder /home/.venv /home/.venv
# Set ownership of the /app* to the appuser
COPY --chown=appuser:appuser app/ ./app/

USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
