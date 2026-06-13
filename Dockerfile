FROM python:3.12-slim

WORKDIR /app

# Install system deps for psycopg2
RUN apt-get update && apt-get install -y --no-install-recommends \
    libpq-dev gcc \
    && rm -rf /var/lib/apt/lists/*

# Install Python deps first (layer cache)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Startup: wait for Postgres, run seed if empty, then launch
CMD ["sh", "-c", "\
  echo 'Waiting for PostgreSQL...' && \
  until python -c \"from app.database import engine; engine.connect()\" 2>/dev/null; do \
    sleep 1; \
  done && \
  echo 'DB ready. Seeding...' && \
  python seed.py && \
  echo 'Starting server...' && \
  uvicorn app.main:app --host 0.0.0.0 --port 8000 \
"]
