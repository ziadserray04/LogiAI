FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml /tmp/build/
COPY logiai/ /tmp/build/logiai/

RUN pip install --no-cache-dir "/tmp/build[api]" \
    && rm -rf /tmp/build

COPY models/ ./models/

ENV LOGIAI_HOME=/app

EXPOSE 8000

CMD ["uvicorn", "logiai.api.main:app", "--host", "0.0.0.0", "--port", "8000"]