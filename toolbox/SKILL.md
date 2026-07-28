---
name: toolbox
description: "Catálogo consultable de herramientas de producción visual (imagen, vídeo, diseño, hosting) con coste por unidad, licencia del output y par gratis/pago. Política: gratis por defecto, de pago solo si el humano lo autoriza. Trigger words: 'toolbox', 'con qué genero', 'qué herramienta uso', 'alternativa gratis', 'cuánto cuesta generar', 'catálogo de herramientas'."
---

# toolbox — con qué produzco esto, cuánto cuesta y de quién es el resultado

## Objetivo

Que la elección de herramienta sea **una consulta a un fichero**, no un recuerdo. Y que
la regla de gasto se cumpla sola.

## La regla

> **Gratis por defecto. Nunca se gasta un euro sin que el SAdmin lo pida.**

No está solo escrita aquí — está mecanizada en tres capas, y las tres hacen falta:

1. **Datos.** `free.available`, `paid.entry_price`, `output.license`.
2. **Comportamiento del binario.** `query_tools.py` filtra a gratuitas **por defecto**. Para ver las de pago hay que escribir `--include-paid`. Cumplir es más fácil que incumplir.
3. **Puerta.** La **puerta 1** de `frame` no pasa si el plan usa algo de pago sin el importe escrito y un sí explícito.

Cuando lo gratuito no dé la talla: **decir cuánto costaría la de pago y qué mejoraría**, y
esperar. No decidir por el SAdmin.

### Y dentro de lo de pago: la mejor y más económica primero

El orden **no** es por prestigio. Entre las de pago manda el **coste por unidad**, porque
ordenar por calidad ponía delante opciones de referencia caras y dejaba atrás la que hace
el mismo trabajo por una fracción — Higgsfield a $0,025 la imagen salía por detrás de
alternativas que cobran mucho más.

Lo único que aparta a una opción barata es que sea **floja**: `acceptable` y `weak` van al
final aunque salgan a céntimos, porque barato y que no sirva no es un ahorro.

## Uso

```bash
python3 query_tools.py --need logo                    # solo gratuitas
python3 query_tools.py --need logo --include-paid     # tras autorización
python3 query_tools.py --need video --commercial      # descarta licencias no aptas para cliente
python3 query_tools.py --category video-gen
python3 query_tools.py --validate                     # integridad del catálogo
python3 query_tools.py --format md -o TOOLS.md        # tabla legible en un PR
```

`--need` busca en el campo `needs` de cada herramienta: `logo`, `imagen`, `video`,
`hero`, `landing`, `deploy`, `tipografia`, `vector`, `voz`, `presentacion`,
`referencia-visual`, `screenshot`, `editar-foto`…

## Los códigos de salida son un contrato

| Código | Significa | Qué hacer |
|---|---|---|
| `0` | hay candidata gratuita | usarla, sin preguntar |
| `3` | **no hay gratuita** | **parar y preguntar**, con el importe delante |
| `4` | catálogo obsoleto (>180 días) | usarla, pero decir "precio de hace N días, conviene verificar" |
| `5` | licencia incompatible | la gratuita existe pero su output no vale para un cliente |
| `2` | error de uso o catálogo inválido | arreglar el catálogo |

## Los cuatro campos que deciden

Un catálogo de herramientas no es una lista de nombres. Lo que hace falta saber para
elegir es:

- **`output.license`** — de quién es el resultado. `non-commercial-free-tier` significa que **el tier gratuito no sirve para uso comercial** por buena que sea la salida. Sin este campo, "gratis por defecto" genera responsabilidad legal. Casos reales en el catálogo: ElevenLabs, Suno, Gamma, y el plan hobby de Vercel.

  > **"Interno" y "no comercial" no son lo mismo.** Todo el trabajo actual es interno —
  > MANNY (Manny Emprendimientos SL) y TPLUS (Trastero Plus SL) son empresas del propio
  > SAdmin, no clientes de terceros. Pero **son empresas**: una landing que anuncia sus
  > pisos o una locución que vende su servicio es **uso comercial**, aunque no haya un
  > tercero de por medio. Lo que decae es el marco de "entregable a cliente externo", no
  > la licencia.
  >
  > `--commercial` se pasa cuando el resultado **sostiene una actividad de negocio**.
  > Sin el flag quedan los usos que de verdad no lo son: prototipos, pruebas y pantallas
  > internas que no se publican.
- **`paid.unit_costs[]`** — coste por unidad **con su spec**. "Higgsfield $50" no es accionable; "GPT Image 2 low 1K = 0,5 créditos = $0,025" sí.
- **`access[]`** — `api`/`cli`/`mcp` significa que una skill puede *ejecutarla*; `web-manual` significa que solo puede *instruir* al humano.
- **`verified_on`** — es a `tools.json` lo que `derived_from` es a `brand-kit.json`. Sin él, en seis meses el catálogo miente con confianza.

Y **`free_paid_pair`**, que es lo que una tabla plana no puede expresar: el par
gratis/pago es una **relación entre entradas**, no una columna.

## Fiabilidad de los datos

Cada entrada lleva `status`:

- **`verified`** — comprobado en esta máquina o en este repo.
- **`reported`** — lo dice el KB de Imperio, sin comprobar contra el proveedor.
- **`unverified`** — de fuera del KB, por conocimiento general.

El grueso de los precios viene de material de marketing de una comunidad de pago, que
además cita cifras sin respaldo. **Son orden de magnitud, no tarifa.** Si un importe va a
condicionar una decisión, verifícalo antes.

## Registro de gasto

Cada llamada de pago autorizada se anota en `spend.jsonl` (append-only):

```json
{"date":"2026-07-28","tool":"kie-ai","units":12,"cost_usd":1.08,"authorized_by":"SAdmin","context":"hero landing acme"}
```

Sin este registro, "nunca gasto sin pedirlo" es una afirmación **inverificable**. Vive
**fuera del repo** (`$VEKTRUN_SPEND_LOG`, por defecto `_TEMP/`), porque este repo es
público.

## Mantenimiento

Se edita **a mano**, en un PR. Nada de scraper de precios: los proveedores cambian de
página cada trimestre y mantener el scraper cuesta más que actualizar 54 entradas dos
veces al año. `TOOLS.md` se regenera para que el diff del PR se lea como una tabla.

Al añadir una herramienta: `verified_on` de hoy, `status` honesto, y `needs` pensado —
si no está en `needs`, no aparecerá cuando haga falta.

## Antipatrones

- **NO** escribir precios en la prosa de un SKILL.md · quedan inmantenibles al día siguiente
- **NO** pasar `--include-paid` sin un sí explícito · es justo la regla que esta skill existe para hacer cumplir
- **NO** usar un tier gratuito con licencia no comercial en trabajo de cliente · para eso está `--commercial`
- **NO** convertir esto en una base de datos · fichero versionado, revisable en un PR
- **NO** dar por buena una alternativa gratuita sin mirar su `quality.tier` y su `limit` · gratis y suficiente no son lo mismo

## Ver también

- `frame` · lo consulta en la fase F y lo hace cumplir en la puerta 1
- `davinci` · generación de imagen, lee sus proveedores de aquí
- `brand-kit` · mismo criterio de procedencia (`derived_from` ↔ `verified_on`)
