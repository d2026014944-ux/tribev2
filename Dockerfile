FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    ffmpeg \
    libsndfile1 \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml README.md LICENSE /app/
COPY tribev2 /app/tribev2

RUN pip install --upgrade pip setuptools wheel && \
    pip install -e .

CMD ["python", "-c", "import tribev2; print('tribev2 image ready')"]
