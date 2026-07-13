---
name: security-scan
description: "Pre-commit security scan sobre un repo: detecta AWS keys, JWT tokens, Stripe secrets, passwords en texto claro, dangerouslySetInnerHTML (React XSS), CORS * en producción, y otros patrones peligrosos. El hook fail-open de THE FORGE integrado como skill invocable + git pre-commit template. Trigger words: 'security-scan', 'scan secrets', 'check aws jwt', 'pre-commit security', 'detectar secretos codigo'."
---

# security-scan — Pre-commit security scan de repositorio

## Objetivo
Detectar patrones peligrosos ANTES de commit/push: secrets hardcoded, XSS vectors, CORS misconfig, weak crypto. Reemplaza los "7 hooks fail-open" de THE FORGE con nuestra versión fail-closed en `pre_bash_secret_guard.py` + este scan explícito repo-wide.

## Patrones detectados (10 categorías)

### 1. AWS credentials
- Access Key ID: `AKIA[0-9A-Z]{16}`
- Secret Key context: `AWS_SECRET_ACCESS_KEY\s*=\s*['"][^'"]{40}['"]`

### 2. JWT tokens
- Format `eyJ[A-Za-z0-9_-]+\.eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+`

### 3. API keys comunes
- Stripe: `sk_(live|test)_[a-zA-Z0-9]{24,}`
- Anthropic: `sk-ant-api03-[A-Za-z0-9_-]{60,}`
- OpenAI: `sk-proj-[A-Za-z0-9_-]{40,}` / `sk-[A-Za-z0-9]{48}`
- GitHub: `ghp_[A-Za-z0-9]{36}` / `github_pat_[A-Za-z0-9_]{80,}`
- Google: `AIza[A-Za-z0-9_-]{30,}` / `GOCSPX-[A-Za-z0-9_-]{15,}`
- Slack: `xox[baprs]-[A-Za-z0-9-]{10,}`

### 4. Passwords en texto claro
- Regex ambigua pero útil: `password\s*=\s*['"][^'"]{4,}['"]` fuera de tests

### 5. React XSS
- `dangerouslySetInnerHTML` sin sanitize
- `document.write(` con input variable
- `eval(` general

### 6. CORS misconfiguration
- `Access-Control-Allow-Origin.*\*` en producción
- `cors\(\)` sin config restrictiva

### 7. SQL injection vectors
- String concat en queries: `f"SELECT.*{.*}"` / template literals con var en SQL
- `execute\(` con user input

### 8. Weak crypto
- MD5/SHA1 usados para passwords
- `Math.random()` para tokens seguros
- HTTP en lugar de HTTPS en URLs producción

### 9. Path traversal
- `open\(.*request\.` / `open\(.*req\.body\.`
- `path\.join.*req\.`

### 10. Debug leftover
- `console.log(` con `password`/`token`/`secret`
- `print(.*password` en Python
- `console.log(process.env)` (dump completo)

## Pipeline

### 1. Auto-detectar files a scanear
- `.py` / `.js` / `.ts` / `.tsx` / `.jsx` / `.go` / `.rs` / `.java` / `.rb`
- Configs: `.env*` (WARN si presente en git tracked), `.yaml`, `.yml`, `.json`
- Ignore: `node_modules/`, `.git/`, `venv/`, `dist/`, `build/`, `.next/`

### 2. Ripgrep con los 10 patterns
Correr `rg -n --type-add` para cada pattern · agregar match a report.

### 3. Report categorizado
Por match:
- **CRITICAL:** secrets reales (patterns 1-4)
- **HIGH:** XSS/CORS (5-6)
- **MEDIUM:** SQL/crypto (7-8)
- **LOW:** debug leftover (9-10)

### 4. Verdict
- **PASS:** 0 findings → OK commit
- **WARN:** solo LOW/MEDIUM → alertar Mauri
- **FAIL:** CRITICAL o HIGH → **abortar commit** (o alertar si standalone scan)

## Install como git hook

Auto-install en repo:
```bash
cat > .git/hooks/pre-commit <<'EOF'
#!/usr/bin/env bash
# Vektrun security-scan pre-commit hook · fail-closed
python3 -m security_scan --repo . --exit-on CRITICAL,HIGH
EOF
chmod +x .git/hooks/pre-commit
```

O global con `git config --global core.hooksPath`.

## Output

Archivo `_TEMP/security-scan_YYMMDD.md`:
```markdown
# Security Scan · <repo> · <fecha>

## Verdict: PASS | WARN | FAIL

## Summary
- CRITICAL: 0
- HIGH: 2
- MEDIUM: 5
- LOW: 12

## Findings

### CRITICAL

### HIGH
- `src/api/handler.js:34` · CORS wildcard en producción
- `src/render.jsx:128` · dangerouslySetInnerHTML sin sanitize

### MEDIUM
- ...

## Recomendaciones
1. Fix HIGH antes de push
2. Considerar remediar MEDIUM en siguiente sprint
```

## Diferencia vs Forge original

**Forge (fail-open):** el hook aprueba si tiene bug. Foco DX.
**Vektrun (fail-closed):** si el scan revienta, bloquea. Foco seguridad.

Justificado por [[feedback-neurus-caracter-critico]] + política fail-open vs fail-closed en `_extensions/_SEGURIDAD_DETAIL.md`.

## Complementa

Este skill complementa (no reemplaza):
- `pre_bash_secret_guard.py` (hook Claude Code · bloquea comandos)
- `securitus_brain_guard.py` (hook · integridad brain)
- `plan-security-audit` (skill · 40 items OWASP)
- `web-audit` (skill · headers HTTP + Lighthouse)

## Antipatrones
- No skip con `--no-verify` sin autorización P0 Mauri
- No suprimir findings con `# noqa` sin justificación en comentario
- No confiar solo en este scan · complementar con `plan-security-audit` real

## Ver también
- [[project-forge-methodology-integration]] · fuente conceptual
- [[plan-security-audit]] · audit más profundo del plan
- [[despachar]] · integra security-scan en pipeline
- [[project_vigil]] SECURITUS
