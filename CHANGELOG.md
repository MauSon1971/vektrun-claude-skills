# Changelog

Formato basado en [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) · Semver.

## [1.3.0] · 2026-07-29

### Added

- **`tweaks`** — panel de controles sobre las variables del brand kit, inyectado en una
  página ya generada. Mover un control repinta al instante, **sin llamar al LLM**.
  Ataca el gasto más caro del método: veinte mensajes de "el azul un poco más oscuro"
  costaban veinte regeneraciones de la página entera; ahora cuestan cero. «Copiar JSON»
  lleva al portapapeles **solo lo cambiado**, para pegarlo en el kit — que sigue siendo
  la única fuente de verdad.
- **`--tailwind 3|4`** en `build_tokens.py`. La versión de Tailwind es propiedad del
  MÓDULO, no del kit: el mismo kit sirve a `cortex-books` (v4) y a `cortex-bridge` (v3).
- **`tailwind_aliases`** en el kit — ayuda de migración, no vocabulario permanente.
- **Canales RGB** (`--color-x-rgb`) junto a cada color.

### Changed

- **`cortex-bridge` y `cortex-projects` adoptan el brand kit** (rama
  `feat/brand-kit-convergencia` en cada repo). Tenían su propia paleta escrita a mano y
  no coincidía en un solo valor con la de `cortex-books`. **Cambia su aspecto**, y es
  intencional: decisión del SAdmin.
  - `cortex-accent` → `cortex-primary` **renombrado en el código** (14 + 7 ficheros). No
    es un alias: en esos módulos `accent` era el color interactivo, que en el kit se
    llama `primary`, y el kit tiene además su propio `accent` con otro significado.
    Aliasarlo habría dejado dos nombres para un color y uno mintiendo.
  - `panel`, `text` y `muted` sí quedan como alias marcados obsoletos: son renombrados
    puros y están en ~570 sitios.
- `roi/template.html` expone `window.__vktRepaint`.

### Fixed

- **Tailwind 3 no sabe aplicar `/10` a un `var()` con un hex dentro**: la clase
  `bg-cortex-primary/10` simplemente no existe y el build se cae. Descubierto compilando
  `cortex-projects`, no razonando. El generador emite ahora los canales sueltos y el
  config usa `rgb(var(--color-x-rgb) / <alpha-value>)`.
- **Un `<canvas>` no reacciona a que cambie una variable CSS.** Chart.js lee el token al
  construirse. Se vio moviendo `--chart-1` y comprobando que la línea seguía azul. Los
  dashboards exponen su repintado y el panel lo llama.
- **Un alias que pisara un rol real** emitía la clave dos veces en el objeto JS y ganaba
  la última, en silencio. Ahora es error.

### Known / no resuelto

- **`cortex-bridge` no se ha podido compilar**: su `web/` no tiene `node_modules`.
  Verificado en su lugar que toda clase `cortex-*` usada existe en el config generado —
  que es exactamente lo que rompió en `cortex-projects`. **Falta un build real.**
- Los alias `panel`/`text`/`muted` siguen ahí; hay que renombrarlos y borrar el bloque.
- Sin material de marca de ninguna entidad. **powerfans.es** será el primer kit real
  cuando exista; MAN y TPL no tienen web y van por entrevista guiada.

## [1.2.0] · 2026-07-28

Suite de diseño completa (`cortex-design`). Ampliación pedida por el SAdmin: no una
skill con un kit, sino una **suite multi-cliente** — partiendo de la identidad del
cliente salen sus pantallas, reportes y dashboards.

Forma: skills en el harness, como THE FORGE. Sin app desplegada, sin DB, sin Keycloak.

### Added

**Design suite (3 skills nuevas · 42 en total):**
- `toolbox` — 54 herramientas de producción visual con coste por unidad, licencia del
  output y par gratis/pago. Extraídas del KB de Imperio Agéntico más las alternativas
  libres que ese corpus no cubre. **Gratis por defecto**, mecanizado en el binario:
  hay que escribir `--include-paid` para ver las de pago.
- `brand-extract` — el kit del cliente desde su web viva (lee las custom properties de
  `:root`) o por entrevista guiada. Confianza por campo; `build_tokens.py` se niega a
  compilar mientras un rol obligatorio esté en `none`.
- `davinci` — assets de imagen. Sin `--budget` no llama a ninguna API de pago.

**brand-kit:**
- Bloque `chart` (categórico, secuencial, divergente, rejilla, ejes) con la misma
  validación de simetría que `color`.
- `--format inline` para HTML de un solo fichero.
- `check_contrast.py` — contraste WCAG sin navegador.
- `render_dashboard.py` — template + datos + kit → dashboard.
- `meta.visibility` y bloque `extraction`.

### Changed

- **Los 3 dashboards (`roi`, `kanban`, `metas`) salen del brand kit.** Tenían la paleta
  slate escrita a mano tres veces, sin coincidir en un solo valor con el kit. Ahora el
  mismo dashboard se entrega con la identidad del cliente que lo recibe. Tema claro por
  primera vez, con botón que gana al SO en ambas direcciones.
- **El desglose de OpEx pasa de anillo a barras.** Con 5 series categóricas dos quedan a
  ΔE 12.9, por debajo del suelo de 15 incluso con visión de color normal (medido con
  `validate_palette.js` de la skill `dataviz`). En barras la identidad la lleva la
  etiqueta del eje y basta un tono.
- **MoSCoW en `kanban` deja de codificarse con color.** Es una escala ordinal: un chip
  rojo sobre "Must" dice *peligro* cuando quiere decir *importante*. Ahora es intensidad.
- **`metas`: clases renombradas al significado** que ya tenían (`.fill-red` →
  `.fill-at-risk`). La regla `semantic_reserved` sobrevive intacta.
- **`plan-ui-design` deja de definir tokens.** Definía un formato propio que competía con
  `brand-kit.json`: dos fuentes de verdad para lo mismo, que es justo lo que hizo
  divergir a cortex-books de cortex-bridge.
- **`landing` se subordina a `frame`.** Deja de ser una skill generadora en paralelo y
  pasa a ser el vocabulario de secciones que consume la fase F.

### Fixed

- **4 fallos WCAG AA en la paleta heredada**, ninguno introducido por los gráficos. El
  peor y más silencioso: `cortex-books` no declara `--color-secondary` en oscuro, así que
  heredaba el valor claro por accidente — y ese valor es ilegible sobre fondo oscuro
  (3.31:1). Corregidos los tres valores en el kit, que ahora diverge de `app.css` hasta
  que se regenere.

### Security

- **Guardarraíl de privacidad de kits.** Este repo es MIT y público: un kit de cliente
  aquí publica su paleta y señala la relación comercial. `validate_skills.py` falla si
  hay un kit sin `visibility: public`, y el valor por defecto es `private` — olvidarse
  del campo no sirve de vía de escape. Los privados van a `DRV/CORP/<ENTIDAD>/_MEDIA/`.
- `output.license` en el catálogo: un tier gratuito no comercial **no vale** para un
  encargo de cliente. Sin ese campo, "gratis por defecto" genera responsabilidad legal.

### Known / no resuelto

- **Fase A (vídeo) sin proveedor generativo decidido**, pero ya no sin salida: Pexels da
  vídeo libre y Remotion renderiza en local sin coste por segundo.
- **La divergencia entre módulos sigue sin resolver.** `cortex-bridge` y `cortex-projects`
  usan otra paleta; adoptar el kit les cambia el aspecto. Es decisión del SAdmin y esta
  versión **no la aplica**.
- **No hay material de marca de ninguna entidad del grupo.** Los seis
  `DRV/CORP/*/_MEDIA/` están vacíos.
- Panel de tweaks → v1.3.0.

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

### [1.3.0] · planned
- **Panel de tweaks** · sliders sobre las custom properties, sin llamadas al LLM. Es lo que
  mata el gasto de iteración: veinte "el azul un poco más oscuro" pasan a costar cero
- Preview con anotación sobre screenshot (sustituto del editor de manipulación directa)
- Linter de marca completo (`--check` hoy solo caza hex; no ve `rgb()`, `hsl()` ni `oklch()`)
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
