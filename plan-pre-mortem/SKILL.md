---
name: plan-pre-mortem
description: "Subagent · Pre-mortem: imagina que el proyecto fracasa en 6 meses, escribe las razones. Detecta riesgos antes de invertir. Output: pre-mortem.md. Trigger words: 'pre-mortem', 'premortem', 'plan-pre-mortem', 'qué puede fallar'."
---

# plan-pre-mortem — Pre-Mortem

## Objetivo
Simular fracaso a 6 meses para detectar riesgos antes de invertir. Output: `_TEMP/plan_<slug>/pre-mortem.md`.

## Input requerido
- `bmc.md` (contexto negocio)
- `tech-specs.md` (stack + deps)
- `case-log.md` (edge cases identificados)

## Metodología

**Prompt inicial (mental):** "Es 6 meses después del launch. El proyecto ha fracasado. Escribe las 10 razones más probables."

## Estructura output

### 1. Top 10 razones de fracaso (imaginadas)

Cada razón:
- **Titular** (1 línea)
- **Categoría:** técnico | producto | mercado | timing | equipo | financiero | legal
- **Probabilidad** (LOW/MED/HIGH)
- **Severidad** (LOW/MED/HIGH · impacto si ocurre)
- **Signals tempranos** que indicarían que está pasando
- **Mitigación** concreta (acción · owner · fecha)

Prioriza por `probability × severity`.

### 2. Anti-patterns detectados en el spec

Ejemplos que suelen aparecer:
- Vendor lock-in oculto (contradice [[feedback-no-vendor-lockin-p0]])
- Assumption de mercado sin evidence
- Feature bloat > MVP scope
- Sin path a monetización clara
- Complejidad técnica >> problema real
- Depende de API externa crítica sin fallback
- Sin plan de rollback
- Cache invalidation mal pensado
- Race conditions no gestionadas
- Métricas no observables

### 3. Riesgos regulatorios
- GDPR/LOPD compliance
- IVA/impuestos si vende
- Contratos usuario/proveedores
- IP/copyright sobre contenido
- Jurisdicciones cross-border

### 4. Riesgos financieros
- Coste infra vs pricing → margen sostenible?
- CAC vs LTV realistic?
- Runway suficiente para hit product-market fit?
- Alignment con [[feedback-cost-vs-revenue-urgency]]

### 5. Decisiones de "ir vs no-ir" por severidad

Si severidad ≥ HIGH y probabilidad ≥ MED con `mitigación == none`:
→ **BLOCKER** · pausar plan y resolver antes de `plan-master-blueprint`

## Output

`_TEMP/plan_<slug>/pre-mortem.md` con secciones 1-5 + verdict:
- **GO:** proceder a master blueprint · mitigaciones documentadas
- **GO-CON-PIVOTE:** replantear X específico
- **NO-GO:** documentar reason + archivar

## Antipatrones
- Optimismo · si dices "no puede fallar" no estás pensando
- Focos sólo en técnico · fracasan más por producto/mercado
- Mitigaciones vagas ("hablar con abogado") · deben ser específicas y ownable
- Ignorar riesgos que Mauri no quiere oír

## Ver también
- [[crisol]] · valida idea ANTES del plan
- [[plan-master-blueprint]] · consume verdict pre-mortem
- [[feedback-no-vendor-lockin-p0]]
