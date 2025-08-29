FROM python:3.12 as builder
WORKDIR /app
RUN pip install uv
COPY pyproject.toml ./
RUN uv pip compile pyproject.toml --output-file /tmp/requirements.txt



FROM python:3.12-slim

WORKDIR /app

COPY --from=builder /tmp/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir --requirement requirements.txt
COPY . app
EXPOSE 8000
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]