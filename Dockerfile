# Professor Online: imagem para VPS Hostinger (Docker) ou qualquer servidor com Docker.
FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000 \
    NAUBERT_DB=/data/app.db \
    MODO_DEMO=0

WORKDIR /app
COPY . /app

# Usuario sem privilegios e pasta de dados (volume persistente).
RUN useradd --create-home --uid 10001 app \
    && mkdir -p /data \
    && chown -R app:app /data
USER app

VOLUME ["/data"]
EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
  CMD python3 -c "import os,urllib.request;urllib.request.urlopen('http://127.0.0.1:'+os.environ.get('PORT','8000')+'/api/status',timeout=4)" || exit 1

CMD ["python3", "app.py"]
