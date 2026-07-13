---
name: avivar
description: "Retoma una sesión inactiva rápidamente. Combina session-open + forge-check + Bridge attention. Ideal después de gap (>1 día sin trabajar en el proyecto). Trigger words: 'avivar', 'reanudar', 'wake up', 'retomar tras gap', 'volver al proyecto'."
---

# avivar — Reanudación rápida tras gap

## Objetivo
Reactivar el flow después de un gap prolongado. Más rápido que `/session-open` completo · asume que ya trabajaste en el proyecto antes.

## Precondición
- `_SESION_ACTIVA.md` existe
- Al menos 1 sesión previa registrada en memory

## Pipeline (5 pasos · <3min total)

### 1. Cargar contexto mínimo
- Leer `_SESION_ACTIVA.md`
- Leer último event Bridge kind=session.close
- NO cargar MEMORY.md completa (asume ya cacheada)

### 2. Diff temporal
- Cuánto tiempo pasó desde última sesión?
- Bridge events durante el gap (filtrar milestones críticos)
- Preguntas pendientes NEURUS (via harness-mcp `get_bridge_decisions status=pending`)

### 3. Estado técnico
- Timers OK? (via `get_agent_status`)
- Cualquier proyecto ⚠️ yellow o 🔴 red? (via `get_bridge_projects status=blocked`)

### 4. Reporte compacto (≤ 10 líneas)

```
🕐 Gap: <X días/horas>
📍 Última tarea: <de _SESION_ACTIVA>
📊 Estado: <N green> · <M yellow> · <K red>
🔔 Pendientes NEURUS: <N preguntas Bridge>
🎯 Próximo paso: <de _SESION_ACTIVA "próximo paso al arrancar">

⚠️ Alertas gap:
  - <si cost_meter spike anómalo>
  - <si timer falló consecutivamente>
  - <si Anthropic budget cambio>

▶️ ¿Continúo con <próximo paso>?
```

### 5. Aguardar confirmación
- Si Mauri dice "sí" → arrancar próximo paso
- Si redirige a otra tarea → session-open completo (más contexto)

## Diferencia vs session-open

| Aspecto | avivar | session-open |
|---|---|---|
| Contexto | Cacheado + delta | Full reload |
| Duración | < 3min | 5-10min |
| Uso | Gap corto (< 1sem) | Gap largo o nuevo tema |
| Costo tokens | Bajo | Medio-alto |

## Antipatrones
- No usar avivar si cambió el proyecto (usar session-open)
- No skip forge-check si gap > 3 días · algo pudo romper
- No asumir memory cacheada si session anterior fue compactada

## Ver también
- [[session-open]] · full reload
- [[forge-check]] · si algo huele mal
- [[onboarding]] · primera vez
