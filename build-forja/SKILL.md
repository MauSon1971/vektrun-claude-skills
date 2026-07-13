---
name: build-forja
description: "Modo BUILD PARALELO · lanza N Agent tool calls simultáneos, cada uno implementa una versión del Blueprint. Mauri elige la mejor + merge cherry-pick. Requiere Blueprint sin ambigüedades. Inspirado en /build Forja de THE FORGE. Trigger words: 'build forja', 'forja', 'build parallel', 'N agents paralelos'."
---

# build-forja — Build paralelo N versiones

## Objetivo
Lanzar N agentes en paralelo (default 3), cada uno implementa el Blueprint completo en una carpeta separada. Mauri revisa las N versiones y hace cherry-pick de los mejores elementos para la versión final.

## Precondición
- **Blueprint SIN ambigüedades** (verificado)
- `plan-security-audit.md` sin HIGH gaps
- Repo git con rama por versión (`forja/v1`, `forja/v2`, `forja/v3`)
- Recursos LLM suficientes (verificar `cost_report` reciente)

## Pipeline

### 1. Setup
- N = 3 default (ajustable 2-5)
- Crear ramas `forja/v1..vN` desde branch base
- Preparar workspace por versión: `_TEMP/forja_<slug>/v<N>/`
- Bridge event `build.forja_started` con `versions=N`

### 2. Lanzar N Agent tool calls en PARALELO

**Un solo mensaje con N Agent tool uses:**

```
Agent(v1): subagent_type=general-purpose, prompt=<blueprint + "implementa versión 1 en rama forja/v1">
Agent(v2): subagent_type=general-purpose, prompt=<blueprint + "implementa versión 2 en rama forja/v2, prioriza simplicidad">
Agent(v3): subagent_type=general-purpose, prompt=<blueprint + "implementa versión 3 en rama forja/v3, prioriza performance">
```

Diferenciar cada agente con **hint estilístico**:
- v1: implementación default (siguiendo Blueprint literal)
- v2: prioriza simplicidad/legibilidad (menos deps, menos abstracciones)
- v3: prioriza performance (más deps si aportan, más cache, más async)

Cada agente:
- Corre `init.sh` en su workspace
- Implementa TODAS las user stories Must del Blueprint
- Commit atómicos por sub-tarea
- Corre tests + reporta stats
- NO push automático · Mauri elige

### 3. Cherry-pick session con Mauri

Cuando los N agentes terminan (típico 15-30min por versión):
- Reporte comparativo:
  ```
  Version | Commits | LOC | Tests | Perf | Notas
  --------|---------|-----|-------|------|------
  v1      | 12      | 850 | 45/45 | 250ms | default
  v2      | 8       | 620 | 44/45 | 320ms | simplicidad · 1 test edge
  v3      | 15      | 980 | 45/45 | 180ms | perf · más deps
  ```
- Screenshots comparativas si UI
- Diff pairwise entre versiones

Mauri elige:
- **Una versión completa** → merge esa rama a main + eliminar otras
- **Cherry-pick por feature** → NEURUS orquesta merge selectivo
- **Ninguna** → rerun con hints ajustados o cambiar a Yunque

### 4. Review + polish
Post cherry-pick:
- Correr skill `critique` sobre UI final
- Correr skill `polish` pase visual
- Correr skill `web-audit` sobre deploy preview
- Correr skill `despachar` con push + PR

### 5. Bridge sync
- Event `build.forja_completed` con `chosen_version=v<N>` o `cherry_picked=[list]`
- Upsert project status=`shipped-mvp` health=green

## Ventaja/desventaja Forja

**Ventaja:**
- MVP en 1 día vs 3 (paralelización)
- Diversidad de approaches valida decisiones spec
- Detecta ambigüedades del Blueprint (si versiones divergen mucho, spec tenía hueco)

**Desventaja:**
- 3x coste tokens (aunque Router Groq gratis mitiga)
- Cherry-pick session requiere criterio experto (Mauri >30min review)
- Setup + limpieza de N ramas
- No apto para primeros proyectos con el flow (usar Yunque)

## Umbral de recursos

Verificar antes de lanzar:
- `cost_report(days=1)` — si gasto último día > $5 → alerta, quizás esperar
- Disk root <90% (batch temp files acumulan)
- No hay job crítico corriendo (batch-vibe, backups)

## Antipatrones
- **NO N > 5** · marginal utility cae rápido, coste sube linear
- **NO lanzar Forja sin Blueprint estable** · N versiones = N interpretaciones de un spec ambiguo = caos
- **NO cherry-pick apresurado** · fácil introducir bugs de merge mal hecho
- **NO usar Forja para bug fixes** · Yunque siempre para hotfixes

## Ver también
- [[plan]] · Blueprint que consume Forja
- [[build-yunque]] · modo manual alternativo
- [[despachar]] · ship final
- [[project-forge-methodology-integration]]
