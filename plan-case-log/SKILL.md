---
name: plan-case-log
description: "Subagent · Case log — registro de casos de uso end-to-end con datos de ejemplo. Prueba mental el spec completo. Output: case-log.md. Trigger words: 'case log', 'casos uso', 'plan-case-log', 'walkthrough'."
---

# plan-case-log — Case Log

## Objetivo
Ejercitar el spec completo con 3-5 casos de uso end-to-end. Detecta huecos ANTES de codear. Output: `_TEMP/plan_<slug>/case-log.md`.

## Input requerido
- Todos los outputs previos: `bmc.md`, `prd.md`, `tech-specs.md`, `ux-research.md`, `user-stories.md`, `ui-design.md`

## Estructura por caso

```
Caso <N>: <título describible en 1 línea>

Persona: <de PRD>
Trigger: <qué inicia el journey>
Datos de entrada (concretos):
  - user: {email, role, ...}
  - inputs: {...}

Journey paso a paso (7-15 pasos):
  1. [UI] Usuario clickea "X" en pantalla /path
  2. [API] POST /api/v1/... con body {...}
  3. [DB] INSERT users (...) SELECT id -> ...
  4. [LLM] Router call model=fast con prompt "..."
  5. [UI] Response con toast "success"
  ...

Datos de salida (esperados):
  - db state: <cambios>
  - user sees: <estado UI final>

Edge cases probados:
  - [ ] API 500 → user ve mensaje amigable
  - [ ] Timeout LLM 30s → fallback provider
  - [ ] User no autenticado → 401 → redirect /login
  - [ ] Rate limit exceeded → 429 + retry-after
```

## 3-5 casos recomendados

1. **Happy path principal** (goal principal PRD)
2. **Edge case: usuario nuevo primera vez** (activación)
3. **Edge case: error crítico** (LLM cae, DB timeout, etc)
4. **Caso admin/power user** (features avanzadas)
5. **Caso comercial** (billing, upgrade, cancelación)

## Verificación

Al final de cada caso, checklist:
- [ ] Todos los pasos tienen endpoint definido en tech-specs
- [ ] Todos los datos DB tienen columna en schema
- [ ] Todas las pantallas tienen wireframe en ui-design
- [ ] Todas las historias tocadas están en user-stories

Si algún check falla → **actualizar el spec anterior**, no seguir.

## Output

`_TEMP/plan_<slug>/case-log.md` con 3-5 casos completos.

## Antipatrones
- Casos vagos ("usuario hace login") · datos concretos siempre
- Casos que asumen features fuera de MVP · sólo cubrir Must
- No probar edge cases · el caso feliz siempre funciona · el edge revela huecos

## Ver también
- [[plan-pre-mortem]] · valida qué puede fallar en producción
- [[plan-master-blueprint]] · integra todo
