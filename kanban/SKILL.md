---
name: kanban
description: "Genera tablero HTML kanban standalone con user stories del Blueprint en 4 columnas (Backlog · In Progress · Review · Done). Se regenera cuando se actualiza el Blueprint. Inspirado en /kanban de THE FORGE. Trigger words: 'kanban', 'tablero kanban', 'progress board', 'user stories board'."
---

# kanban — Tablero Kanban HTML

## Objetivo
Generar tablero HTML single-file con las user stories del Blueprint agrupadas en 4 columnas. Cliente/equipo lo abre en browser · útil para stand-ups y demos.

## Precondición
- `user-stories.md` del `plan-user-stories` disponible
- Estado por historia (backlog/in-progress/review/done) trackeable
- Ideal: git log analizado para inferir estado

## Fuentes de datos

### 1. `user-stories.md` del Blueprint (default)
Extraer todas las US-NNN con:
- ID
- Título
- Prioridad (Must/Should/Could/Won't)
- Effort (XS/S/M/L/XL)
- JTBD linked

### 2. Estado por historia (inferir o preguntar)

Métodos de inferencia:
- **Git log** mensajes commit `feat(US-NNN): ...` → estado por commits
  - Sin commits → Backlog
  - Commits en rama feature no mergeada → In Progress
  - PR abierto (via `gh pr list`) → Review
  - PR mergeado a main → Done
- **Preguntar Mauri** si git log ambiguo

## Layout HTML

```
+-------------------------------------------------------+
| Header: <Producto> · Kanban · <fecha> · <sprint>      |
+-------------------------------------------------------+
| Filters: [Prioridad] [Persona] [JTBD] [Search]        |
+--------+-------------+-------------+------------------+
| BACK   | IN PROGRESS | REVIEW      | DONE             |
| LOG    |             |             |                  |
| (N)    | (N)         | (N)         | (N)              |
|--------+-------------+-------------+------------------|
| Card   | Card        | Card        | Card             |
| Card   | Card        | Card        | Card             |
+--------+-------------+-------------+------------------+
| Footer: <total> stories · <done_pct>% complete        |
+-------------------------------------------------------+
```

## Card format

Cada card:
```
+------------------------+
| US-007 · S · Must      |  ← ID · Effort · Prioridad
| Login Google OAuth     |  ← Título
| Como usuario nuevo,    |  ← User story (2 líneas)
| quiero registrarme...  |
| ✅ 3/5 criterios        |  ← Progreso criterios aceptación
| 👤 mauri · 🏷️ [[JTBD-2]] |  ← Owner + JTBD link
+------------------------+
```

## Interactividad (client-side JS mínimo)

- Filtros: mostrar/ocultar cards por prioridad/persona
- Search: highlight cards con match
- Click card → modal con detalle completo (criterios + notas técnicas)
- NO drag-and-drop (requiere backend) · estático es OK

## Output

- `_TEMP/dashboards_<slug>/kanban.html`
- Copiar a `V0_MSN/_MD/CORP/<entidad>/DASHBOARDS/kanban_YYMMDD_<slug>.html`
- Bridge event `dashboard.kanban_generated`

## Regeneración automática

Cuando se actualiza `user-stories.md`:
- Re-invocar skill `/kanban <slug>` desde CLI o cron
- Timer systemd opcional (diario 06:00) para snapshot histórico

## Antipatrones
- **NO** confundir kanban con task manager · esto es snapshot · no interactivo real
- **NO** meter comentarios/threads en cards · demasiado peso HTML estático
- **NO** hardcodear estados · siempre inferir de git

## Ver también
- [[roi]] · financiero
- [[metas]] · OKRs
- [[plan-user-stories]] · fuente de datos
- Decisión Bridge `ledger-f6d` · V1 Ejecutivo + Operacional
