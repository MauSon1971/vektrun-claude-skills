---
name: brand-kit
description: "Brand kit como dato versionado en el repo: paleta, tipografía, radios, voz y reglas en un JSON que compila a tokens CSS y tailwind.config.js. La fuente de verdad del diseño deja de ser el CSS escrito a mano. Incluye check de colores fuera de paleta. Trigger words: 'brand-kit', 'brand kit', 'design tokens', 'tokens css', 'paleta del proyecto', 'sistema de diseño', 'design system'."
---

# brand-kit — El diseño como dato, no como CSS escrito a mano

## Objetivo

Que la paleta, la tipografía y las reglas de marca vivan en **un fichero de datos
versionado**, y que el CSS salga de ahí. No al revés.

El problema que resuelve es real y ya ocurrió en esta suite: `cortex-books` y
`cortex-bridge` tienen **dos sistemas de diseño distintos** porque cada uno escribió
sus tokens a mano. Nadie lo decidió; simplemente divergieron.

## Por qué esto gana a un brand kit en la nube

Claude Design (y Figma, y cualquier herramienta con brand kit alojado) guarda la marca
en **su** servidor y te obliga a re-subirla. Aquí la fuente de verdad y el generador son
el mismo repo, así que:

- el kit se revisa en un PR como cualquier otro cambio
- `git blame` te dice quién cambió el azul y por qué
- el CI puede fallar si un módulo se sale de la paleta
- no hay nada que re-subir

## Ficheros

```
brand-kit/
  SKILL.md              # esto
  schema.json           # formato del kit (JSON Schema 2020-12)
  build_tokens.py       # generador · solo stdlib, sin dependencias
  kits/
    vektrun-suite.json  # kit canónico de la suite
```

## Uso

```bash
# CSS (Tailwind 4 · custom properties · light+dark)
python3 build_tokens.py kits/vektrun-suite.json -o web/src/app.css

# tailwind.config.js (para módulos en Tailwind 3)
python3 build_tokens.py kits/vektrun-suite.json --format tailwind -o web/tailwind.config.js

# ¿este fichero usa colores que no están en el kit?
python3 build_tokens.py kits/vektrun-suite.json --check web/src/app.css
```

El CSS generado lleva cabecera `⚠️ GENERADO — no editar a mano`. Si alguien lo edita,
la siguiente regeneración lo pisa. Eso es intencional.

## Qué valida el generador antes de emitir

No es un formateador tonto — se planta si el kit está mal:

1. **Roles obligatorios** en el tema claro: `primary`, `bg`, `surface`, `fg`, `fg-muted`, `border`.
2. **Simetría de temas.** Si existe `dark`, debe cubrir **exactamente** los mismos roles que `light`. Un rol que falte en oscuro **hereda el claro sin que nadie se entere** — es un bug silencioso, no un atajo. Esto ya estaba pasando: el tema oscuro de `cortex-books` no declaraba `--color-secondary`.
3. **Pares semánticos completos.** Cada estado necesita `fg` y `bg`; un `bg` huérfano da texto ilegible en cuanto alguien lo usa.

## Estructura del kit

Lo esencial (formato completo en `schema.json`):

| Bloque | Emite | Para qué |
|---|---|---|
| `meta` | comentario de cabecera | trazabilidad · `derived_from` dice si los valores son **observados o inventados** |
| `voice` | nada (CSS) | se inyecta en la fase **F** de `/frame` — dominio, tono, qué evitar |
| `color.light` / `color.dark` | `--color-<rol>` | paleta base |
| `semantic.<tema>` | `--color-<estado>` y `-bg` | estados |
| `typography` | `--font-<clave>` | |
| `radius` | `--radius-<clave>` | |
| `spacing` | `--space-N` | opcional |
| `focus` | `:focus-visible` | **a11y — si falta, `critique` lo marca HIGH** |
| `rules.notes` | comentario + `/frame` | reglas que el modelo debe respetar al generar |

## El tema oscuro se emite dos veces, y es a propósito

```css
:root[data-theme='dark']                              { ... }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme='light'])                     { ... }
}
```

El atributo tiene que poder **ganar en las dos direcciones**: si el SO está en oscuro y
el usuario pulsa "claro" en tu toggle, sin el `:not([data-theme='light'])` la media query
se impondría y el toggle no haría nada. Con solo la media query no hay toggle posible;
con solo el atributo no se respeta la preferencia del sistema.

## Reglas de uso

- **Un kit por dominio visual, no por módulo.** Módulos de la misma familia comparten kit. Si dos módulos necesitan kits distintos, que sea una decisión escrita, no un accidente.
- **Nunca hex literales en componentes.** Siempre `var(--color-*)`. El `--check` lo caza.
- **Cambiar el kit es un PR.** Con captura del antes/después si toca color.
- **`derived_from` no es decorativo.** Di de dónde salieron los valores. Un kit inventado y uno extraído del código real merecen confianza distinta.

## Antipatrones

- **NO** editar el CSS generado · se pierde a la siguiente regeneración
- **NO** añadir un rol solo al tema claro · rompe la simetría y hereda en silencio
- **NO** usar los colores semánticos decorativamente si `rules.semantic_reserved` está a `true` · si algo es verde debe *significar* verde
- **NO** meter un kit nuevo sin `derived_from` · nadie sabrá luego si los valores estaban pensados o improvisados

## Ver también

- `brand-extract` · crea kits de cliente (web viva o entrevista) · multi-kit y privacidad
- `plan-ui-design` · consume estos tokens; ya no define los suyos
- `toolbox` · mismo criterio de procedencia (`derived_from` ↔ `verified_on`)
- `frame` · consume el kit en la fase Foundation
- `critique` · audita el resultado (contraste, foco, consistencia)
- `/brain/_MD/CORP/DECISIONS/2026-07-28_suite-diseno-vektrun-vs-claude-design.md` · análisis que originó esto
