---
name: plan-tech-specs
description: "Subagent · Genera Technical Specification desde PRD. Stack, arquitectura, APIs, schema DB, dependencias, decisiones ADR. Alineado con no-vendor-lockin P0. Trigger words: 'tech specs', 'technical spec', 'plan-tech-specs', 'arquitectura tecnica'."
---

# plan-tech-specs — Technical Specification

## Objetivo
Producir spec técnica que un dev senior pueda implementar sin re-preguntar. Output: `_TEMP/plan_<slug>/tech-specs.md`.

## Input requerido
- `prd.md` del `plan-prd` (features + user journeys)
- Constraints Vektrun: **P0 no-vendor-lockin** · **P0 anti-censura** · files-first cuando posible

## Estructura

### 1. Stack (alineado con [[feedback-no-vendor-lockin-p0]])
- **Backend:** FastAPI Python (default) · Node solo si SDK crítico solo existe en JS
- **Frontend:** SvelteKit (Vektrun standard) · React solo si librería crítica
- **DB:** PostgreSQL bare-metal · SQLite si single-user + files-first
- **LLM:** LLM Router `agents/llm_router.py` (Groq/DeepSeek/Cerebras/Gemini) · NUNCA Anthropic directo
- **Storage:** filesystem con estructura documentada · S3 solo si multi-tenant multi-region
- **Auth:** Keycloak self-hosted · nunca Auth0/Firebase managed
- **Observability:** Grafana + Prometheus + Jaeger (VKF Guard stack) · nunca Datadog

Justificar cualquier desviación con **why**.

### 2. Arquitectura de alto nivel
Diagrama ASCII/Mermaid:
- Componentes principales
- Data flow
- External deps
- Trust boundaries (importante para SECURITUS review)

### 3. API contract
Por endpoint:
- Método + path
- Request schema (JSON con types)
- Response schema
- Auth requirement (Bearer? Keycloak scope?)
- Rate limit
- Error codes

### 4. Schema DB
- Tabla + columnas + tipos + FKs + índices
- RLS policies si multi-tenant
- Migrations file layout

### 5. Dependencias externas
Por cada:
- Nombre + versión + license
- Weekly downloads (ghost package check aplicará)
- Alternativas evaluadas
- Vendor lock-in risk (LOW/MEDIUM/HIGH)

### 6. Decisiones ADR (Architecture Decision Records)
Top-5 decisiones no obvias. Formato: **Contexto · Decisión · Consecuencias · Alternativas rechazadas**

### 7. Deploy & Ops
- Runtime (systemd bare-metal · docker compose · k8s solo si multi-tenant enterprise)
- Backup strategy
- Rollback plan
- Monitoring metrics

## Output

`_TEMP/plan_<slug>/tech-specs.md` con secciones 1-7.

## Reglas
- Cualquier vendor lock-in → red flag + justificación explícita
- Todo secret NUNCA en NEXT_PUBLIC_/hardcoded/logs
- APIs con schema (OpenAPI donde aplique)

## Antipatrones
- No copiar stack de "moda" sin justificar (Next.js/Vercel/Supabase default si no hay razón)
- No inventar arquitectura microservicios sin escala real
- No omitir el runtime deploy · define desde el spec

## Ver también
- [[feedback-no-vendor-lockin-p0]]
- [[plan-security-audit]] · valida seguridad de este spec
- [[plan-master-blueprint]]
