#!/usr/bin/env python3
"""Panel de mandos sobre las variables del brand kit. Cero llamadas al LLM.

    python3 build_panel.py pagina.html --kit ../brand-kit/kits/vektrun-suite.json \
        -o pagina-tweaks.html

Inyecta en una página ya generada un panel flotante con un control por variable.
Mover un control repinta la página **al instante**, sin generar nada: la variable
CSS cambia y el navegador rehace el estilo.

Por qué existe: iterar el color dentro del generador es lo más caro que hay. Veinte
mensajes de "el azul un poco más oscuro" cuestan veinte regeneraciones de la página
entera. Con esto cuestan cero, y cuando el resultado convence se copia el JSON de
vuelta al kit — que sigue siendo la única fuente de verdad.

Lo que el panel NO hace: cambiar la estructura, el copy ni el layout. Eso es una
generación, y para eso está `frame`.

Sin dependencias externas.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

VAR_DECL = re.compile(r"--([a-zA-Z0-9-]+)\s*:\s*([^;]+);")
HEX = re.compile(r"^#[0-9a-fA-F]{3,8}$")
LONGITUD = re.compile(r"^([\d.]+)(px|rem|em)$")

# Variables que no tiene sentido tocar a mano desde un panel.
IGNORAR = re.compile(r"-rgb$")


def variables_del_kit(kit: dict) -> list[dict]:
    """Qué controles se ofrecen, agrupados como los piensa una persona."""
    controles: list[dict] = []

    for rol, valor in kit["color"]["light"].items():
        controles.append({"var": f"--color-{rol}", "tipo": "color",
                          "valor": valor, "grupo": "Color"})

    for rol, par in kit.get("semantic", {}).get("light", {}).items():
        controles.append({"var": f"--color-{rol}", "tipo": "color",
                          "valor": par["fg"], "grupo": "Estados"})
        controles.append({"var": f"--color-{rol}-bg", "tipo": "color",
                          "valor": par["bg"], "grupo": "Estados"})

    chart = kit.get("chart", {}).get("light", {})
    for i, hexval in enumerate(chart.get("categorical", []), 1):
        controles.append({"var": f"--chart-{i}", "tipo": "color",
                          "valor": hexval, "grupo": "Gráficos"})

    for nombre, valor in kit.get("radius", {}).items():
        m = LONGITUD.match(valor)
        if m:
            controles.append({"var": f"--radius-{nombre}", "tipo": "longitud",
                              "valor": valor, "num": float(m.group(1)),
                              "unidad": m.group(2), "grupo": "Forma"})

    return [c for c in controles if not IGNORAR.search(c["var"])]


PANEL_CSS = """
#vkt-tweaks{position:fixed;top:12px;right:12px;z-index:2147483647;width:290px;
 max-height:calc(100vh - 24px);overflow:auto;background:#fff;color:#14181f;
 border:1px solid #d5dae1;border-radius:10px;box-shadow:0 8px 28px rgba(0,0,0,.22);
 font:13px/1.45 system-ui,sans-serif}
#vkt-tweaks[hidden]{display:none}
#vkt-tweaks h3{margin:0;padding:10px 12px;font-size:12px;text-transform:uppercase;
 letter-spacing:.06em;border-bottom:1px solid #d5dae1;display:flex;
 justify-content:space-between;align-items:center}
#vkt-tweaks .g{padding:8px 12px;border-bottom:1px solid #eef1f5}
#vkt-tweaks .g > b{display:block;font-size:11px;color:#5b6472;margin-bottom:6px}
#vkt-tweaks label{display:flex;align-items:center;gap:8px;margin:3px 0}
#vkt-tweaks label span{flex:1;font-size:11px;font-family:ui-monospace,monospace;
 overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
#vkt-tweaks input[type=color]{width:30px;height:22px;padding:0;border:1px solid #d5dae1;
 border-radius:4px;background:none;cursor:pointer}
#vkt-tweaks input[type=range]{width:96px}
#vkt-tweaks .val{font-size:10px;color:#5b6472;min-width:38px;text-align:right}
#vkt-tweaks .acc{padding:10px 12px;display:flex;gap:6px}
#vkt-tweaks button{flex:1;padding:6px;font:inherit;font-size:11px;cursor:pointer;
 border:1px solid #d5dae1;border-radius:6px;background:#f7f8fa}
#vkt-tweaks button:hover{background:#eef1f5}
#vkt-abrir{position:fixed;top:12px;right:12px;z-index:2147483646;padding:6px 10px;
 font:12px system-ui,sans-serif;cursor:pointer;border:1px solid #d5dae1;
 border-radius:6px;background:#fff;color:#14181f;box-shadow:0 2px 8px rgba(0,0,0,.15)}
@media print{#vkt-tweaks,#vkt-abrir{display:none!important}}
"""

PANEL_JS = """
(function(){
  var C = %%CONTROLES%%;
  var raiz = document.documentElement;
  var inicial = {};
  C.forEach(function(c){ inicial[c.var] = c.valor; });

  function set(v, valor){
    raiz.style.setProperty(v, valor);
    // El CSS se repinta solo; un <canvas> no. Si la página expone su repintado
    // (los dashboards lo hacen), se lo pedimos.
    if (typeof window.__vktRepaint === 'function') window.__vktRepaint();
  }

  // Los canales sueltos tienen que seguir al color, o Tailwind pintaría el alfa
  // con el valor viejo y la página quedaría a medias.
  function canales(hex){
    var h = hex.replace('#','');
    if (h.length === 3) h = h.split('').map(function(c){return c+c;}).join('');
    return [0,2,4].map(function(i){ return parseInt(h.substr(i,2),16); }).join(' ');
  }
  function aplicarColor(v, hex){
    set(v, hex);
    if (getComputedStyle(raiz).getPropertyValue(v + '-rgb')) set(v + '-rgb', canales(hex));
  }

  var grupos = {};
  C.forEach(function(c){ (grupos[c.grupo] = grupos[c.grupo] || []).push(c); });

  var html = '<h3>Tweaks <span style="font-weight:400;font-size:10px">sin coste</span></h3>';
  Object.keys(grupos).forEach(function(g){
    html += '<div class="g"><b>' + g + '</b>';
    grupos[g].forEach(function(c, i){
      var id = 'vkt_' + g + '_' + i;
      if (c.tipo === 'color') {
        html += '<label><span title="' + c.var + '">' + c.var.replace(/^--(color|chart)-/, '') +
                '</span><input type="color" id="' + id + '" value="' + c.valor + '"></label>';
      } else {
        html += '<label><span title="' + c.var + '">' + c.var.replace(/^--radius-/, 'radius ') +
                '</span><input type="range" id="' + id + '" min="0" max="32" step="1" value="' +
                c.num + '"><i class="val" id="' + id + '_v">' + c.valor + '</i></label>';
      }
    });
    html += '</div>';
  });
  html += '<div class="acc"><button id="vkt_reset">Deshacer</button>' +
          '<button id="vkt_copy">Copiar JSON</button>' +
          '<button id="vkt_hide">Ocultar</button></div>';

  var panel = document.createElement('div');
  panel.id = 'vkt-tweaks'; panel.innerHTML = html;
  document.body.appendChild(panel);

  var abrir = document.createElement('button');
  abrir.id = 'vkt-abrir'; abrir.textContent = '⚙ Tweaks'; abrir.hidden = true;
  document.body.appendChild(abrir);

  Object.keys(grupos).forEach(function(g){
    grupos[g].forEach(function(c, i){
      var el = document.getElementById('vkt_' + g + '_' + i);
      if (c.tipo === 'color') {
        el.addEventListener('input', function(){ aplicarColor(c.var, el.value); });
      } else {
        var out = document.getElementById('vkt_' + g + '_' + i + '_v');
        el.addEventListener('input', function(){
          var v = el.value + c.unidad; set(c.var, v); out.textContent = v;
        });
      }
    });
  });

  document.getElementById('vkt_reset').addEventListener('click', function(){
    C.forEach(function(c){
      raiz.style.removeProperty(c.var);
      raiz.style.removeProperty(c.var + '-rgb');
    });
    // Recargar devuelve también los controles a su valor de origen; hacerlo a
    // mano sería repetir lo que el navegador ya sabe hacer.
    location.reload();
  });

  document.getElementById('vkt_copy').addEventListener('click', function(){
    // Solo lo que ha cambiado: pegar el kit entero enterraría el cambio real.
    var d = {};
    C.forEach(function(c){
      var ahora = raiz.style.getPropertyValue(c.var).trim();
      if (ahora && ahora !== inicial[c.var]) d[c.var] = ahora;
    });
    var txt = Object.keys(d).length
      ? JSON.stringify(d, null, 2)
      : '// nada cambiado todavía';
    navigator.clipboard.writeText(txt).then(function(){
      var b = document.getElementById('vkt_copy'); var t = b.textContent;
      b.textContent = Object.keys(d).length ? '¡copiado!' : 'sin cambios';
      setTimeout(function(){ b.textContent = t; }, 1400);
    });
  });

  function alternar(v){ panel.hidden = !v; abrir.hidden = v; }
  document.getElementById('vkt_hide').addEventListener('click', function(){ alternar(false); });
  abrir.addEventListener('click', function(){ alternar(true); });
})();
"""


def inyectar(html: str, controles: list[dict]) -> str:
    js = PANEL_JS.replace("%%CONTROLES%%", json.dumps(controles, ensure_ascii=False))
    bloque = f"\n<style>{PANEL_CSS}</style>\n<script>{js}</script>\n"
    if "</body>" in html:
        return html.replace("</body>", bloque + "</body>", 1)
    return html + bloque


def main() -> int:
    ap = argparse.ArgumentParser(description="panel de tweaks sobre una página generada")
    ap.add_argument("pagina", type=Path)
    ap.add_argument("--kit", type=Path, required=True)
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()

    for p in (args.pagina, args.kit):
        if not p.exists():
            sys.exit(f"[tweaks] ERROR: no existe {p}")

    kit = json.loads(args.kit.read_text(encoding="utf-8"))
    html = args.pagina.read_text(encoding="utf-8")

    if "--color-" not in html and 'rel="stylesheet"' not in html:
        print("[tweaks] ⚠️  la página no trae variables del kit dentro. El panel se "
              "inyecta igual, pero no habrá nada que mover.", file=sys.stderr)

    controles = variables_del_kit(kit)
    salida = inyectar(html, controles)

    destino = args.output or args.pagina.with_name(args.pagina.stem + "-tweaks.html")
    destino.write_text(salida, encoding="utf-8")
    print(f"[tweaks] ✅ {destino} · {len(controles)} controles", file=sys.stderr)
    print("[tweaks] Mueve, y cuando convenza: «Copiar JSON» → pégalo en el kit.",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
