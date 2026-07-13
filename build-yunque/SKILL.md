---
name: build-yunque
description: "Modo BUILD MANUAL fase a fase. NEURUS lee master-blueprint.md, implementa Fase 1 → Mauri revisa → Fase 2 → etc. Modo default para primeros proyectos. Inspirado en /build Yunque de THE FORGE. Trigger words: 'build yunque', 'yunque', 'build manual', 'implementar fase a fase'."
---

# build-yunque — Build manual fase a fase

## Objetivo
Implementar el Blueprint en secuencia controlada, con checkpoint humano entre fases. Ideal cuando: es tu primer proyecto con el flow, el spec tiene ambigüedades, o preferís aprender/iterar despacio.

## Precondición
- `master-blueprint.md` aprobado por Mauri (via decisión Bridge)
- Repo git existente o crear uno nuevo (`gh repo create`)
- `init.sh` corriendo OK (skill `init-project` si falta)

## Pipeline fase a fase

### Fase 0 · Setup
1. Cd a repo · verificar rama de trabajo (no main)
2. Correr `init.sh` · si falla, arreglar antes de proseguir
3. Crear `_docs/blueprint.md` copia del master-blueprint
4. Emitir Bridge event `build.started` con project_slug + mode="yunque"

### Fase 1..N · Iteración por feature Must

Por cada feature del roadmap Blueprint sección 12 (Must):

**a) Design paso**
- Leer user story correspondiente
- Confirmar wireframe UI si aplica
- Escribir plan implementación en 5-10 bullets
- Presentar a Mauri para OK

**b) Implementación**
- Escribir código MÍNIMO para el feature (Karpathy simplicidad)
- Commit atómico por sub-tarea (`feat(F<N>-T<M>): <descripción>`)
- NO refactorizar código adyacente sin justificación

**c) Verificación**
- Correr typecheck + lint + tests (skill `despachar` sin push)
- Verificar contra user story acceptance criteria
- Screenshot si es UI (skill `verify`)

**d) Checkpoint Mauri**
- Presentar diff cached + screenshot
- Preguntar: "Continue with Fase N+1?" ⏸️
- Si Mauri dice pivot → aplicar cambio + repetir verificación
- Si continue → siguiente feature

**e) Push incremental**
- `git push` tras cada feature completo (no bulk push al final)
- Bridge event `build.feature_completed`

### Fase Final · Ship
1. Correr skill `despachar` completo (typecheck+lint+build+PR)
2. Correr skill `web-audit` contra deploy preview si aplica
3. Correr skill `critique` sobre UI principal
4. Correr skill `polish` para pase visual final
5. Bridge event `build.completed`
6. Bridge decision `build-<slug>-mvp-live` para marcar MVP LIVE

## Estilo comunicación

Después de cada feature:
```
✅ Fase <N> · <feature>
Commits: <sha1>..<shaN>
Tests: <passing>/<total>
Preview: <URL o path>

Continue Fase <N+1> · <next feature>?
```

## Antipatrones
- **NUNCA saltar checkpoints Mauri por acelerar** · el modo yunque justo pide eso
- **NO commits mega** · atomic por sub-tarea del feature
- **NO refactor drive-by** · si detectas mejora, anota en `_TODO.md`, aplica en fase dedicada
- **NO ignorar test failures** · fix o revert antes de continuar
- **NO deploy sin `despachar` completo** al final

## Cuándo usar Yunque vs Forja

**Yunque:**
- Proyecto de dominio nuevo (spec tiene ambigüedades)
- Cliente exigente que quiere ver progreso frecuente
- Codebase existente donde blast radius requiere cuidado
- Aprendes/enseñas el flow

**Forja (skill `/build-forja`):**
- Blueprint muy detallado + spec sin ambigüedades
- Time-boxed (necesitas MVP en 2-3 días)
- Recursos LLM abundantes
- Puedes revisar 5 versiones y elegir la mejor

## Ver también
- [[plan]] · genera el blueprint que consume yunque
- [[build-forja]] · modo paralelo alternativo
- [[despachar]] · ship final
- [[project-forge-methodology-integration]]
