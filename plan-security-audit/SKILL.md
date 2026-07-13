---
name: plan-security-audit
description: "Subagent · Security audit del plan ANTES de codear. Checklist OWASP + secretos + AuthN/Z + data protection + supply chain. Alineado con SECURITUS. Output: security-audit.md. Trigger words: 'security audit', 'security review plan', 'plan-security-audit', 'auditoría seguridad'."
---

# plan-security-audit — Security Audit del plan

## Objetivo
Auditar el spec técnico ANTES de codear. Detecta problemas cuando corregirlos cuesta 1x, no 100x post-launch. Output: `_TEMP/plan_<slug>/security-audit.md`.

## Input requerido
- `tech-specs.md` (stack + APIs + schema)
- `case-log.md` (data flows reales)

## Checklist (5 bloques · 40 items)

### 1. Authentication & Authorization
- [ ] AuthN definido (Keycloak? Session? JWT?)
- [ ] AuthZ policy explícita (roles + resources)
- [ ] Multi-tenancy con RLS o schema por tenant?
- [ ] Session timeout definido
- [ ] Refresh token strategy
- [ ] Rate limit por endpoint sensible
- [ ] Anti-CSRF (SameSite? tokens?)
- [ ] Anti-brute force (progressive delay?)

### 2. Data protection
- [ ] Secrets en `.env` NO en código (SECURITUS ya guardia)
- [ ] `.env` en `.gitignore` verificado
- [ ] NEXT_PUBLIC_/exposed vars solo con datos públicos
- [ ] Cifrado en tránsito (HTTPS obligatorio) + certbot renewal
- [ ] Cifrado en reposo (DB) para PII/financial
- [ ] PII loggeado? → redacted
- [ ] Backup strategy incluye cifrado
- [ ] GDPR: derecho al olvido implementable?

### 3. Input validation
- [ ] Pydantic/Zod schemas en TODOS los endpoints
- [ ] SQL injection: solo prepared statements (nunca string concat)
- [ ] XSS: escape en render + CSP header
- [ ] Path traversal en file operations
- [ ] SSRF: no user-controlled URLs sin allowlist
- [ ] Deserialization safe (no pickle sin firma)
- [ ] File uploads: type check + size limit + antivirus scan
- [ ] JSON parsing con timeout + max depth

### 4. Supply chain
- [ ] Ghost packages check (>1000 dl/wk) — hook `pre_npm_install_guard.py`
- [ ] Package pinning (lockfiles committed)
- [ ] Deps audit (npm audit, pip-audit) en CI
- [ ] License compatibility (no GPL contamination si SaaS closed)
- [ ] Subresource integrity (SRI) para scripts externos
- [ ] CDN pinned versions
- [ ] Docker images pinned digest (no `:latest`)
- [ ] Container image scan (Trivy/Snyk)

### 5. Infra & Ops
- [ ] Systemd hardening (NoNewPrivileges, ProtectSystem, PrivateTmp)
- [ ] nginx: HSTS + X-Frame-Options + X-Content-Type-Options + CSP + Permissions-Policy
- [ ] Rate limit nginx (limit_req_zone)
- [ ] IP allowlist en admin/internal endpoints
- [ ] Logs sin secretos + rotation configurada
- [ ] Metrics endpoint protegido (no público)
- [ ] Health endpoint sin info sensible
- [ ] Backup restore probado (no solo backup!)

## Output

Por item: **OK / GAP / N/A** + acción concreta si GAP.

Archivo `security-audit.md` con:
```markdown
# Security Audit · <proyecto>

## Score global: <N> OK / <M> GAP / <K> N/A de 40

## GAPs críticos (HIGH severity)
- [item] Descripción · acción · owner · deadline

## GAPs moderados (MED)
...

## Recomendaciones proactivas
...

## Verdict
- **SEGURO PARA IMPLEMENTAR:** todos los HIGH resueltos
- **CONDICIONAL:** X HIGH pendientes · resolver antes de deploy
- **BLOQUEADO:** > 3 HIGH → replantear spec
```

## Reglas
- Cualquier item que toque secretos/auth/data → HIGH default
- Cualquier vendor no-Vektrun standard → verificar SLA/compliance
- Handoff a SECURITUS si Mauri lo pide o si detectas patrón sistémico

## Antipatrones
- No aprobar por "es MVP" · seguridad no es post-MVP
- No copiar OWASP top-10 sin adaptar al stack
- No omitir supply chain · dependency confusion attacks reales

## Ver también
- [[project_vigil]] SECURITUS · handoff si crítico
- [[project-security-gateway-architecture]]
- [[plan-master-blueprint]]
