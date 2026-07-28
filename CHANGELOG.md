# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Semver.

## [1.1.0] · 2026-07-28

Design suite · Fase 0. Origen: análisis `2026-07-28_suite-diseno-vektrun-vs-claude-design.md`
(Bridge idea #14) tras destilar el módulo "Claude Design" indexado en ALEXANDRIA.

### Added

**Design suite (2):**
- `brand-kit` — el diseño como dato versionado. `brand-kit.json` → tokens CSS (light+dark,
  `data-theme` + `prefers-color-scheme`) y `tailwind.config.js`. Valida simetría de temas,
  roles obligatorios y pares semánticos. Modo `--check` para colores fuera de paleta.
  Generador sin dependencias (solo stdlib).
- `frame` — método F.R.A.M.E: planificar en conversación barata, generar assets, un solo
  one-shot, entrega con 5 puertas de calidad (`--check` → `critique` → `polish` →
  `web-audit` → `despachar`). Sustituye a improvisar dentro del generador.

**Kits:**
- `brand-kit/kits/vektrun-suite.json` — kit canónico, **extraído de `cortex-books`**
  (el sistema real más maduro de la suite), no diseñado de cero.

### Fixed

- **`roi` no había pintado un gráfico nunca.** El `integrity` de Chart.js declaraba
  `sha384-XcyEr1JG…` y el fichero real es `sha384-e6nUZLBk…`, así que el navegador
  bloqueaba el script y `Chart` no existía. Las tarjetas KPI se pintan igual, de modo que
  los cuatro `<canvas>` en blanco pasaban por un detalle de maquetación. Corregido el
  hash y **añadido un `onerror` que lo dice en pantalla**: el problema de fondo no era el
  hash, era que fallaba en silencio. Documentado en `roi/SKILL.md` cómo regenerarlo y
  cuándo conviene inlinar la librería.

- **Tema oscuro incompleto en `cortex-books`**: el bloque oscuro no declaraba
  `--color-secondary`, así que heredaba silenciosamente el valor claro. El kit lo declara
  explícito con ese mismo valor — comportamiento idéntico, ahora intencional. Lo detectó
  la validación de simetría de temas del propio generador.

### Known / no resuelto

- **Divergencia entre módulos.** `cortex-bridge` y `cortex-projects` usan otra paleta
  (`cortex.*` solo oscuro, `#0b0f14` / `#38bdf8`, Tailwind 3) frente a `cortex-books`
  (claro+oscuro, Tailwind 4). Adoptar el kit ahí **cambia su aspecto**. Esta fase genera
  y valida; **no aplica nada a ningún módulo**. Convergencia = decisión del SAdmin.
- **Fase A (vídeo) bloqueada**: sin proveedor decidido (fal.ai / Replicate / Higgsfield /
  ComfyUI self-hosted). Todo lo demás funciona sin vídeo.
- Linter de marca completo y panel de tweaks → Fase 1.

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

### [1.2.0] · planned
- Design suite Fase 1 · panel de tweaks (sliders sobre custom properties, sin llamadas al LLM)
  + preview con anotación sobre screenshot + linter de marca completo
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
