---
name: update-forge
description: "Actualiza el harness Vektrun al último commit del repo skills. Pull rama main, verifica compatibility, backup skills anteriores. Trigger words: 'update-forge', 'update harness', 'actualizar skills', 'pull latest'."
---

# update-forge — Actualizar harness Vektrun

## Objetivo
Actualizar skills/hooks del harness desde el repo público sin romper flujos activos.

## Precondición
- Repo `~/.claude/` con git init o clone del repo skills (skill `git-init-claude` si falta)
- No hay sesiones activas críticas (Mauri confirma)

## Pipeline

### 1. Backup
```bash
tar czf ~/.claude/_backups/pre_update_$(date +%y%m%d_%H%M).tgz \
  ~/.claude/skills/ ~/.claude/hooks/ ~/.claude/_extensions/ \
  ~/.claude/settings.json ~/.claude/CLAUDE.md
```

### 2. Pull
```bash
cd ~/.claude
git fetch origin
git log --oneline main..origin/main   # ver qué cambia
```

Si hay conflictos con cambios locales:
- Stash local changes
- Pull
- Reapply stash con verificación

### 3. Compatibility check
- Verificar CLAUDE.md CORE version tag
- Skills nuevas: mostrar diff
- Hooks nuevos: mostrar diff
- settings.json changes: prompt Mauri para aprobar

### 4. Merge selectivo
Opciones:
- **Full merge:** aceptar todo (default para users)
- **Cherry-pick:** por skill/hook individual (para Mauri desarrolladores)

### 5. Verify post-update
- Correr `/forge-check`
- Si score < 10/10 → rollback opción

### 6. Rollback disponible
```bash
tar xzf ~/.claude/_backups/pre_update_YYYYMMDD.tgz -C /
```

### 7. Bridge log
- Event `update_forge.applied` con `from_commit=X, to_commit=Y`

## Notas de compatibilidad

- **Breaking changes:** CLAUDE.md CORE mayor version bump requiere resync memoria
- **Skills renombradas:** deprecar 1 versión antes de eliminar
- **Hooks nuevos:** requieren aprobación explícita Mauri en settings.json

## Antipatrones
- No update en medio de sesión productiva
- No skip backup · rollback debe estar siempre disponible
- No cherry-pick sin verificar dependencies entre skills

## Ver también
- [[eject-forge]] · desinstalar
- [[forge-check]] · verify post-update
- [[project-forge-methodology-integration]]
