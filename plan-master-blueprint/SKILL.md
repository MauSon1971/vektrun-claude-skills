---
name: plan-master-blueprint
description: "Subagent FINAL · Consolida BMC+PRD+tech-specs+UX+user-stories+UI+case-log+pre-mortem+security-audit en Master Blueprint entregable. Es el documento maestro. Trigger words: 'master blueprint', 'blueprint final', 'plan-master-blueprint'."
---

# plan-master-blueprint — Master Blueprint

## Objetivo
Consolidar TODOS los outputs de subagents previos en un único documento entregable · $500+ valor per Forge · sirve para cerrar clientes + implementar. Output: `_TEMP/plan_<slug>/master-blueprint.md`.

## Input requerido (obligatorio TODOS)
- `bmc.md`
- `prd.md`
- `tech-specs.md`
- `ux-research.md`
- `user-stories.md`
- `ui-design.md`
- `case-log.md`
- `pre-mortem.md`
- `security-audit.md`

Si falta alguno → **abort**. El orquestador `/plan` los produce en secuencia.

## Estructura Master Blueprint (12 secciones)

### 0. Executive Summary (1 página)
- Producto en 1 párrafo
- Segmento target + tamaño
- Diferenciador core
- MVP scope (Must features count)
- Timeline (días/semanas MVP)
- Coste estimado (implementación + opex mensual)
- Verdict pre-mortem: GO / GO-CON-PIVOTE / NO-GO

### 1. Business Model Canvas (compilar `bmc.md`)

### 2. Problema & Propuesta de Valor (compilar `prd.md` sección 1-2)

### 3. Personas & User Journeys (compilar `prd.md` sección 3-4)

### 4. Research & Competitive (compilar `ux-research.md`)

### 5. Product Requirements
- Goals & non-goals
- Features MoSCoW (link a user-stories)
- Success metrics

### 6. User Stories priorizadas (compilar `user-stories.md`)

### 7. UI Design System (compilar `ui-design.md`)

### 8. Technical Architecture (compilar `tech-specs.md`)

### 9. Casos de uso (compilar `case-log.md`)

### 10. Security Audit (compilar `security-audit.md` verdict + gaps)

### 11. Pre-Mortem & Riesgos (compilar `pre-mortem.md`)

### 12. Roadmap implementación
- Fase 1: MVP (features Must) · X días
- Fase 2: V1.1 (Should) · Y días
- Fase 3: Escala (Could) · Z días

Por fase: entregables + criterios de éxito + budget + tests.

## Formato entregable

- **PDF-ready:** títulos H1-H4 · listas · tablas markdown
- **Embeddable:** puede ir en Bridge widget o cliente HTML
- **Standalone:** un dev/comercial puede leerlo sin contexto externo

## Output

Archivo: `_TEMP/plan_<slug>/master-blueprint.md`

También:
- **Copiar a brain:** `V0_MSN/_MD/CORP/<entidad>/DECISIONS/blueprint_YYMMDD_<slug>.md`
- **Bridge:** `bw.upsert_project()` con el slug + resumen executive
- **Bridge:** `bw.propose_decision()` para voto Mauri sobre iniciar Build

## Antipatrones
- No es un dump de los archivos previos · **consolida** con narrativa
- No omitir Executive Summary · lo lee el cliente/inversor primero
- No dejar TODOs o placeholders · si algo no está, marca "PENDING <acción>"

## Ver también
- [[plan-bmc]] → [[plan-prd]] → ... → este skill (final)
- [[crisol]] validación previa
- [[project-forge-methodology-integration]]
