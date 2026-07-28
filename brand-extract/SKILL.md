---
name: brand-extract
description: "Crea el brand-kit de un cliente: extrayéndolo de su web viva (paleta, tipografías, radios desde el CSS) o por entrevista guiada cuando no hay web. Marca la confianza campo a campo y no deja compilar un kit incompleto. Trigger words: 'brand-extract', 'extraer marca', 'kit del cliente', 'sacar la paleta de', 'crear brand kit', 'identidad del cliente'."
---

# brand-extract — el kit del cliente, sin inventárselo

## Objetivo

Que trabajar para un cliente nuevo empiece con **su** identidad, no con la nuestra. Y
que quede escrito qué se observó y qué se supuso, porque un kit inventado y uno extraído
del código real no merecen la misma confianza.

Está separada de `brand-kit` a propósito: **`brand-kit` es stdlib puro y sirve para el
CI**. Esta necesita red. Mezclarlas destruiría la mejor propiedad de la primera.

## Regla ética, antes que nada

Extraer la marca **del propio cliente, a petición suya**, es legítimo.
Copiar la de un competidor para vendérsela a otro, **no**. El material de origen sugiere
justo eso ("copio su web y le ofrezco el rediseño"); aquí no se hace.

## Camino A · desde la web viva (por defecto, sin dependencias)

```bash
python3 extract_brand.py https://cliente.com --slug cliente \
    -o ~/vault/DRV/CORP/<ENTIDAD>/_MEDIA/brand-kit.json
```

Baja el HTML, sigue las hojas de estilo y lee las custom properties de `:root`. Para
cualquier web moderna **esa es la mejor fuente que existe**: Tailwind v4 y shadcn
publican literalmente `--primary`, `--radius`, `--background`, `--border`. No es un
apaño por no tener navegador — es el sitio donde el dato está limpio.

### Qué sale fiable, y qué está prohibido adivinar

| Fiable | De dónde |
|---|---|
| tipografías | el `<link>` a Google Fonts da nombre y pesos exactos |
| `bg`, `fg`, `surface`, `surface-alt`, `border` | custom properties, por sus alias reales |
| `radius` | `--radius`, `--radius-sm`, `--radius-lg` |

| Prohibido adivinar | Qué se hace en su lugar |
|---|---|
| **`primary`** | **No existe una propiedad CSS llamada "primary".** Si la web no la declara, el programa reúne indicios (`theme-color`, `--brand`, `--link`, `--ring`), **propone los tres mejores candidatos** y decide un humano. Techo de confianza: `medium`. Nunca se auto-elige en silencio. |
| `semantic.*` | Viven detrás del login, no en una home de marketing. Confianza `none`. |
| `color.dark` | No sale del CSS estático: hace falta renderizar. Confianza `none`. |
| `focus` | Exige tabular por la página con un navegador. Confianza `none`. |
| **`spacing`** | **Trampa: no se extrae.** Es histogramable en teoría, pero las webs reales dan 13px y 27px y eso ensucia el kit para siempre. Se usa la escala de 4px. |
| logo | Se **descarga** (`link[rel~=icon]`, `og:image`, el `<img>` mayor del header). **Nunca se regenera.** |

### El bloque `extraction`

Todo kit extraído lo lleva, y es lo que separa un kit honesto de uno inventado:

```json
"extraction": {
  "source_url": "https://cliente.com",
  "extracted_on": "2026-07-28",
  "method": "static-css",
  "confidence": { "typography.sans": "high", "color.light.primary": "medium", "color.dark": "none" },
  "unresolved": ["el tema oscuro no se extrae por CSS estático", "..."]
}
```

**`build_tokens.py` se niega a compilar** mientras un rol obligatorio tenga confianza
`none`. No es un aviso: es un portón. Obliga a que la entrevista cierre los huecos antes
de que el kit sirva para nada.

## Camino B · con navegador (opcional)

Añade lo que el CSS estático no puede dar: estilos computados, **tema oscuro** (re-render
con `prefers-color-scheme: dark`) y **anillo de foco** (tabular por la página y leer el
`outline` del elemento activo).

Requiere `pip install playwright` en un venv. **El navegador ya está cacheado** en
`~/.cache/ms-playwright/chromium-1228`, así que no hay que descargarlo.

Si al tabular no aparece nunca un foco visible, eso **no es un fallo de la extracción**:
es un hueco de accesibilidad en la web del cliente. Merece decírselo.

## Camino C · entrevista guiada (cuando no hay web)

Es lo habitual en este grupo: los seis `DRV/CORP/{MSN,MAN,PWF,TPL,KUG,TSC}/_MEDIA/`
están **vacíos**. No hay manual de marca de ninguna entidad.

Guion, en este orden:

1. **Dominio y tono.** ¿A qué se dedica? ¿Cómo quiere sonar? ¿Qué le da grima?
2. **Tres referencias visuales.** Enlaces o capturas de webs que le gustan. Sin referencia, el modelo cae en su estética por defecto y todo sale igual.
3. **¿Claro, oscuro o los dos?** Si son los dos, hay que declarar ambos temas completos.
4. **Primary.** Generar 4 candidatos, renderizarlos como muestras y **enseñárselos**. Elegir con nombres de color por escrito nunca funciona.
5. **Confirmar tipografía** entre 2-3 opciones de Google Fonts, para que se pueda auto-hospedar.
6. **Cerrar los estados**: qué es un éxito, un aviso y un error en su producto.

Sale con `derived_from: "entrevista guiada <fecha>"` y toda la confianza en `human`. Eso
es honesto: no está observado, pero tampoco improvisado — lo dijo una persona.

## Dónde vive cada kit

```
brand-kit/kits/                                  ← SOLO kits publicables
  vektrun-suite.json                             (meta.visibility: "public")

~/vault/DRV/CORP/<ENTIDAD>/_MEDIA/brand-kit.json ← entidades y clientes  (private)
```

**Este repo es MIT y público.** Un kit ahí publica la paleta de la empresa, y si es de un
tercero además señala la relación comercial.

Con todo el trabajo interno (MANNY, TPLUS y demás entidades del grupo son empresas del
propio SAdmin) el segundo motivo decae, pero **el primero no**: la identidad visual de
`Manny Emprendimientos SL` o `Trastero Plus SL` en un repo público sigue siendo material
corporativo expuesto sin decidirlo. `scripts/validate_skills.py` **falla** si aparece un
kit sin `visibility: public` — y el valor por defecto es `private`, así que olvidarse del
campo no sirve de vía de escape.

## Cómo se elige el kit activo

Por precedencia, y **nunca con estado global** (un fichero "kit activo" dentro de la skill
instalada se escribiría en el repo si está enlazada por symlink):

1. `--kit <ruta>` explícito
2. `$VEKTRUN_BRAND_KIT`
3. `./brand-kit.json` en la raíz del proyecto — el proyecto es dueño de su kit
4. `./.vektrun/brand-kit.json`
5. slug nombrado en la conversación → `kits/<slug>.json` o `DRV/CORP/<E>/_MEDIA/`
6. si hay **exactamente uno**, ese

Si hay varios y nada ha resuelto: **preguntar, no adivinar.** Generar la suite entera con
el kit del cliente equivocado es un error caro y silencioso.

## Antipatrones

- **NO** rellenar un rol con confianza `none` para que compile · para eso está la entrevista
- **NO** elegir `primary` sin enseñar muestras · el nombre de un color no basta
- **NO** extraer `spacing` · las webs reales lo tienen sucio
- **NO** regenerar el logo · se importa, siempre
- **NO** commitear un kit privado · el CI lo bloquea, pero no lo intentes
- **NO** extraer la marca de un competidor

## Ver también

- `brand-kit` · consume lo que esta produce · el generador y el `--check`
- `frame` · fase F, donde el `voice` del kit entra en el prompt
- `toolbox` · mismo criterio de procedencia (`verified_on` ↔ `derived_from`)
