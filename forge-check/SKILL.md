---
name: forge-check
description: "Diagnóstico del entorno harness Vektrun: skills instaladas, hooks activos, MCP servers, memoria, timers, Bridge conectividad. Reporta OK/WARN/FAIL por área. Trigger words: 'forge-check', 'diagnostico', 'harness check', 'estado harness'."
---

# forge-check — Diagnóstico entorno harness

## Objetivo
Verificar rápidamente que el entorno completo funciona: skills, hooks, MCP, memoria, timers, Bridge.

## Pipeline

### 1. Skills instaladas
```bash
ls ~/.claude/skills/ | wc -l
```
Esperado: ≥ 30. Si menos, alertar.

### 2. Hooks activos
Leer `~/.claude/settings.json`:
- PreToolUse Bash: `pre_bash_secret_guard.py`, `pre_bash_destructive_guard.py`, `pre_npm_install_guard.py`
- PreToolUse Write/Edit: `securitus_brain_guard.py`
- UserPromptSubmit: `bridge_pending_inject.sh`
- Stop: `handoff_guardian.py`

Verificar cada uno existe (file test).

### 3. MCP server harness-mcp
```bash
curl -s https://mcp.vektrun.com/health | grep '"status":"ok"'
```
Verificar 200. Sin bearer, /health responde OK.

### 4. Memoria
- `~/.claude/projects/.../memory/` existe y tiene ≥ 30 archivos
- `MEMORY.md` accesible
- Symlink a V0_MSN funcional

### 5. Timers autónomos
Via harness-mcp tool `get_agent_status`:
- vkc-sesion-cc, vkc-extractor, vkc-multi-ingester, vkc-index, deepseek-balance, brain-sync, certbot activos

### 6. Bridge conectividad
Via harness-mcp tool `get_bridge_projects`:
- Debe devolver ≥ 1 project

### 7. LLM Router
Test call rápido:
```python
from agents.llm_router import LLMClient
c = LLMClient()
r = c.messages.create(model="fast", max_tokens=8, messages=[{"role":"user","content":"OK"}])
```
Verificar response no vacío.

### 8. Cost meter
- `/var/log/harness-cost/YYYY-MM-DD.jsonl` existe

## Output

Reporte tabular:

```
| Componente          | Estado | Detalle |
|---------------------|--------|---------|
| Skills              | ✅ 34  | ≥30 OK |
| Hook secret guard   | ✅ OK  | -       |
| Hook destructive    | ✅ OK  | -       |
| Hook ghost packages | ✅ OK  | -       |
| harness-mcp         | ✅ OK  | 13 tools LIVE |
| Memoria             | ✅ 258 | archivos |
| Timer vkc-extractor | ✅ OK  | last 5min ago |
| Bridge              | ✅ OK  | 14 proyectos |
| LLM Router          | ✅ OK  | groq responded 317ms |
| Cost meter          | ✅ OK  | 18 records today |

Score: 10/10 · TODOS los sistemas operativos
```

Si algún FAIL:
- Sugerir fix comando
- Log a `_report_Mau/forge_check_YYMMDD.md` si score < 10/10

## Antipatrones
- No ejecutar checks destructivos (delete anything)
- No expone secretos en output
- No hardcodea IPs/paths que cambien

## Ver también
- [[onboarding]] · run tras primera instalación
- [[avivar]] · retomar sesión
- [[project-forge-methodology-integration]]
