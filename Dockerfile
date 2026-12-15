# AssetArc runs the same on amd64 and arm64 (laptops, Raspberry Pi,
# Apple Silicon, cloud VMs) -- that is the point of this image.
FROM python:3.12-slim

ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /srv/assetarc

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN adduser --disabled-password --gecos "" appuser \
    && chown -R appuser:appuser /srv/assetarc
USER appuser

EXPOSE 5000

# $PORT is set by most platforms (Render, Fly.io, ...); default to 5000.
CMD ["sh", "-c", "gunicorn --bind 0.0.0.0:${PORT:-5000} --workers 2 --threads 4 --timeout 60 app:app"]
