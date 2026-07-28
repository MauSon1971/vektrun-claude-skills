---
name: frame
description: "Método F.R.A.M.E para construir UI e interfaces de alta calidad sin quemar tokens: planificar barato → generar assets → animar → un solo one-shot → entrega con puertas de calidad. Sustituye a improvisar dentro del generador. Trigger words: 'frame', 'método frame', 'landing cinematográfica', 'diseñar pantalla', 'construir UI', 'one-shot diseño', 'hazme una landing'."
---

# frame — F.R.A.M.E · planificar barato, generar una vez

## El problema que resuelve

Casi todo el mundo entra al generador y empieza a improvisar: prompt, ajuste, prompt,
ajuste. Se come la sesión, el resultado sale a medias, y concluye que la herramienta
está sobrevalorada. **No lo está — es el bucle el que está mal.**

La diferencia entre una web mediocre y una buena no es el modelo. Es **dónde ocurre la
planificación**: fuera del bucle de generación, donde es barata, y no dentro, donde cada
iteración regenera la página entera.

> Origen: método F.R.A.M.E documentado en ALEXANDRIA (`IMPERIO/_KB/lecciones/`),
> adaptado al harness Vektrun. Ver `2026-07-28_suite-diseno-vektrun-vs-claude-design.md`
> para el análisis y la crítica de la fuente.

## Precondición

Un `brand-kit.json` (skill `brand-kit`). Sin él, el resultado no será consistente con
nada y tendrás que corregir marca a mano en cada iteración.

¿El cliente no tiene kit? **`brand-extract`** lo crea: de su web viva, o por entrevista
guiada. Empezar sin kit es empezar con la identidad equivocada.

## Las cinco fases

### F · Foundation — planificar en conversación, no en el generador

**Esta fase es el 70 % del resultado. No la abrevies.**

1. **Cargar el brand kit** — `voice` (dominio, tono, qué evitar) y `rules.notes`.
2. **Definir el encargo**: qué es, para quién, y **qué acción concreta** queremos que ocurra. Si no hay una acción, no hay página que diseñar.
3. **Anclar una referencia visual.** Un pantallazo de algo que te gusta vale más que tres párrafos de adjetivos. Sin referencia, el modelo cae en su estética por defecto.
4. **Decidir la estructura sección a sección** antes de escribir una línea de HTML.

**Salida obligatoria** — `_TEMP/frame_YYMMDD_<slug>.md`:

```markdown
---
tipo: frame
fecha: YYYY-MM-DD
brand_kit: <ruta>
slug: <slug>
---
# FRAME · <título>

## Encargo
Qué · para quién · acción objetivo

## Estructura
1. <sección> — propósito · contenido · assets que necesita
2. ...

## PROMPT ONE-SHOT
> El prompt completo que se ejecutará UNA vez en la fase M.
> Lleva dentro: estructura, copy real (no lorem), nombres de tokens
> del brand kit (nunca hex), y las reglas del kit.

## Assets — imagen
- `hero.png` · prompt: "..."
- ...

## Assets — vídeo (fase A)
- `hero-loop.mp4` · prompt de transición: "..."
- frame inicial = frame final (requisito de loop)
```

**🚪 PUERTA 1 — el SAdmin aprueba el prompt one-shot antes de generar.** Esta puerta es
la que ahorra el dinero: corregir un prompt cuesta cero, corregir una página generada
cuesta una generación entera.

**Y aquí se autoriza el gasto.** Si el plan usa alguna herramienta de pago, el
`frame_*.md` lleva escrito **el importe y qué mejora frente a la gratuita**, y la puerta
no pasa sin un sí explícito. Consulta el catálogo con
`toolbox/query_tools.py --need <lo que sea>` — por defecto solo devuelve gratuitas.

### R · Render — assets estáticos

**El generador de HTML no genera imágenes.** Es un constructor de HTML/CSS/JS: puede
dibujar formas y animarlas con CSS, pero no producirá una fotografía ni una textura.

Lo cubre la skill **`davinci`**:

```bash
python3 davinci/render.py plan.json              # gratuito · no gasta nada
python3 davinci/render.py plan.json --budget 3   # solo tras autorizar en la puerta 1
```

- **Sin `--budget` no llama a ninguna API de pago.** Elige la herramienta gratuita adecuada a cada asset y te da las instrucciones.
- Te dice además el **límite** del tier gratuito y avisa de la **licencia** — gratis y usable no son lo mismo, y hay tiers gratuitos cuyo output no vale para un cliente.
- **Logos, no.** Los logos se importan, no se generan. Es la única recomendación del propio equipo de diseño de Anthropic que conviene respetar sin discutir.

### A · Animate — vídeo en loop

🟡 **Sin proveedor de vídeo generativo decidido** (fal.ai / Replicate / Higgsfield).
Decisión pendiente del SAdmin.

Pero **ya no está sin salida**. El catálogo ofrece dos caminos que no cuestan nada:

- **Pexels** — vídeo libre, suficiente para un fondo en loop.
- **Remotion** — vídeo programático con React, renderizado en local: determinista, sin coste por segundo, y encaja con el brand kit porque al final es CSS. No sirve para fotorrealismo; verifica su licencia antes de usarlo con cliente.

Si ninguno vale para el encargo, **salta esta fase y sigue**: todo lo demás funciona sin
vídeo.

Cuando se desbloquee, el truco que importa: **el frame inicial y el final deben ser la
misma imagen**, o el loop dará un salto visible en cada vuelta.

### M · Mount — un solo one-shot

Ahora sí. Con los assets ya hechos y el prompt ya aprobado, **una sola generación**.

Reglas:

- **Tokens, nunca hex.** `var(--color-primary)`, no `#1e3a5f`. Lo verifica la puerta 2.
- **Los ajustes se acumulan.** Diez retoques van en **un** mensaje, no en diez. Cada mensaje regenera; diez mensajes cuestan diez veces lo mismo.
- **¿Varias direcciones visuales?** `build-forja` lanza N variantes en paralelo y las comparas. Esto no lo puede hacer una herramienta de lienzo: son de una en una y con humano delante.
- **Modelo frontier.** Esta es la única fase que lo exige (ver "Router" abajo).

### E · Entrega — puertas de calidad

En orden, cada una es una puerta:

| # | Puerta | Herramienta | Criterio de paso |
|---|---|---|---|
| 2 | Marca | `brand-kit/build_tokens.py --check` | **0** colores fuera del kit |
| 3 | UX/UI | `critique` | **0** issues HIGH |
| 4 | Pulido | `polish` | — (no es puerta, es pase) |
| 5 | Técnica | `web-audit` | headers, CSP, a11y, Lighthouse |
| 6 | Ship | `despachar` | typecheck → lint → build → commit → push |

Si la puerta 3 saca issues HIGH: se corrigen **y se vuelve a pasar**. No se sigue.

## Router — qué modelo en cada fase

| Fase | Modelo | Por qué |
|---|---|---|
| F (redacción del prompt) | frontier | el prompt one-shot es el producto de esta fase |
| F (mecánica: leer kit, listar assets, nombrar ficheros) | barato / local | es fontanería |
| R / A | proveedor de imagen o vídeo | no es un LLM |
| **M** | **frontier — obligatorio** | generar frontend de calidad **no es commodity**. Un 7B local no produce una landing que se sostenga, y pretender lo contrario es engañarse |
| E (puertas 2, 5, 6) | barato / local | son comprobaciones deterministas |

Esto respeta P0 no-vendor-lockin en lo que P0 pide de verdad: que **cambiar de proveedor
sea barato**, no que el mejor modelo esté prohibido. La fase M declara que necesita
frontier; qué frontier lo decide la configuración.

## Coste

Con Opus 5 ($5/$25 por MTok), una landing completa ronda los **3 $**: ~0,90 $ el one-shot
(~35k tokens de salida) y ~2 $ las iteraciones. Con Sonnet 5 baja a ~1,2 $.

**El coste no es el obstáculo.** Lo caro es el bucle malo: veinte mensajes de "el azul un
poco más oscuro" cuestan más que la página entera. Por eso la puerta 1 y por eso los
tweaks (Fase 1 del roadmap).

## Antipatrones

- **NO** improvisar dentro del generador · es exactamente lo que este método evita
- **NO** pedir fotos al constructor de HTML · no es un modelo generativo de imagen
- **NO** mandar los ajustes de uno en uno · agrúpalos
- **NO** saltarse la puerta 1 · es la que ahorra el dinero
- **NO** escribir hex en los componentes · rompe el brand kit en silencio
- **NO** generar logos · impórtalos

## Ver también

- `brand-kit` · precondición · los tokens
- `brand-extract` · crea el kit del cliente si no lo tiene
- `toolbox` · con qué se produce cada cosa y cuánto cuesta · gratis por defecto
- `davinci` · fase R · assets de imagen
- `build-forja` · N variantes en paralelo en la fase M
- `critique` · `polish` · `web-audit` · `despachar` · puertas de la fase E
- `landing` · estructura de 7 secciones si el encargo es una landing
- `dataviz` · si la pantalla lleva gráficos
