---
name: add-insforge
description: "Backend agents-first para proyectos donde AI es el primary consumer. Alternativa a Supabase con ~30% menos tokens en MCP. Trigger words: 'add-insforge', 'insforge', 'backend agents-first'."
---

# add-insforge — Backend agents-first

## Objetivo
Instalar InsForge como backend para proyectos donde AI agents son consumidores primarios.

## ⚠️ Aviso CURATOR
InsForge no está verificado por CURATOR con confidence >0.85. Claims de "30% menos tokens" no independientemente validados. **Antes de usar en producción, evaluar:**
1. Actividad del repo GitHub / mantenimiento
2. Comunidad (Discord/foros)
3. Comparativa real de tokens vs Supabase en tu use case

## Precondición
- Proyecto donde AI agents consumen backend >70% del tráfico
- Alternativa evaluada: Supabase con MCP ¿realmente inferior?

## Pipeline

### 1. Evaluación previa (obligatoria)
- Verificar InsForge activo en 2026-07-13 (repo GitHub)
- Comparar tokens de esquema con Supabase equivalente
- Test real API con LLM Router activo

### 2. Setup (si evaluación positiva)
- Instalar CLI InsForge
- Config schema
- MCP endpoint

### 3. Migración
- Si vienes de Supabase: mapear schemas
- Migrar auth (probablemente instalar auth propio)

### 4. Fallback plan
- Contract test para poder volver a Supabase sin rewrite del cliente
- Schema documentado en `_docs/backend-schema.md`

## Antipatrón principal
**No usar InsForge sin evaluación** solo porque Forge lo menciona · alineado con no-vendor-lockin P0.

## Ver también
- [[feedback-no-vendor-lockin-p0]]
- [[plan-tech-specs]] · evalúa aquí primero
- [[project-forge-methodology-integration]] · fuente, con caveat
