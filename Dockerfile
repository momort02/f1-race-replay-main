# Dockerfile for F1 Race Replay web prototype
FROM python:3.11-slim-bullseye

# Avoid interactive prompts during package installation
ENV DEBIAN_FRONTEND=noninteractive
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000

WORKDIR /app

# System deps for some python packages (fastf1 may require build tools)
RUN set -eux; \
    apt-get update; \
    apt-get install -y --no-install-recommends --no-install-suggests \
        apt-utils ca-certificates gnupg dirmngr \
        build-essential gcc \
        libgl1-mesa-glx libglib2.0-0 \
    ; \
    rm -rf /var/lib/apt/lists/*

# Copy and install requirements
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r /app/requirements.txt

# Copy project
COPY . /app

# Ensure cache directories exist and are writable
RUN mkdir -p /app/.fastf1-cache /app/computed_data && chown -R root:root /app

EXPOSE ${PORT}

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "${PORT}"]
