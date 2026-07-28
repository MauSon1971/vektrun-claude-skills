#!/usr/bin/env python3
"""Contraste WCAG de un brand-kit, sin navegador y sin dependencias.

Comprueba lo que un `--check` de hex no puede: que los colores del kit sean
legibles unos sobre otros en AMBOS temas. Un kit puede tener la paleta
perfectamente declarada y aun así ser ilegible.

    python3 check_contrast.py kits/vektrun-suite.json
    python3 check_contrast.py kits/vektrun-suite.json --strict   # los WARN fallan

Umbrales (WCAG 2.1):
  4.5:1  texto normal (AA)
  3.0:1  texto grande y objetos gráficos (AA) — series de un gráfico
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

TEXT_MIN = 4.5
GRAPHIC_MIN = 3.0


def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(hexval: str) -> float:
    h = hexval.lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return (0.2126 * _srgb_to_linear(r)
            + 0.7152 * _srgb_to_linear(g)
            + 0.0722 * _srgb_to_linear(b))


def contrast(a: str, b: str) -> float:
    la, lb = luminance(a), luminance(b)
    lo, hi = min(la, lb), max(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def check_theme(kit: dict, theme: str) -> list[tuple[str, str, float, float, str]]:
    """Devuelve (etiqueta, nivel, ratio, umbral, veredicto)."""
    colors = kit["color"].get(theme, {})
    if not colors:
        return []
    sem = kit.get("semantic", {}).get(theme, {})
    chart = kit.get("chart", {}).get(theme, {})

    bg, surface = colors.get("bg"), colors.get("surface")
    rows = []

    def add(label, fg, bgc, floor):
        if not fg or not bgc:
            return
        ratio = contrast(fg, bgc)
        verdict = "OK" if ratio >= floor else ("RELIEVE" if floor == GRAPHIC_MIN else "FALLA")
        rows.append((label, f"{fg} sobre {bgc}", ratio, floor, verdict))

    # Texto sobre los dos fondos
    for role in ("fg", "fg-muted", "primary", "secondary", "accent"):
        for base_name, base in (("bg", bg), ("surface", surface)):
            add(f"{role} / {base_name}", colors.get(role), base, TEXT_MIN)

    # Estados: cada fg sobre SU propio bg — es como se usan de verdad
    for role, pair in sem.items():
        add(f"semantic {role}", pair.get("fg"), pair.get("bg"), TEXT_MIN)

    # Series de gráfico: objetos gráficos, umbral 3:1, sobre la superficie de la tarjeta
    for i, hexval in enumerate(chart.get("categorical", []), 1):
        add(f"chart-{i}", hexval, surface, GRAPHIC_MIN)
    for i, hexval in enumerate(chart.get("sequential", []), 1):
        add(f"chart-seq-{i}", hexval, surface, GRAPHIC_MIN)

    return rows


def main() -> int:
    ap = argparse.ArgumentParser(description="Contraste WCAG de un brand-kit")
    ap.add_argument("kit", type=Path)
    ap.add_argument("--strict", action="store_true",
                    help="tratar RELIEVE (sub-3:1 en series) como fallo")
    args = ap.parse_args()

    kit = json.loads(args.kit.read_text(encoding="utf-8"))
    fails = relief = 0

    for theme in ("light", "dark"):
        rows = check_theme(kit, theme)
        if not rows:
            continue
        print(f"\n── tema {theme} " + "─" * 46)
        for label, pair, ratio, floor, verdict in rows:
            if verdict == "OK":
                continue
            mark = "❌" if verdict == "FALLA" else "⚠️ "
            print(f"  {mark} {label:22} {pair:24} {ratio:5.2f}:1  (mín {floor})")
            if verdict == "FALLA":
                fails += 1
            else:
                relief += 1
        ok = sum(1 for r in rows if r[4] == "OK")
        print(f"  ✅ {ok}/{len(rows)} pares OK")

    print()
    if fails:
        print(f"[contraste] ❌ FALLA · {fails} par(es) por debajo del mínimo de texto")
        return 1
    if relief:
        print(f"[contraste] ⚠️  {relief} serie(s) por debajo de 3:1 sobre la superficie.")
        print("           Regla de relieve: exigen etiqueta directa visible o vista de")
        print("           tabla. No es descartable — o lo cumples, o cambias el color.")
        return 1 if args.strict else 0
    print("[contraste] ✅ todo por encima del mínimo")
    return 0


if __name__ == "__main__":
    sys.exit(main())
