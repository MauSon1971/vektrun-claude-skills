---
name: davinci
description: "Produce los assets de imagen de un encargo (hero, iconos, texturas) eligiendo herramienta desde el catálogo. Gratis por defecto: sin --budget no llama a ninguna API ni gasta un céntimo. Es la fase R del método FRAME. Trigger words: 'davinci', 'genera la imagen', 'hero image', 'assets del encargo', 'produce los iconos'."
---

# davinci — la fase R de FRAME, sin gastar por accidente

## Objetivo

Producir los assets visuales de un encargo. El constructor de HTML **no genera
imágenes** — puede dibujar formas con CSS, pero no una fotografía ni una textura. Ese
hueco lo cubre esta skill.

## La regla, otra vez

**Sin `--budget` no se gasta nada.** No es un aviso: el programa no llama a ninguna API
de pago mientras no se le autorice un tope en dólares por escrito. Lo que hace en su
lugar es elegir la herramienta **gratuita** adecuada a cada asset y entregar las
instrucciones para producirlo a mano.

```bash
python3 render.py plan.json                 # gratuito · no gasta
python3 render.py plan.json --budget 3.00   # autorizado hasta $3
```

Si el coste estimado supera el tope, **no ejecuta nada** y sale con código 3.

## Entrada

El `plan.json` es lo que produce la fase **F** de `frame`:

```json
{ "slug": "acme-landing",
  "assets": [
    { "name": "hero", "kind": "hero", "aspect": "16:9", "prompt": "…" },
    { "name": "icono-conciliar", "kind": "icon", "aspect": "1:1", "prompt": "…" }
  ] }
```

`kind` decide qué herramienta se busca: `photo`, `hero`, `vector`, `icon`, `logo`,
`text` (texto dentro de la imagen), `stock`.

## Lo que te dice, y por qué importa

Además de la herramienta, la salida trae:

- **el límite del tier gratuito** — "gratis" y "usable" no son lo mismo. ComfyUI es gratis *si tienes GPU*, y **msvr no la tiene**.
- **un aviso de licencia** cuando el output es `non-commercial-free-tier`, `platform-restricted` o `unclear`. Es lo que evita entregar a un cliente algo que no es suyo.

## Los logos no se generan

Se **importan**. Es la única recomendación del equipo de diseño de Anthropic que
conviene respetar sin discutir, y coincide con lo que hace falta aquí: un logo es la
pieza de marca con la que todo lo demás tiene que cuadrar, y una versión aproximada
generada cada vez destruye justo eso.

Si el cliente no tiene logo, es un encargo de identidad — no un asset de esta fase.

## Relación con `browser-agent/agents/davinci.py`

Ese fichero ya implementa la generación por API: Flux (BFL), Ideogram, Recraft y
Stability, 586 líneas que llevaban meses escritas y sin usar.

**No se copia aquí**, a propósito: está acoplado a Vektrun Desk (lee
`/var/www/ksi-finance/backend/.env`), a Google Drive y a `anthropic`+`httpx`+`jwt`+
`googleapiclient`, y no tiene CLI. Este camino gratuito es **stdlib puro**; solo
`--budget` delega en él.

**Los proveedores son de `tools.json`, no suyos.** Ese fichero tiene su propio
mini-catálogo interno, y tener dos listas de proveedores es exactamente el bug que
originó `brand-kit` — tokens divergiendo entre módulos porque cada uno escribía los
suyos — reproducido en otra capa. `tools.json` manda.

## La fase A (vídeo) sigue bloqueada, pero hay salida

No hay proveedor de vídeo decidido. Mientras tanto, el catálogo ofrece dos caminos que
**no cuestan nada**:

- **Pexels** — vídeo libre, suficiente para un fondo en loop.
- **Remotion** — vídeo programático con React, renderizado en local: determinista, sin coste por segundo, y encaja con el brand kit porque al final es CSS. No sirve para fotorrealismo. *Verificar su licencia antes de usarlo con cliente.*

## Antipatrones

- **NO** pasar `--budget` sin un sí explícito del SAdmin
- **NO** generar logos
- **NO** dar por buena una alternativa gratuita sin leer su límite · ComfyUI sin GPU no existe
- **NO** entregar a cliente un asset con licencia `unclear` sin comprobarla
- **NO** duplicar la lista de proveedores · vive en `tools.json`

## Ver también

- `frame` · fase F produce el plan, fase M consume los assets
- `toolbox` · de donde salen las herramientas y sus costes
- `brand-kit` · el `voice` del kit debe entrar en los prompts de imagen
