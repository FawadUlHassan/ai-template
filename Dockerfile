FROM python:3.11-slim

WORKDIR /app
COPY . /app

RUN pip install --no-cache-dir uv && \
    uv venv && \
    uv sync

EXPOSE 8000
CMD ["uv", "run", "uvicorn", "aitemplate.api:app", "--host", "0.0.0.0", "--port", "8000"]
