---
name: tweaks
description: "Inyecta en una página ya generada un panel de controles sobre las variables del brand kit. Mover un control repinta al instante, sin generar nada y sin coste. Cuando convence, se copia el JSON de vuelta al kit. Trigger words: 'tweaks', 'panel de ajustes', 'probar colores', 'el azul más oscuro', 'ajustar la paleta', 'sliders'."
---

# tweaks — iterar el color sin pagar una generación

## El problema que resuelve

Veinte mensajes de *"el azul un poco más oscuro"* cuestan veinte regeneraciones de la
página entera. Es, con diferencia, lo más caro de todo el método — más que el one-shot
inicial. Y no hace falta: cambiar un color no requiere un modelo, requiere cambiar una
variable CSS.

Con este panel esas veinte iteraciones cuestan **cero**.

## Uso

```bash
python3 build_panel.py pagina.html --kit ../brand-kit/kits/vektrun-suite.json \
    -o pagina-tweaks.html
```

Abre el resultado, mueve, y cuando convenza pulsa **Copiar JSON**: te lleva al
portapapeles **solo lo que has cambiado**, listo para pegar en el kit.

El kit sigue siendo la única fuente de verdad. El panel es un banco de pruebas, no un
sitio donde vivan los valores.

## Qué toca y qué no

| Sí | No |
|---|---|
| colores de la paleta y de estado | la estructura |
| los seis tonos de gráfico | el copy |
| radios | el layout |

Cambiar cualquier cosa de la columna derecha **es una generación**, y para eso está
`frame`. Si te descubres queriendo mover un bloque, cierra el panel y vuelve a la fase F.

## Dos cosas que hay que saber, porque no son obvias

**1. Un `<canvas>` no reacciona a que cambie una variable CSS.** Chart.js lee el token
cuando se construye y no se entera de nada después. Se descubrió probando: se cambió
`--chart-1` y la línea seguía azul.

La página tiene que exponer su repintado:

```js
window.__vktRepaint = pintar;   // los 3 dashboards ya lo hacen
```

El panel lo llama tras cada cambio si existe. Sin eso, el CSS se actualiza y los
gráficos no — y el resultado es una página a medias que induce a error.

**2. Los canales `-rgb` van detrás del color.** El generador emite cada color dos veces:
el hex y sus canales sueltos, porque Tailwind los necesita para calcular `bg-x/10`. Si
el panel cambiara solo el hex, todo lo que lleve opacidad se quedaría con el color
viejo. El panel actualiza los dos.

## Antipatrones

- **NO** dejar los valores viviendo en el panel · si convence, va al kit; si no, se descarta
- **NO** usarlo para cambiar estructura o copy · eso es una generación
- **NO** entregar la página con el panel dentro · se genera un fichero aparte (`-tweaks.html`)
- **NO** ajustar a ojo un color que va a llevar texto encima · pásalo por `check_contrast.py` antes de fijarlo en el kit

## Ver también

- `brand-kit` · donde acaban los valores · `check_contrast.py` antes de fijarlos
- `frame` · para lo que el panel no puede tocar
- `roi` · `kanban` · `metas` · exponen `__vktRepaint`, así que sus gráficos siguen al panel
