---
name: plan-ux-research
description: "Subagent · Research UX rápido: usuarios objetivo, jobs-to-be-done, competitive analysis, insights accionables. Output: ux-research.md. Trigger words: 'UX research', 'user research', 'jobs to be done', 'plan-ux-research'."
---

# plan-ux-research — UX Research

## Objetivo
Consolidar research de usuarios y competencia para informar el UI Design. Output: `_TEMP/plan_<slug>/ux-research.md`.

## Input requerido
- `prd.md` (personas + user journeys)
- Notas Mauri sobre usuarios reales conocidos

## Estructura

### 1. Jobs-To-Be-Done (JTBD)
Por segmento:
- **Cuando** [situación]
- **Quiero** [motivación]
- **Para** [outcome deseado]

3-5 JTBD principales. Cada uno con evidence (citas, datos, contexto observado).

### 2. Competitive Landscape
Top-5 alternativas (directas + indirectas):
| Competitor | Pricing | Foco | Gap que nosotros llenamos |
|---|---|---|---|

### 3. Insights accionables (5-10)
- Insight (afirmación evidencia-based)
- Implicación diseño (qué cambia el UI)
- Prioridad (high/med/low)

### 4. Pain points priorizados
Tabla: pain · frecuencia · severidad · workaround actual · nuestra solución

### 5. Wireframe assumptions
Assumptions que el UI Design debe respetar:
- Device primary (mobile/desktop/both)
- Attention span (< 3s / < 30s / focused work)
- Trust level requerido (financial → alto · casual → medio)

## Output

`_TEMP/plan_<slug>/ux-research.md`.

## Fuentes recomendadas
- Reviews en G2/Capterra/Product Hunt de competidores
- Foros Reddit/HN del dominio
- Feedback de usuarios conocidos (si Mauri tiene)
- Docs de APIs de competidores (revelan flujos)

## Antipatrones
- No inventar personas si no hay evidence · marcar "assumption" explícitamente
- No confundir features con JTBD (JTBD es outcome, feature es cómo)
- No hacer research de 20 competidores · foco en top-5 relevantes

## Ver también
- [[plan-prd]] · input
- [[plan-user-stories]] · siguiente
- [[plan-ui-design]]
