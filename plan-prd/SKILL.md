---
name: plan-prd
description: "Subagent · Genera Product Requirements Document (PRD) desde BMC + brief. Estructura: goals, non-goals, personas, user journeys, features prioritizadas, success metrics. Invocado por /plan. Trigger words: 'PRD', 'product requirements', 'plan-prd'."
---

# plan-prd — Product Requirements Document

## Objetivo
Producir PRD accionable que responda: qué construimos, para quién, qué problema resolvemos, cómo medimos éxito. Output: `_TEMP/plan_<slug>/prd.md`.

## Input requerido
- `bmc.md` del `plan-bmc` (obligatorio)
- Pitch original + notas Mauri

## Estructura obligatoria

### 1. Contexto & Problema
- ¿Qué existe hoy y por qué no basta?
- Evidence: citas de usuarios, datos, incidentes

### 2. Goals & Non-Goals
- **Goals:** 3-5 objetivos SMART · números y fechas
- **Non-Goals:** 3-5 cosas explícitamente FUERA del scope · protege del scope creep

### 3. Personas (2-3 max)
Por persona: nombre + rol + goals + pain points + tech literacy

### 4. User Journeys (3-5)
Por journey: usuario + trigger + pasos actuales dolorosos + pasos con nuestra solución + outcome

### 5. Features prioritizadas
Tabla `MoSCoW` (Must / Should / Could / Won't):
| Feature | Prioridad | Effort | User story |
|---|---|---|---|

### 6. Success Metrics
- **Leading:** activation, engagement (mide dirección)
- **Lagging:** revenue, retention (mide impacto)
- **Guardrails:** métricas que NO deben empeorar (ej: latencia, CS tickets)

### 7. Riesgos & Mitigación
Top-5 riesgos técnicos/negocio + mitigación por cada uno

## Output

`_TEMP/plan_<slug>/prd.md` con secciones 1-7.

## Reglas
- User story format: **Como <persona>, quiero <acción> para <outcome>**
- Métricas con número + fecha ("100 usuarios activos día 30")
- Features sin timeline · eso va en Master Blueprint

## Antipatrones
- No feature-list disfrazada de PRD (sin problema definido)
- No copiar templates PRD verbosos · nuestro PRD ≤ 3 páginas
- No mezclar PRD con tech specs (eso es siguiente subagent)

## Ver también
- [[plan-bmc]] · input previo
- [[plan-tech-specs]] · siguiente en pipeline
- [[plan-master-blueprint]]
