FROM python:3.11-slim

WORKDIR /ddap

COPY pyproject.toml ./
RUN pip install uv && uv sync --no-dev --no-editable

COPY src ./src

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
