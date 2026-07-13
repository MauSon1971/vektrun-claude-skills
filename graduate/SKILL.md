---
name: graduate
description: "Gradúa un MVP a SaaS production-ready. Añade: multi-tenancy, observability (Prometheus+Grafana+Jaeger), backups automáticos, staging environment, disaster recovery plan, security hardening, compliance baseline. Trigger words: 'graduate', 'production ready', 'graduar MVP', 'ir a producción'."
---

# graduate — MVP → SaaS production-ready

## Objetivo
Transformar un MVP funcional en un servicio con SLA/SLO real, observable, recuperable ante fallos.

## Precondición
- MVP con usuarios reales o test de carga completado
- Blueprint del `/plan` aprobado
- Ideal: post `/build-yunque` o `/build-forja`

## Checklist gradual (30 items · 5 bloques)

### Bloque 1 · Multi-tenancy
- [ ] Schema con `tenant_id` en tablas core
- [ ] RLS policies por tenant (Postgres)
- [ ] Auth con tenant scope claim
- [ ] Tests con 2+ tenants concurrentes
- [ ] Backup por tenant (posibilidad de export)

### Bloque 2 · Observability
- [ ] Prometheus scraping app metrics (`/metrics` endpoint)
- [ ] Grafana dashboards por service
- [ ] Jaeger tracing con OpenTelemetry
- [ ] Structured logs (JSON con trace_id)
- [ ] Alertas críticas → Slack/PagerDuty/Bridge event

### Bloque 3 · Backups & DR
- [ ] Postgres nightly dump → S3/backup remoto
- [ ] Test restore procedure (documented + tested)
- [ ] RPO/RTO documentados
- [ ] Backup cifrado en reposo
- [ ] Playbook DR en `_docs/RUNBOOK.md`

### Bloque 4 · Environments
- [ ] Staging separado de producción
- [ ] CI/CD promociona artifact idéntico (dev→staging→prod)
- [ ] Feature flags para gradual rollout
- [ ] Rollback < 5min tested
- [ ] Blue/green o canary si tráfico crítico

### Bloque 5 · Security & Compliance
- [ ] Security audit completo (`/plan-security-audit`)
- [ ] Dependency scanning en CI (`npm audit`, `pip-audit`)
- [ ] SBOM generado por release
- [ ] SSL/TLS pinning + HSTS preload
- [ ] Access logs con retención (12m típico compliance)
- [ ] GDPR/LOPD compliance checklist

## Pipeline

### 1. Assessment inicial
Correr `/plan-security-audit` + review de arquitectura actual

### 2. Gap analysis
Marcar cada item del checklist como OK/GAP/N-A

### 3. Priorizar
- CRÍTICO: bloqueos legales/seguridad (GDPR, secrets exposed)
- ALTO: sin observability = ceguera en incidente
- MEDIO: sin staging = riesgo deploys
- BAJO: nice-to-have

### 4. Implementar por bloques
- 1 sprint por bloque típicamente
- Cerrar con `despachar` + smoke tests

### 5. Runbook
Documentar `_docs/RUNBOOK.md`:
- Health check endpoints
- Common ops (restart, rollback, backup restore)
- Escalation ladder
- SLO targets

## Antipatrones
- No graduar sin usuarios reales · optimización prematura
- No multi-tenancy si no hay múltiples clientes concretos
- No sobre-invertir en observability antes de tener tráfico
- No skip DR test · backup no probado = no backup

## Ver también
- [[plan-security-audit]]
- [[project-security-gateway-architecture]] · stack observability Vektrun
- [[web-audit]]
- [[project-forge-methodology-integration]]
