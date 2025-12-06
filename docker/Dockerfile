FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY src ./src
COPY artifacts ./artifacts
COPY docker/gunicorn.conf.py ./gunicorn.conf.py

ENV PORT=8080
CMD ["gunicorn", "-k", "uvicorn.workers.UvicornWorker", "src.api.app:app", "-c", "./gunicorn.conf.py"]
