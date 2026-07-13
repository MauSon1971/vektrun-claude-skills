---
name: plan
description: "Orquestador Blueprint · corre los 10 subagents secuencialmente (BMC → PRD → tech-specs → UX → user-stories → UI → case-log → pre-mortem → security-audit → master-blueprint). Output: master-blueprint.md entregable + registro Bridge. Inspirado en /plan de THE FORGE. Trigger words: 'plan', '/plan', 'generar blueprint', 'plan completo', 'blueprint proyecto'."
---

# plan — Orquestador Blueprint 10 skills

## Objetivo
Generar Master Blueprint completo de un producto/proyecto invocando los 10 subagents en cadena. Cada uno produce un `.md` en `_TEMP/plan_<slug>/`. El último (`plan-master-blueprint`) consolida todo en el entregable final.

## Precondición
- Pitch inicial del producto claro (mínimo 1 párrafo)
- Ideal: correr `/crisol` antes · si score < 6, abortar plan
- Bridge accesible

## Pipeline (secuencial, fail-fast)

### 1. Prepare workspace
- Crear `_TEMP/plan_<slug>/` (donde `<slug>` = kebab-case del producto)
- Guardar pitch inicial en `_TEMP/plan_<slug>/00-pitch.md`
- Emitir evento Bridge `plan.started` con `project_slug`

### 2. Invocar subagents en orden (usar Agent tool con subagent_type específico)

Orden estricto (algunas paralelizables · marcadas ⇉):

```
1. plan-bmc                  (input: pitch)                 → bmc.md
2. plan-prd                  (input: bmc)                   → prd.md
3. plan-ux-research     ⇉    (input: prd)                   → ux-research.md
4. plan-tech-specs      ⇉    (input: prd)                   → tech-specs.md
5. plan-user-stories         (input: prd + ux-research)     → user-stories.md
6. plan-ui-design            (input: user-stories + ux)     → ui-design.md
7. plan-case-log             (input: TODOS anteriores)      → case-log.md
8. plan-security-audit  ⇉    (input: tech-specs+case-log)   → security-audit.md
9. plan-pre-mortem      ⇉    (input: TODOS)                 → pre-mortem.md
10. plan-master-blueprint    (input: los 9)                 → master-blueprint.md
```

**Paralelización:** steps 3+4 en paralelo · steps 8+9 en paralelo. Resto secuencial.

Usar `Agent` tool con multiple tool calls en el mismo mensaje para paralelización.

### 3. Verificación intermedia (fail-fast)

Tras cada subagent:
- Verificar output existe y no es dummy
- Si `plan-pre-mortem` verdict = NO-GO → **abortar** · emitir Bridge event + reportar a Mauri
- Si `plan-security-audit` tiene > 3 HIGH gaps → pausar + emitir decisión Bridge

### 4. Master Blueprint final

`plan-master-blueprint` consolida los 9 outputs. Copiar output a:
- `_TEMP/plan_<slug>/master-blueprint.md` (workspace)
- `V0_MSN/_MD/CORP/<entidad>/DECISIONS/blueprint_YYMMDD_<slug>.md` (brain permanente)

### 5. Bridge sync
```python
bw.upsert_project(
    slug=slug,
    name=<producto>,
    status="planning-f0",
    health="green" if verdict=="GO" else "yellow",
    sprint="Blueprint DONE · pending Mauri approve /build",
    next_milestone="Aprobar Blueprint · arrancar /build (Yunque manual o Forja paralelo)",
    summary=<executive summary compacto>,
)
bw.log_event(kind="plan.completed", payload={"project_slug": slug, "verdict": verdict})
bw.propose_decision(
    slug=f"plan-{slug}-approve",
    topic=f"Blueprint {slug} listo · aprobar arrancar /build?",
    options=[
        {"key": "build-yunque", "label": "Sí · /build-yunque (manual fase a fase)"},
        {"key": "build-forja", "label": "Sí · /build-forja (N agents paralelos)"},
        {"key": "pivot", "label": "Pivote · replantear X sección"},
        {"key": "no-go", "label": "No arrancar · archivar"},
    ],
    recommendation="build-yunque para primeros proyectos · Forja cuando el equipo domina el flow",
    project_slug=slug,
)
```

### 6. Reporte final ≤10 líneas
- Duración total (típico 30-45min con paralelización)
- Verdict pre-mortem
- Score security audit
- Ruta master-blueprint.md
- Slug decisión Bridge para voto
- Coste LLM total (via cost_meter)

## Antipatrones
- **NUNCA arrancar `/plan` sin `/crisol` previo** salvo instrucción explícita Mauri
- **NUNCA saltar plan-security-audit** para "acelerar"
- **NO invocar los 10 subagents en el mismo Agent call** · perdería el fail-fast
- **NO editar outputs intermedios manualmente** · reroll el subagent si output es malo
- **NO ejecutar código** · esto es planificación · el código viene en `/build-*`

## Notas técnicas
- **Coste estimado LLM:** 30-50k tokens output total (Router chain absorbe · $0 Groq/Cerebras/Gemini · <$0.05 DeepSeek fallback)
- **Duración wall clock:** 30-45min con paralelización · 45-60min secuencial puro
- **Idempotencia:** re-run sobre mismo slug regenera todo (overwrite `_TEMP/plan_<slug>/`)

## Ver también
- [[crisol]] · valida idea ANTES
- [[plan-bmc]] ... [[plan-master-blueprint]] · los 10 subagents
- [[despachar]] · corre al final de sesiones `/build`
- [[project-forge-methodology-integration]] · fuente
