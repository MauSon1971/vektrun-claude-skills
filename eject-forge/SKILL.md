---
name: eject-forge
description: "Desinstala harness Vektrun preservando trabajo del usuario. Backup + remove skills/hooks/extensions + restaura CLAUDE.md por defecto. Trigger words: 'eject-forge', 'eject harness', 'desinstalar skills', 'remove vektrun harness'."
---

# eject-forge — Desinstalar harness Vektrun

## Objetivo
Remover el harness Vektrun preservando el trabajo del usuario (memoria, proyectos, brain). Solo skills/hooks/extensions se van.

## Precondición
- Confirmación explícita Mauri (**TRIPLE CONFIRMACIÓN** por acción destructiva P0)
- Backup verificado en `~/.claude/_backups/`

## Pipeline

### 1. Triple confirmación P0
```
ADVERTENCIA: eject-forge remueve:
- ~/.claude/skills/ (34 skills)
- ~/.claude/hooks/ (5 hooks activos)
- ~/.claude/_extensions/ (7 archivos)
- ~/.claude/settings.json (revert to default)
- ~/.claude/CLAUDE.md (revert)

PRESERVA:
- ~/.claude/projects/*/memory/ (memoria)
- ~/V0_MSN/ (brain vault)
- Bridge en VPS (intocado)

¿Confirmas? Escribe SÍ para continuar.
[esperar SÍ]

Segunda confirmación. ¿Estás completamente seguro? Escribe CONFIRMO.
[esperar CONFIRMO]

Tercera y última. Acción PERMANENTE. Escribe EJECUTAR.
[esperar EJECUTAR]
```

### 2. Backup final
```bash
mkdir -p ~/.claude/_ejected/$(date +%y%m%d_%H%M%S)/
mv ~/.claude/skills ~/.claude/hooks ~/.claude/_extensions \
   ~/.claude/settings.json ~/.claude/CLAUDE.md \
   ~/.claude/_ejected/$(date +%y%m%d_%H%M%S)/
```

**NO uso `rm` · muevo a `_ejected/` (aplica flujo _TRASH P0).**

### 3. Restaurar defaults mínimos
- Crear `~/.claude/settings.json` vacío `{}`
- No crear CLAUDE.md · queda vacío

### 4. Preservar memoria + brain
- Explicit: **no toco** `~/.claude/projects/*/memory/`
- Explicit: **no toco** `~/V0_MSN/`

### 5. Bridge log
- Event `eject_forge.executed` con reason (Mauri prompt input)
- Heartbeat NEURUS "eject-forge ejecutado"

### 6. Reporte final
```
✅ Harness Vektrun ejected
- Backup en: ~/.claude/_ejected/YYMMDD_HHMMSS/
- Memoria preservada
- Brain V0_MSN preservado
- Bridge preservado

Para reinstalar: git clone <repo skills> ~/.claude
Para restaurar backup: mv ~/.claude/_ejected/<fecha>/* ~/.claude/
```

## Cuándo usar

- Migrando a otro harness (Codex, Cursor)
- Debug: verificar comportamiento sin harness
- Handoff a nuevo usuario que quiere empezar fresh
- Cleanup pre-vender laptop

## Cuándo NO usar

- Solo quieres actualizar → `update-forge`
- Skill específico problemático → mover ese skill fuera
- Aún trabajando con Bridge → nada mejor de qué preocuparse

## Antipatrones
- Skip triple confirmación · P0 destructivo absoluto
- Usar `rm -rf` en vez de move a `_ejected/`
- Tocar `memory/` o `V0_MSN/` · fuera del scope de eject

## Ver también
- [[feedback-triple-confirmacion-destructivo]]
- [[feedback_to_delete_flow]]
- [[update-forge]] · alternativa non-destructive
