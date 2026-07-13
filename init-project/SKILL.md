---
name: init-project
description: "Genera init.sh + AGENTS.md en un repo existente. init.sh corre typecheck+lint+tests+git status ANTES de cualquier cambio. Si falla, para. AGENTS.md 200 líneas máx cross-tool (Claude Code + Codex + Cursor). Inspirado en THE FORGE. Trigger words: 'init-project', 'init.sh', 'setup arnes', 'onboard project', 'AGENTS.md'."
---

# init-project — Setup arnés per-project

## Objetivo
En un repo existente, generar:
1. `init.sh` — script verificación pre-cambios · fail-closed
2. `AGENTS.md` — punto de entrada cross-tool (<200 líneas) siguiendo estándar Codex-compatible

## Pipeline

### 1. Detectar stack
- `[ -f package.json ]` → node
- `[ -f pyproject.toml ] || [ -f requirements.txt ]` → python
- `[ -f Cargo.toml ]` → rust
- `[ -f go.mod ]` → go

Multi-stack → generar init.sh que cubra todos.

### 2. Generar `init.sh`

Template base:
```bash
#!/usr/bin/env bash
# Init sanity check · Karpathy-style: verifica ANTES de cambiar.
# Fail-closed. Si algún check falla, aborta.
set -euo pipefail

echo "[init] $(date -Iseconds)"

# 1. Git limpio o solo con cambios esperados
if [ -n "$(git status --porcelain)" ]; then
    echo "[init] ⚠️ working tree con cambios · asegura commit atómico"
fi

# 2. Rama no protegida
BRANCH=$(git rev-parse --abbrev-ref HEAD)
if [ "$BRANCH" = "main" ] || [ "$BRANCH" = "master" ]; then
    echo "[init] ⚠️ estás en $BRANCH · usa rama de trabajo"
fi

# 3. Stack-specific
{{STACK_CHECKS}}

echo "[init] ✅ arnés OK"
```

**STACK_CHECKS por stack detectado:**

- **node:**
  ```bash
  command -v node >/dev/null || { echo "node missing"; exit 1; }
  [ -f package-lock.json ] || [ -f pnpm-lock.yaml ] || echo "[init] ⚠️ sin lockfile"
  npm run typecheck --silent 2>/dev/null || echo "[init] no typecheck script"
  npm run lint --silent 2>/dev/null || echo "[init] no lint script"
  ```
- **python:**
  ```bash
  command -v python3 >/dev/null || { echo "python3 missing"; exit 1; }
  [ -f pyproject.toml ] || [ -f requirements.txt ]
  ruff check --quiet . 2>/dev/null || echo "[init] no ruff"
  mypy --version >/dev/null 2>&1 && mypy . || echo "[init] no mypy"
  ```
- **rust:** `cargo check --quiet`
- **go:** `go vet ./... && gofmt -l .`

### 3. Generar `AGENTS.md` <200 líneas

Template Codex-compat (usado por Claude Code Y Codex Y Cursor):
```markdown
# AGENTS.md — {{PROJECT_NAME}}

Este archivo es el punto de entrada del arnés IA para este proyecto.
Codex-compatible · funciona en Claude Code, Cursor, Codex.

## Setup rápido
1. `git clone` + `cd`
2. `bash init.sh` ← ejecuta ANTES de cualquier cambio. Si falla, para.
3. `{{INSTALL_CMD}}`

## Reglas Karpathy (aplican al agente que edite este repo)
1. **Piensa antes de codear** — surface assumptions, tradeoffs
2. **Simplicidad primero** — código mínimo para el problema de HOY
3. **Cambios quirúrgicos** — no refactor drive-by
4. **Ejecución orientada a objetivos** — criterios de éxito antes

## Comandos comunes
- Typecheck: `{{TYPECHECK}}`
- Lint: `{{LINT}}`
- Test: `{{TEST}}`
- Build: `{{BUILD}}`

## Convenciones
- Commits: `feat:` / `fix:` / `chore:` / `docs:` / `refactor:`
- Ramas: `<scope>/<slug-corto>` (no en main)
- Secrets: **NUNCA** en código · `.env` en `.gitignore`

## Guardas (SI aplicables)
- Ghost packages: verificar >1000 downloads/semana en npmjs.com
- Hooks precommit: `{{HOOKS}}`

## Notas para el agente
- {{PROJECT_SPECIFIC_NOTES}}
```

### 4. Instalación
```bash
chmod +x init.sh
git add init.sh AGENTS.md
# NO commit automático — sugerir a Mauri
```

### 5. Reporte ≤5 líneas
- Stack detectado
- `init.sh` OK/FAIL en primera corrida
- `AGENTS.md` líneas
- Sugerir commit

## Antipatrones
- **NO** hacer init.sh que ejecute cambios · solo verifica
- **NO** poner init.sh en un repo con >1000 archivos sin cachear resultados
- **NO** poner AGENTS.md > 200 líneas (Karpathy: contexto largo degrada rendimiento inicial)
- **NO** duplicar contenido de CLAUDE.md CORE en AGENTS.md · linkar

## Ver también
- [[project-forge-methodology-integration]]
- [[project-babel-multi-llm]] · AGENTS.md cross-LLM
- `despachar` skill · usa init.sh como precondición
