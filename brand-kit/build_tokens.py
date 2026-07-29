#!/usr/bin/env python3
"""brand-kit.json → tokens CSS / tailwind.config.js

La fuente de verdad del diseño es un fichero de datos versionado en el repo, no
una subida manual a la nube de nadie. Este generador es la única forma legítima
de producir los tokens: si un módulo los edita a mano, diverge (que es
exactamente lo que pasó entre cortex-books y cortex-bridge).

Uso:
    python3 build_tokens.py kits/vektrun-suite.json                 # CSS a stdout
    python3 build_tokens.py kits/vektrun-suite.json -o src/app.css
    python3 build_tokens.py kits/vektrun-suite.json --format tailwind
    python3 build_tokens.py kits/vektrun-suite.json --check src/app.css

Sin dependencias externas — solo stdlib.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

TAB = "\t"


# ── carga y validación mínima ────────────────────────────────────────────────

REQUIRED_ROLES = (
    "primary", "bg", "surface", "fg", "fg-muted", "border",
)
SEMANTIC_ROLES = ("success", "warning", "error", "info", "neutral")


def load(path: Path) -> dict:
    try:
        kit = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"[brand-kit] ERROR: JSON inválido en {path}: {e}")

    errors: list[str] = []

    if "color" not in kit or "light" not in kit.get("color", {}):
        errors.append("falta 'color.light'")
    else:
        for role in REQUIRED_ROLES:
            if role not in kit["color"]["light"]:
                errors.append(f"falta 'color.light.{role}'")

    # Si hay tema oscuro, debe cubrir exactamente los mismos roles que el claro.
    if "dark" in kit.get("color", {}):
        light_roles = set(kit["color"]["light"])
        dark_roles = set(kit["color"]["dark"])
        for missing in sorted(light_roles - dark_roles):
            errors.append(f"'color.dark.{missing}' falta (el claro sí lo define)")
        for extra in sorted(dark_roles - light_roles):
            errors.append(f"'color.dark.{extra}' sobra (el claro no lo define)")

    for theme, block in kit.get("semantic", {}).items():
        for role, pair in block.items():
            if role not in SEMANTIC_ROLES:
                errors.append(f"semantic.{theme}.{role}: rol desconocido")
            if not isinstance(pair, dict) or "fg" not in pair or "bg" not in pair:
                errors.append(f"semantic.{theme}.{role}: necesita 'fg' y 'bg'")

    # `chart` sigue la misma regla de simetría que `color`, y además las rampas
    # deben tener la MISMA longitud en ambos temas: si el tema oscuro trae una
    # ranura menos, la serie 6 de un gráfico se queda sin color al cambiar de tema.
    chart = kit.get("chart", {})
    if chart:
        if "light" not in chart:
            errors.append("falta 'chart.light'")
        # Solo se exigen sobre el tema claro; lo que falte en el oscuro lo caza la
        # comprobación de simetría de abajo, sin repetir el aviso.
        for req in ("categorical", "grid", "axis"):
            if req not in chart.get("light", {}):
                errors.append(f"falta 'chart.light.{req}'")
        if "light" in chart and "dark" in chart:
            lk, dk = set(chart["light"]), set(chart["dark"])
            for missing in sorted(lk - dk):
                errors.append(f"'chart.dark.{missing}' falta (el claro sí lo define)")
            for extra in sorted(dk - lk):
                errors.append(f"'chart.dark.{extra}' sobra (el claro no lo define)")
            for key in sorted(lk & dk):
                lv, dv = chart["light"][key], chart["dark"][key]
                if isinstance(lv, list) != isinstance(dv, list):
                    errors.append(f"chart.{key}: claro y oscuro no son del mismo tipo")
                elif isinstance(lv, list) and len(lv) != len(dv):
                    errors.append(
                        f"chart.{key}: {len(lv)} tonos en claro y {len(dv)} en oscuro "
                        "— al cambiar de tema una serie se quedaría sin color"
                    )

    # Un kit extraído de una web trae huecos declarados. Compilarlo igualmente
    # produciría tokens con valores inventados y nadie sabría cuáles. Mejor
    # negarse y obligar a que la entrevista los cierre.
    conf = kit.get("extraction", {}).get("confidence", {})
    sin_confianza = [c for c, nivel in conf.items()
                     if nivel == "none" and c.startswith("color.light.")]
    if sin_confianza:
        for c in sin_confianza:
            errors.append(f"{c}: confianza 'none' — el kit está incompleto")

    if errors:
        for e in errors:
            print(f"[brand-kit] ❌ {e}", file=sys.stderr)
        if sin_confianza:
            print("[brand-kit] Este kit viene de una extracción y le faltan roles.",
                  file=sys.stderr)
            print("            Ciérralos con la entrevista guiada (skill brand-extract)",
                  file=sys.stderr)
            print("            antes de generar nada con él.", file=sys.stderr)
        sys.exit(f"[brand-kit] {len(errors)} error(es) en {path}")

    return kit


# ── generación CSS ───────────────────────────────────────────────────────────

def _canales(hexval: str) -> str:
    """#1e3a5f → '30 58 95'.

    Tailwind necesita los canales sueltos para poder calcular `bg-x/10`: con un
    `var()` que contiene un hex no sabe dónde meter el alfa y la clase simplemente
    no existe. Por eso cada color se emite dos veces.
    """
    h = hexval.lstrip("#")
    if len(h) == 3:
        h = "".join(c * 2 for c in h)
    return " ".join(str(int(h[i:i + 2], 16)) for i in (0, 2, 4))

def _vars(kit: dict, theme: str, indent: str) -> list[str]:
    """Bloque de variables para un tema. Sin selector — el llamante lo envuelve."""
    out: list[str] = []
    colors = kit["color"].get(theme, {})
    for role, value in colors.items():
        out.append(f"{indent}--color-{role}: {value};")
        out.append(f"{indent}--color-{role}-rgb: {_canales(value)};")

    sem = kit.get("semantic", {}).get(theme, {})
    if sem:
        out.append("")
        for role in SEMANTIC_ROLES:
            if role in sem:
                out.append(f"{indent}--color-{role}: {sem[role]['fg']};")
                out.append(f"{indent}--color-{role}-rgb: {_canales(sem[role]['fg'])};")
                out.append(f"{indent}--color-{role}-bg: {sem[role]['bg']};")

    chart = kit.get("chart", {}).get(theme, {})
    if chart:
        out.append("")
        for i, hexval in enumerate(chart.get("categorical", []), 1):
            out.append(f"{indent}--chart-{i}: {hexval};")
        for i, hexval in enumerate(chart.get("sequential", []), 1):
            out.append(f"{indent}--chart-seq-{i}: {hexval};")
        for i, hexval in enumerate(chart.get("diverging", []), 1):
            out.append(f"{indent}--chart-div-{i}: {hexval};")
        for key in ("grid", "axis"):
            if key in chart:
                out.append(f"{indent}--chart-{key}: {chart[key]};")
    return out


def _static_vars(kit: dict, indent: str) -> list[str]:
    """Tipografía, radios y espaciado: no cambian con el tema."""
    out: list[str] = []

    typo = kit.get("typography", {})
    if typo:
        out.append("")
        for name, stack in typo.items():
            out.append(f"{indent}--font-{name}: {stack};")

    radius = kit.get("radius", {})
    if radius:
        out.append("")
        for name, value in radius.items():
            out.append(f"{indent}--radius-{name}: {value};")

    spacing = kit.get("spacing", {})
    if spacing.get("scale"):
        base = spacing.get("base", 4)
        out.append("")
        for step in spacing["scale"]:
            out.append(f"{indent}--space-{step}: {step * base}px;")

    return out


def to_css(kit: dict, inline: bool = False, tailwind_v4: bool | None = None) -> str:
    """`inline=True` omite las directivas de Tailwind.

    Un HTML de un solo fichero (los dashboards) mete esto dentro de un <style>,
    donde `@import 'tailwindcss'` no significa nada y además rompe la hoja.

    `tailwind_v4` fuerza la sintaxis. La versión de Tailwind es propiedad del
    MÓDULO, no del kit: un mismo kit sirve a cortex-books (v4) y a cortex-bridge
    (v3). El campo del kit queda solo como valor por defecto.
    """
    meta = kit.get("meta", {})
    lines: list[str] = []

    if tailwind_v4 is None:
        tailwind_v4 = kit.get("tailwind_v4", True)

    if not inline:
        if tailwind_v4:
            lines.append("@import 'tailwindcss';")
        else:
            lines += ["@tailwind base;", "@tailwind components;", "@tailwind utilities;"]
        lines.append("")

    lines.append("/* ⚠️  GENERADO — no editar a mano.")
    lines.append(f"{TAB}Fuente: brand-kit '{meta.get('slug', '?')}' v{meta.get('version', '?')}")
    lines.append(f"{TAB}Regenerar: python3 build_tokens.py <kit>.json -o <este fichero>")
    for note in kit.get("rules", {}).get("notes", []):
        lines.append(f"{TAB}{note}")
    lines.append("*/")
    lines.append("")

    # Tema claro (base)
    lines.append(":root {")
    lines += _vars(kit, "light", TAB)
    lines += _static_vars(kit, TAB)
    lines.append("}")

    # Tema oscuro: explícito por atributo, e implícito por preferencia del SO.
    # Los dos bloques son necesarios — el atributo tiene que poder ganar en
    # ambas direcciones cuando el usuario usa un toggle.
    if "dark" in kit.get("color", {}):
        dark = _vars(kit, "dark", TAB)

        lines.append("")
        lines.append(":root[data-theme='dark'] {")
        lines += dark
        lines.append("}")

        lines.append("")
        lines.append("@media (prefers-color-scheme: dark) {")
        lines.append(f"{TAB}:root:not([data-theme='light']) {{")
        lines += [f"{TAB}{l}" if l else "" for l in dark]
        lines.append(f"{TAB}}}")
        lines.append("}")

    # Base
    lines += [
        "",
        "body {",
        f"{TAB}background: var(--color-bg);",
        f"{TAB}color: var(--color-fg);",
        f"{TAB}font-family: var(--font-sans);",
        "}",
    ]

    if "mono" in kit.get("typography", {}):
        lines += [
            "",
            ".font-mono-tabular {",
            f"{TAB}font-family: var(--font-mono);",
            f"{TAB}font-variant-numeric: tabular-nums;",
            "}",
        ]

    focus = kit.get("focus", {})
    if focus:
        lines += [
            "",
            ":focus-visible {",
            f"{TAB}outline: {focus.get('width', '2px')} solid var(--color-{focus.get('color', 'primary')});",
            f"{TAB}outline-offset: {focus.get('offset', '2px')};",
            "}",
        ]

    return "\n".join(lines) + "\n"


# ── generación tailwind.config.js ────────────────────────────────────────────

def to_tailwind(kit: dict) -> str:
    """Para módulos en Tailwind 3, que declaran la paleta en el config."""
    meta = kit.get("meta", {})
    ns = kit.get("tailwind_namespace", "cortex")
    colors = kit["color"]["light"]

    # Cada par (clave, rol). Los alias de migración van detrás, marcados: el módulo
    # sigue escribiendo `bg-cortex-panel` mientras el valor ya sale del kit. Sin
    # ellos, adoptar el kit rompería cada componente con vocabulario viejo — cientos.
    pares: list[tuple[str, str]] = [(r, r) for r in colors]
    alias = kit.get("tailwind_aliases", {})
    for viejo, nuevo in alias.items():
        if nuevo not in colors:
            sys.exit(f"[brand-kit] ERROR: el alias '{viejo}' apunta a '{nuevo}', "
                     f"que no es un rol del kit")
        if viejo in colors:
            # Emitiría la clave dos veces en el objeto JS y ganaría la última, sin
            # avisar. Si un nombre significa dos cosas distintas, el arreglo es
            # renombrarlo en los componentes, no taparlo con un alias.
            sys.exit(f"[brand-kit] ERROR: el alias '{viejo}' pisa un rol real del kit. "
                     f"Renómbralo en los componentes en vez de aliasarlo.")
        pares.append((viejo, nuevo))

    filas = []
    for i, (clave, rol) in enumerate(pares):
        coma = "," if i < len(pares) - 1 else ""
        marca = f"   // ⚠️ obsoleto → {rol}" if clave != rol else ""
        filas.append(
            f"          '{clave}': 'rgb(var(--color-{rol}-rgb) / <alpha-value>)'{coma}{marca}")
    if alias:
        filas.insert(len(colors), "          // Alias del vocabulario anterior. Renombrar en los")
        filas.insert(len(colors) + 1, "          // componentes y borrar `tailwind_aliases` del kit.")
    entries = "\n".join(filas)
    radii = ",\n".join(
        f"        '{k}': 'var(--radius-{k})'" for k in kit.get("radius", {})
    )

    return f"""/** @type {{import('tailwindcss').Config}} */
// ⚠️  GENERADO — no editar a mano.
// Fuente: brand-kit '{meta.get('slug', '?')}' v{meta.get('version', '?')}
// Regenerar: python3 build_tokens.py <kit>.json --format tailwind -o tailwind.config.js
//
// Los valores apuntan a las custom properties, no a hex literales: así el
// cambio de tema lo hace el CSS y Tailwind no necesita saber que existe.
export default {{
  content: ['./src/**/*.{{html,js,svelte,ts}}'],
  theme: {{
    extend: {{
      colors: {{
        {ns}: {{
{entries}
        }}
      }},
      // El reset de Tailwind pone su propio gris como color de borde por defecto.
      // Sin esto, cualquier elemento con `border` y sin clase de color se sale del
      // kit en silencio — justo la clase de fuga que el kit existe para evitar.
      borderColor: {{ DEFAULT: 'var(--color-border)' }},
      borderRadius: {{
{radii}
      }}
    }}
  }},
  plugins: []
}};
"""


# ── check: ¿este fichero respeta el kit? ─────────────────────────────────────

HEX = re.compile(r"#[0-9a-fA-F]{3,8}\b")


def check(kit: dict, target: Path) -> int:
    """Reporta hex literales que no estén en la paleta del kit.

    No es el linter completo de Fase 1 — es la comprobación mínima de que un
    fichero no se ha inventado colores fuera del kit.
    """
    allowed = set()
    for theme in kit.get("color", {}).values():
        allowed.update(v.lower() for v in theme.values())
    for theme in kit.get("semantic", {}).values():
        for pair in theme.values():
            allowed.update(v.lower() for v in pair.values())
    for theme in kit.get("chart", {}).values():
        for value in theme.values():
            if isinstance(value, list):
                allowed.update(v.lower() for v in value)
            else:
                allowed.add(value.lower())

    text = target.read_text(encoding="utf-8")
    offenders: dict[str, list[int]] = {}
    for n, line in enumerate(text.splitlines(), 1):
        for hexval in HEX.findall(line):
            if hexval.lower() not in allowed:
                offenders.setdefault(hexval.lower(), []).append(n)

    if not offenders:
        print(f"[brand-kit] ✅ {target}: sin colores fuera del kit")
        return 0

    print(f"[brand-kit] ⚠️  {target}: {len(offenders)} color(es) fuera del kit")
    for hexval, lines in sorted(offenders.items()):
        shown = ", ".join(f"L{n}" for n in lines[:5])
        more = f" (+{len(lines) - 5})" if len(lines) > 5 else ""
        print(f"    {hexval}  →  {shown}{more}")
    return 1


# ── CLI ──────────────────────────────────────────────────────────────────────

def main() -> int:
    ap = argparse.ArgumentParser(description="brand-kit.json → tokens")
    ap.add_argument("kit", type=Path, help="ruta al brand-kit.json")
    ap.add_argument("-o", "--output", type=Path, help="fichero destino (por defecto stdout)")
    ap.add_argument("--tailwind", choices=["3", "4"], default=None,
                    help="fuerza la sintaxis de Tailwind. Es propiedad del módulo, "
                         "no del kit: el mismo kit sirve a books (v4) y a bridge (v3)")
    ap.add_argument("--format", choices=["css", "inline", "tailwind"], default="css",
                    help="css: hoja completa · inline: sin directivas Tailwind, "
                         "para pegar dentro de un <style> · tailwind: tailwind.config.js")
    ap.add_argument("--check", type=Path, metavar="FILE",
                    help="en vez de generar, reporta hex fuera de la paleta en FILE")
    args = ap.parse_args()

    if not args.kit.exists():
        sys.exit(f"[brand-kit] ERROR: no existe {args.kit}")

    kit = load(args.kit)

    if args.check:
        if not args.check.exists():
            sys.exit(f"[brand-kit] ERROR: no existe {args.check}")
        return check(kit, args.check)

    if args.format == "tailwind":
        out = to_tailwind(kit)
    else:
        v4 = None if args.tailwind is None else (args.tailwind == "4")
        out = to_css(kit, inline=(args.format == "inline"), tailwind_v4=v4)

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(out, encoding="utf-8")
        print(f"[brand-kit] ✅ {args.output} ({len(out.splitlines())} líneas)", file=sys.stderr)
    else:
        sys.stdout.write(out)
    return 0


if __name__ == "__main__":
    sys.exit(main())
