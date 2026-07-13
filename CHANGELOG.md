# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Semver.

## [1.0.0] · 2026-07-13

Primera release · 36 skills iniciales.

### Added

**Core (3):** karpathy-principles · init-project · crisol

**Planning suite (11):**
- plan (orquestador)
- plan-bmc · plan-prd · plan-tech-specs · plan-ux-research · plan-user-stories
- plan-ui-design · plan-case-log · plan-pre-mortem · plan-security-audit · plan-master-blueprint

**Build modes (2):** build-yunque · build-forja

**Ship & Quality (4):** despachar · critique · polish · web-audit

**Dashboards HTML (3):** roi · kanban · metas (con `template.html` embebido)

**Add-ons (5):** add-login · add-payments · add-emails · add-insforge · landing

**Lifecycle (7):** graduate · lanzamiento · onboarding · forge-check · avivar · update-forge · eject-forge

**Docker (1):** docker-deploy

### Infrastructure
- Install script `scripts/install.sh` (symlink/copy modes)
- Validation script `scripts/validate_skills.py`
- GitHub Actions CI validate frontmatter
- MIT LICENSE
- README con inventory + install guide

### Fuentes
- THE FORGE de Benjamin Cordero (Imperio Agéntico Skool) — inspiración conceptual
- Andrej Karpathy — 4 principios
- Vektrun Forge — adaptaciones no-vendor-lockin + multi-agente + Bridge

## Roadmap

### [1.1.0] · planned
- HTML templates real-world dogfood con proyectos clientes
- Metabase híbrido dashboards live (post MS-A2 hardware)
- Sub-skills adicionales según demanda usuarios

### [2.0.0] · post MS-A2
- Fase C VKF Codex embeddings ChromaDB
- Skills con LLM Router integration para no gastar Claude Code sesión

## Notas de compatibilidad

- Claude Code: probado en ≥ 2026 (Skills system)
- Codex / Cursor: compatibles vía `AGENTS.md` (via `init-project` skill)
- Requiere: git, python3, bash (para install script)
