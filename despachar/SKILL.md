---
name: despachar
description: "Pipeline pre-ship secuencial para código: typecheck → lint → build → review LLM → commit atómico → push → PR. Corre al final de cada sesión de desarrollo antes de subir cambios. Fail-fast en cualquier etapa. Inspirado en /despachar de THE FORGE (Benjamin Cordero). Trigger words: 'despachar', 'ship it', 'sube esto', 'lanzar', 'deploy this', 'final ship', 'cierra y sube', 'listo para push'."
---

# despachar — Pipeline pre-ship trazable

## Objetivo
Correr checks completos antes de push · commit atómico con mensaje semver · push a rama actual · crear PR si aplica. **Fail-fast**: si cualquier etapa falla, detiene y reporta.

## Precondición
- Estás en un repo git (`git rev-parse --show-toplevel` != error)
- Hay cambios pending (staged o unstaged)
- El repo tiene remote `origin` configurado
- Rama actual NO es `main` o `master` (o Mauri confirma explícitamente push a main)

## Pipeline (fail-fast)

### 1. Detectar stack
```bash
[ -f package.json ] && STACK=node
[ -f pyproject.toml ] || [ -f requirements.txt ] && STACK=python
[ -f Cargo.toml ] && STACK=rust
[ -f go.mod ] && STACK=go
```

Si multiple stacks, priorizar el que tenga cambios `git diff --name-only`.

### 2. Typecheck (bloqueante)
- **Node/TS:** `npx tsc --noEmit` o `pnpm typecheck` si existe script
- **Python:** `mypy .` si mypy configurado, sino skip con warning
- **Rust:** `cargo check`
- **Go:** `go vet ./...`

Si falla → detener, reportar error concreto, NO commitear.

### 3. Lint (bloqueante)
- **Node:** `npm run lint` o `eslint .`
- **Python:** `ruff check .` o `flake8`
- **Rust:** `cargo clippy -- -D warnings`
- **Go:** `golangci-lint run`

Si falla → detener.

### 4. Build (bloqueante)
- **Node:** `npm run build` si existe script (skip para libs)
- **Python:** `python -m build` si `pyproject.toml`; skip si app-only
- **Rust:** `cargo build --release`
- **Go:** `go build ./...`

### 5. Tests (bloqueante SI existen)
- Detectar tests: `pytest`, `jest`, `vitest`, `cargo test`, `go test ./...`
- Si carpeta `tests/` existe pero no config, warning + skip

### 6. Review LLM local (soft)
Delegar a subagent con prompt:
```
Revisa el diff `git diff --cached` (o `git diff` si no hay staged).
Detecta:
- Console.log/print debug olvidados
- TODO/FIXME sin ticket
- Comentarios en commented-out code
- Secrets accidentales (patterns comunes)
- Reglas Karpathy violadas (refactors drive-by, abstracciones prematuras)
Responde JSON: {issues: [{severity, file, line, message}], recommendation: continue|abort}
```

Si recommendation=abort → mostrar issues a Mauri y esperar confirmación explícita.

### 7. Commit atómico
- Añadir archivos con `git add <specific paths>` (NUNCA `git add -A`)
- Determinar tipo commit por diff:
  - Nuevos features → `feat:`
  - Bugs → `fix:`
  - Solo docs → `docs:`
  - Sin cambio comportamiento → `refactor:`
  - Solo tests → `test:`
- Mensaje formato:
  ```
  <tipo>(<scope>): <descripción imperativo ≤70 chars>

  <body opcional · WHY, no WHAT>

  Co-Authored-By: Claude Opus 4.7 (1M context) <noreply@anthropic.com>
  ```
- **NUNCA `--amend`** (política P0 CLAUDE.md)
- **NUNCA `--no-verify`** (política P0)

### 8. Push a remote
```bash
git push origin $(git rev-parse --abbrev-ref HEAD)
```

Si la rama no tiene upstream: `git push -u origin <rama>`.

**Warning explícito si rama es main/master.**

### 9. Crear PR (si aplica)
- Solo si rama != main/master
- Detectar plataforma: `gh` disponible → GitHub; sino skip
- Título = primera línea commit
- Body:
  ```markdown
  ## Summary
  <bullets de qué cambia>

  ## Test plan
  - [ ] Typecheck OK (ejecutado despachar)
  - [ ] Lint OK
  - [ ] Build OK
  - [ ] Tests OK (si aplica)

  🤖 Generated with [Claude Code](https://claude.com/claude-code)
  ```
- Retornar URL del PR

### 10. Reporte final ≤5 líneas
```
✅ despachar completado
  - Stack detectado: <stack>
  - Commit: <sha> "<msg>"
  - Push: <rama> → origin
  - PR: <url> (si aplica)
  - Duración: <s>
```

## Antipatrones
- **NUNCA `git add -A` o `git add .`** — puede meter `.env`, credentials, binarios. Usar rutas específicas.
- **NUNCA `git commit --amend`** salvo autorización explícita Mauri.
- **NUNCA `--no-verify`** para saltarse hooks pre-commit.
- **NUNCA push --force** a main/master · warning si detecta el flag.
- **NUNCA continuar** si typecheck/lint/build/tests fallan · NO sirve "arreglar mañana".
- **NUNCA commit sin revisar** el diff cached (`git diff --cached`).

## Casos especiales

### Repo sin remote
Reportar y detener. Preguntar si desean crear repo GitHub via `gh repo create`.

### Cambios en `.env` o secretos detectados
Abort inmediato + señalar el archivo. Nunca commit `.env`. Fix: `git reset HEAD .env` + añadir a `.gitignore`.

### Múltiples cambios no relacionados
Si diff cached mezcla features distintas, sugerir split commits antes de proceder.

### Rama detached HEAD
Abort · Mauri debe checkout una rama nombrada primero.

## Ver también
- [[feedback_actualiza_documenta_sube]] · Actualiza=memoria+harness+CLAUDE.md; Sube=push GitHub
- [[feedback-rama-produccion-p0]] · refactorización live va en rama paralela
- [[project-forge-methodology-integration]] · fuente inspiración /despachar
