---
name: onboarding
description: "First-time experience skill · guía a un usuario nuevo del harness Vektrun por los 5-7 comandos esenciales. Detecta si es primera vez y sirve intro personalizada. Inspirado en /onboarding Forge. Trigger words: 'onboarding', 'first time', 'primera vez', 'como empiezo', 'guia inicial'."
---

# onboarding — First-time experience harness Vektrun

## Objetivo
Guiar a un usuario nuevo (o Mauri en un flow nuevo) por los skills esenciales del harness. NO reemplaza CLAUDE.md CORE; complementa con guided tour.

## Detección de "primera vez"

- Existe `~/V0_MSN/_MD/_SESION_ACTIVA.md`? → NO primera vez
- Skills anteriores usadas? → NO primera vez
- Si NO existe · o Mauri pide "onboarding" explícito → activar guided tour

## Tour (7 pasos)

### Paso 1 · Contexto
- Explicar: harness Vektrun = arnés IA multi-agente
- Agentes: NEURUS (consultor) · NEXUS (ejecutor) · WALLY (personal) · FISCUS (fiscal) · LEGALITUS · FIERRITUS · SECURITUS
- Bridge = fuente de verdad (P0)

### Paso 2 · Cómo activar un agente
- Trigger words en prompt: "como NEURUS", "activa WALLY", "session-fiscal"
- Auto-inject hook detecta agente por prompt

### Paso 3 · Skills fundamentales
- `session-open` / `session-close` — arranco/cierre trazable
- `handoff` — pasar tarea a otro agente
- `resuelvelo` — ejecución autónoma

### Paso 4 · Bridge
- URL bridge.vektrun.com
- Decisiones pendientes auto-inject al prompt
- `bw.propose_decision()` desde código

### Paso 5 · Skills producto (THE FORGE)
- `crisol` → valida idea antes de invertir
- `plan` → genera Blueprint completo (10 subagents)
- `build-yunque` o `build-forja` → implementa
- `despachar` → ship final

### Paso 6 · Guards de seguridad
- Hooks activos: secret_guard, destructive_guard, brain_guard, ghost_packages
- Política fail-closed en security · fail-open en productividad
- `_extensions/_SEGURIDAD_DETAIL.md`

### Paso 7 · Recursos
- Este SKILL.md como cheat sheet
- CLAUDE.md CORE (siempre inyectado)
- `SKILL_INDEX.md` central
- MCP server `mcp.vektrun.com`

## Output

Al finalizar:
- Ofrecer opción "quiero probar `/crisol` con una idea"
- Guardar en memoria que el user completó onboarding
- Bridge event `onboarding.completed`

## Personalización

Si Mauri: skip · usa contexto V0_MSN existente
Si nuevo cliente que instala skills: full tour + defaults

## Ver también
- [[forge-check]] · diagnóstico entorno
- [[avivar]] · retomar sesión
- [[project-forge-methodology-integration]]
