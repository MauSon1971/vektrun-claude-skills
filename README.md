# Vektrun Claude Skills

43 skills para Claude Code (compatible con Codex/Cursor via AGENTS.md) que integran la metodología **THE FORGE** de Benjamin Cordero + adaptaciones Vektrun (no-vendor-lockin, multi-agente, Bridge).

## Instalación

```bash
git clone git@github.com:MauSon1971/vektrun-claude-skills.git ~/vektrun-claude-skills
# Symlink cada skill o copiarlos
ln -sf ~/vektrun-claude-skills/* ~/.claude/skills/
```

O selectivo:
```bash
cp -r ~/vektrun-claude-skills/{crisol,plan,despachar} ~/.claude/skills/
```

## Skills incluidos (43)

### 🎯 Core methodology

| Skill | Descripción |
|---|---|
| `karpathy-principles` | Los 4 principios Karpathy instalables en cualquier proyecto |
| `init-project` | Genera `init.sh` + `AGENTS.md` cross-tool (<200 líneas) |
| `crisol` | Validación estratégica idea · 7 análisis + score 1-10 |

### 📐 Planning suite (`/plan` orchestrator + 10 subagents)

| Skill | Función |
|---|---|
| `plan` | Orquestador · corre los 10 subagents con paralelización |
| `plan-bmc` | Business Model Canvas (9 bloques) |
| `plan-prd` | Product Requirements Document |
| `plan-tech-specs` | Technical Specification alineado no-vendor-lockin |
| `plan-ux-research` | JTBD + competitive + insights |
| `plan-user-stories` | User stories MoSCoW con acceptance criteria |
| `plan-ui-design` | Wireframes + componentes + flujos · los tokens los pone `brand-kit` |
| `plan-case-log` | Casos end-to-end con datos concretos |
| `plan-pre-mortem` | Fracaso a 6 meses · riesgos + mitigaciones |
| `plan-security-audit` | Checklist OWASP + supply chain + AuthN/Z |
| `plan-master-blueprint` | Consolidador final · entregable $500+ |

### 🔨 Build modes

| Skill | Función |
|---|---|
| `build-yunque` | Manual fase-a-fase con checkpoint humano |
| `build-forja` | Paralelo · N Agent tool calls · cherry-pick |

### 🎨 Design suite (`cortex-design`)

Suite de diseño multi-cliente: partiendo de la identidad del cliente salen sus pantallas,
reportes y dashboards. `frame` es la fachada; las demás son capacidades con dato propio.

| Skill | Función |
|---|---|
| `frame` | **Fachada** · método F.R.A.M.E con 6 puertas · planificar barato → assets → un solo one-shot → entrega |
| `brand-kit` | Diseño como dato versionado · `brand-kit.json` → tokens CSS / tailwind.config.js · `--check` de paleta · contraste WCAG |
| `brand-extract` | Kit del cliente desde su web viva o por entrevista · confianza por campo · privacidad de kits |
| `toolbox` | 54 herramientas con coste por unidad y licencia del output · **gratis por defecto** |
| `davinci` | Assets de imagen · sin `--budget` no gasta un céntimo |
| `tweaks` | Panel de controles sobre las variables del kit · iterar el color **sin coste** |

Los dashboards `roi`, `kanban` y `metas` consumen el brand kit: el mismo dashboard sale
con la identidad del cliente que lo recibe.

### 🚢 Ship & Quality

| Skill | Función |
|---|---|
| `despachar` | Pipeline typecheck+lint+build+PR |
| `critique` | UX/UI audit 10 dimensiones |
| `polish` | Pase visual final (11 pasos) |
| `web-audit` | Lighthouse + headers + cert TLS |

### 📊 Dashboards HTML standalone

| Skill | Output |
|---|---|
| `roi` | `roi-dashboard.html` · MRR/CAC/LTV/runway con Chart.js |
| `kanban` | `kanban.html` · 4 columnas desde git log |
| `metas` | `metas-dashboard.html` · OKRs con progress bars |

Todos incluyen `template.html` embebido para regeneración rápida.

### 🧰 Add-ons

| Skill | Instala |
|---|---|
| `add-login` | Keycloak self-hosted o Supabase Auth |
| `add-payments` | Stripe o Polar.sh |
| `add-emails` | Resend + React Email |
| `add-insforge` | Backend agents-first (con caveat CURATOR) |
| `landing` | Vocabulario de secciones que consume la fase F de `frame` |

### 🎓 Lifecycle

| Skill | Fase |
|---|---|
| `graduate` | MVP → SaaS production-ready (30 items checklist) |
| `lanzamiento` | Go-to-Market · pre/launch/post |
| `onboarding` | First-time experience harness |
| `forge-check` | Diagnóstico completo del entorno |
| `avivar` | Reanudación rápida tras gap |
| `update-forge` | Pull last · verify compat · backup |
| `eject-forge` | Desinstalar preservando trabajo |
| `docker-deploy` | Dockerfile multi-stage + compose + DEPLOY.md |

## Filosofía

Alineado con:
- **No vendor lock-in** (LLM Router · self-hosted first)
- **Karpathy principles** (piensa · simplicidad · quirúrgico · objetivos)
- **Fail-closed en seguridad · fail-open en productividad**
- **Files-first** (filesystem = fuente de verdad, DB = cache)

## Fuentes

- **THE FORGE** de Benjamin Cordero (Imperio Agéntico) — inspiración conceptual
- **Vektrun Forge** — adaptaciones + integración multi-agente + Bridge
- **Andrej Karpathy** — 4 principios base

## Licencia

MIT · usa, adapta, comparte. Feedback bienvenido.

## Contacto

- Repo: https://github.com/MauSon1971/vektrun-claude-skills
- Autor: Mauricio Sonzogni Novo · Vektrun
- Bridge status: https://bridge.vektrun.com/project (privado)

## Changelog

- **2026-07-29** · v1.3.0 · `+tweaks` · convergencia visual de `cortex-bridge` y `cortex-projects` al kit
- **2026-07-28** · v1.2.0 · Design suite completa · `+brand-extract` `+toolbox` `+davinci` · dashboards con brand kit
- **2026-07-28** · v1.1.0 · Design suite Fase 0 · `brand-kit` + `frame`
- **2026-07-13** · Release v1.0 · 36 skills iniciales
