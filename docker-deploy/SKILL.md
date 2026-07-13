---
name: docker-deploy
description: "Genera Dockerfile multi-stage + docker-compose.yml + DEPLOY.md optimizados para self-hosting. Plataformas: Dokploy, Easypanel, Coolify, plain docker compose. Health checks, resource limits, secrets management. Trigger words: 'docker-deploy', 'dockerfile', 'docker compose', 'self-host', 'coolify'."
---

# docker-deploy — Deploy self-hosted Docker

## Objetivo
Preparar deployment self-hosted con Dockerfile production-grade + orquestación básica.

## Precondición
- Repo con stack detectado (node/python/rust/go)
- `init.sh` OK
- Decidir target: Dokploy · Easypanel · Coolify · plain compose · systemd bare-metal

## Pipeline

### 1. Detectar stack + target

Preguntar si ambigüedad. Defaults Vektrun:
- Python + FastAPI → `python:3.12-slim` + uvicorn workers
- Node + SvelteKit → `node:20-alpine` + adapter-node
- Rust → `rust:1.75-alpine` build stage + `scratch` runtime
- Go → `golang:1.22-alpine` build + `alpine` runtime

Target self-hosting:
- **Coolify** — mi default (Mauri usa), open source, 1 VPS multi-apps
- **Dokploy** — open source, 5min setup
- **Easypanel** — UI amigable non-tech
- **Plain compose** — máximo control, ideal VPS único

### 2. Dockerfile multi-stage

Template Python:
```dockerfile
# Build stage
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user --no-cache-dir -r requirements.txt

# Runtime stage
FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY . .

ENV PATH=/root/.local/bin:$PATH
ENV PYTHONUNBUFFERED=1

# Non-root user
RUN useradd -m -u 1000 app && chown -R app:app /app
USER app

HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:8000/health || exit 1

EXPOSE 8000
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

### 3. docker-compose.yml

Template básico:
```yaml
version: '3.9'
services:
  app:
    build: .
    restart: unless-stopped
    ports:
      - "127.0.0.1:8000:8000"    # bind localhost, nunca 0.0.0.0
    env_file:
      - .env
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/health"]
      interval: 30s
      timeout: 3s
      retries: 3
    deploy:
      resources:
        limits:
          cpus: '2'
          memory: 1G
    logging:
      driver: json-file
      options:
        max-size: 10m
        max-file: 3
```

### 4. `.dockerignore`
```
.git
.env
node_modules
__pycache__
*.pyc
tests/
_docs/
```

### 5. DEPLOY.md

```markdown
# Deploy · <producto>

## Coolify (recomendado)

1. Añadir app en Coolify UI
2. Repo: <URL>
3. Build pack: Docker Compose
4. Env vars: copiar de `.env.example`
5. Domain: <subdomain>.<dominio>
6. Deploy

## Manual

```bash
docker compose up -d
docker compose logs -f app
```

## Health check
```bash
curl -f https://<dominio>/health
```

## Rollback
```bash
docker compose down
git checkout <previous-tag>
docker compose up -d --build
```

## Backup DB
Cron nightly, ver `_docs/backup.md`.
```

### 6. Nginx vhost (si no usas Coolify)

```nginx
server {
    listen 443 ssl http2;
    server_name <dominio>;

    ssl_certificate /etc/letsencrypt/live/<dominio>/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/<dominio>/privkey.pem;

    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload";
    add_header X-Frame-Options DENY;
    add_header X-Content-Type-Options nosniff;

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

### 7. Secrets management

- Nunca en Dockerfile · vía env_file
- Nunca en git · `.env` en `.gitignore`
- Rotar via `rotate.sh` (P0 Vektrun)

## Antipatrones
- No `:latest` en images · pin version + digest
- No user root · siempre `USER app`
- No expose 0.0.0.0 · siempre `127.0.0.1:port` + nginx delante
- No skip healthcheck · Docker no reinicia si no lo tiene
- No sin resource limits · un OOM tumba el host

## Ver también
- [[graduate]] · dockerize es parte de graduation
- [[project-vps-containerization]]
- [[plan-security-audit]]
