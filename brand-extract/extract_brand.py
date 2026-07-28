#!/usr/bin/env python3
"""Extrae un brand-kit desde la web viva de un cliente. Solo stdlib.

    python3 extract_brand.py https://cliente.com --slug cliente -o kit.json

Qué hace: baja el HTML, sigue las hojas de estilo y lee las custom properties de
`:root`. Para cualquier web moderna (Tailwind v4, shadcn) esa es la mejor fuente
que existe — publican literalmente `--primary`, `--radius`, `--background`.

Qué NO hace, a propósito:

  · No inventa `primary`. No existe una propiedad CSS llamada "primary": si la web
    no la declara, el programa propone CANDIDATOS y decide un humano.
  · No extrae `spacing`. Es histogramable en teoría, pero las webs reales dan 13px
    y 27px. Meter eso en un kit lo ensucia para siempre.
  · No adivina `semantic`. Esos colores viven detrás del login, no en la home.

Cada campo sale con su `confidence`. `build_tokens.py` se niega a generar si un rol
obligatorio tiene confianza `none`, así que la entrevista guiada tiene que rellenar
los huecos antes de que el kit sirva para nada.

ÉTICA: extraer la marca del PROPIO cliente, a petición suya, es legítimo. Copiar la
de un competidor para vendérsela a otro, no.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from datetime import date
from pathlib import Path

UA = "Mozilla/5.0 (compatible; VektrunBrandExtract/1.0)"
TIMEOUT = 20

# --var: valor;  dentro de cualquier bloque
VAR = re.compile(r"--([a-zA-Z0-9-]+)\s*:\s*([^;}]+)[;}]")
HEX = re.compile(r"^#[0-9a-fA-F]{3,8}$")
LINK_CSS = re.compile(r"""<link[^>]+rel=["']?stylesheet["']?[^>]*>""", re.I)
HREF = re.compile(r"""href=["']([^"']+)["']""", re.I)
STYLE_TAG = re.compile(r"<style[^>]*>(.*?)</style>", re.I | re.DOTALL)
GOOGLE_FONTS = re.compile(r"""fonts\.googleapis\.com/css2?\?([^"'>]+)""", re.I)
FONT_FAMILY = re.compile(r"font-family\s*:\s*([^;}]+)", re.I)
THEME_COLOR = re.compile(r"""<meta[^>]+name=["']theme-color["'][^>]+content=["']([^"']+)["']""", re.I)


def bajar(url: str) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        raw = r.read()
    for enc in ("utf-8", "latin-1"):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode("utf-8", "replace")


def recoger_css(url: str, html: str, max_hojas: int = 6) -> str:
    """CSS embebido + las primeras hojas externas."""
    trozos = STYLE_TAG.findall(html)
    for tag in LINK_CSS.findall(html)[:max_hojas]:
        m = HREF.search(tag)
        if not m:
            continue
        href = urllib.parse.urljoin(url, m.group(1))
        if "fonts.googleapis" in href:
            continue
        try:
            trozos.append(bajar(href))
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, OSError) as e:
            print(f"[extract] ⚠️  no pude bajar {href}: {e}", file=sys.stderr)
    return "\n".join(trozos)


# ── mapeo de nombres de variable a roles del kit ─────────────────────────────
# Un mismo rol se llama distinto en cada sistema. Estos son los nombres reales
# que usan Tailwind v4 y shadcn, que es lo que se encuentra ahí fuera.
ALIAS = {
    "bg":          ["background", "bg", "color-bg", "body-bg", "background-color"],
    "fg":          ["foreground", "fg", "color-fg", "text", "body-color", "color-text"],
    "surface":     ["card", "surface", "color-surface", "panel", "popover"],
    "surface-alt": ["muted", "surface-alt", "secondary-bg", "accent-bg", "color-surface-alt"],
    "border":      ["border", "color-border", "divider", "input"],
    "primary":     ["primary", "color-primary", "brand", "accent-color"],
    "secondary":   ["secondary", "color-secondary"],
    "accent":      ["accent", "color-accent"],
    "fg-muted":    ["muted-foreground", "fg-muted", "color-fg-muted", "text-muted", "text-secondary"],
}


def _color(valor: str) -> str | None:
    v = valor.strip().strip('"\'')
    return v if HEX.match(v) else None


def extraer_vars(css: str) -> dict[str, str]:
    return {n.lower(): v.strip() for n, v in VAR.findall(css)}


def mapear_colores(variables: dict[str, str]) -> tuple[dict, dict]:
    colores, conf = {}, {}
    for rol, nombres in ALIAS.items():
        for nombre in nombres:
            if nombre in variables:
                c = _color(variables[nombre])
                if c:
                    colores[rol] = c.lower()
                    # El nombre exacto es señal fuerte; un alias, algo menos.
                    conf[f"color.light.{rol}"] = "high" if nombre in (rol, f"color-{rol}") else "medium"
                    break
    return colores, conf


def extraer_radios(variables: dict[str, str]) -> dict:
    radios = {}
    for clave, destino in (("radius-sm", "sm"), ("radius", "md"), ("radius-md", "md"),
                           ("radius-lg", "lg"), ("border-radius", "md")):
        if clave in variables and destino not in radios:
            v = variables[clave].strip()
            if re.match(r"^[\d.]+(px|rem|em)$", v):
                radios[destino] = v
    return radios


def extraer_tipografia(html: str, css: str) -> tuple[dict, dict]:
    """Los <link> a Google Fonts dan el nombre exacto: es la señal más fiable."""
    typo, conf = {}, {}

    familias_gf = []
    for query in GOOGLE_FONTS.findall(html):
        for par in query.split("&"):
            if par.startswith("family="):
                familias_gf.append(urllib.parse.unquote_plus(par[7:].split(":")[0]))

    pila = Counter()
    for fam in FONT_FAMILY.findall(css):
        limpio = fam.strip().strip('"\'')
        if limpio and not limpio.startswith("var("):
            pila[limpio] += 1

    if familias_gf:
        typo["sans"] = f"'{familias_gf[0]}', system-ui, sans-serif"
        conf["typography.sans"] = "high"
        mono = next((f for f in familias_gf if "mono" in f.lower()), None)
        if mono:
            typo["mono"] = f"'{mono}', ui-monospace, monospace"
            conf["typography.mono"] = "high"
    elif pila:
        typo["sans"] = pila.most_common(1)[0][0]
        conf["typography.sans"] = "medium"

    return typo, conf


def candidatos_primary(html: str, variables: dict[str, str], colores: dict) -> list[str]:
    """No hay propiedad CSS 'primary'. Estos son indicios, no una respuesta."""
    cand: list[str] = []
    m = THEME_COLOR.search(html)
    if m and HEX.match(m.group(1).strip()):
        cand.append(m.group(1).strip().lower())
    for nombre in ("primary", "brand", "accent", "color-primary", "link", "ring"):
        if nombre in variables:
            c = _color(variables[nombre])
            if c:
                cand.append(c.lower())
    neutros = {colores.get(k) for k in ("bg", "fg", "surface", "border", "surface-alt")}
    return [c for i, c in enumerate(cand) if c not in neutros and c not in cand[:i]]


def construir(url: str, slug: str, html: str, css: str) -> dict:
    variables = extraer_vars(css)
    colores, conf = mapear_colores(variables)
    typo, conf_t = extraer_tipografia(html, css)
    conf.update(conf_t)
    radios = extraer_radios(variables)

    sin_resolver: list[str] = []

    if "primary" not in colores:
        cands = candidatos_primary(html, variables, colores)
        if cands:
            colores["primary"] = cands[0]
            conf["color.light.primary"] = "medium"
            sin_resolver.append(
                "primary es una CONJETURA. Candidatos por orden: "
                + ", ".join(cands[:3]) + ". Confírmalo con el cliente antes de usarlo."
            )
        else:
            conf["color.light.primary"] = "none"
            sin_resolver.append("no se pudo inferir `primary`: hay que preguntarlo.")

    for rol in ("bg", "fg", "surface", "fg-muted", "border"):
        if rol not in colores:
            conf[f"color.light.{rol}"] = "none"
            sin_resolver.append(f"falta el rol obligatorio `{rol}`.")

    if not typo:
        conf["typography.sans"] = "none"
        sin_resolver.append("no se detectó tipografía.")
    if not radios:
        sin_resolver.append("no se detectaron radios: se usan los del kit por defecto.")

    conf["color.dark"] = "none"
    sin_resolver.append("el tema oscuro no se extrae por CSS estático: hay que renderizar. Falta.")
    conf["semantic"] = "none"
    sin_resolver.append("los colores de estado viven detrás del login, no en la home. Faltan.")
    conf["focus"] = "none"
    sin_resolver.append("el anillo de foco exige tabular por la página con un navegador. Falta.")

    return {
        "$schema": "../schema.json",
        "meta": {
            "name": slug.replace("-", " ").title(),
            "slug": slug,
            "version": "0.1.0",
            "visibility": "private",
            "derived_from": f"extracción CSS estática de {url}",
            "notes": [
                "GENERADO por brand-extract. Kit INCOMPLETO hasta que un humano cierre",
                "los huecos de `extraction.unresolved`. build_tokens.py se niega a",
                "generar mientras haya un rol obligatorio con confianza `none`."
            ]
        },
        "extraction": {
            "source_url": url,
            "extracted_on": date.today().isoformat(),
            "method": "static-css",
            "confidence": conf,
            "unresolved": sin_resolver
        },
        "typography": typo or {"sans": "system-ui, sans-serif"},
        "radius": radios or {"sm": "4px", "md": "8px", "lg": "12px"},
        "color": {"light": colores}
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="web viva → borrador de brand-kit")
    ap.add_argument("url")
    ap.add_argument("--slug", required=True, help="identificador del cliente, en kebab-case")
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()

    url = args.url if args.url.startswith("http") else "https://" + args.url
    try:
        html = bajar(url)
    except Exception as e:
        sys.exit(f"[extract] ERROR: no pude bajar {url}: {e}")

    css = recoger_css(url, html)
    if not css.strip():
        print("[extract] ⚠️  no encontré CSS legible. Si la web pinta los estilos con",
              file=sys.stderr)
        print("           JavaScript, hace falta el camino con navegador.", file=sys.stderr)

    kit = construir(url, args.slug, html, css)
    salida = json.dumps(kit, ensure_ascii=False, indent=2)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(salida + "\n", encoding="utf-8")
        print(f"[extract] ✅ {args.output}", file=sys.stderr)
    else:
        print(salida)

    n = len(kit["extraction"]["unresolved"])
    print(f"\n[extract] {len(kit['color']['light'])} color(es) · {n} hueco(s) sin resolver:",
          file=sys.stderr)
    for h in kit["extraction"]["unresolved"]:
        print(f"    · {h}", file=sys.stderr)
    print("\n[extract] Siguiente paso: entrevista guiada para cerrarlos (ver SKILL.md).",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
