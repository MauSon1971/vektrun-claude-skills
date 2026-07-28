#!/usr/bin/env python3
"""Consulta el catálogo de herramientas. Gratis por defecto.

    python3 query_tools.py --need logo
    python3 query_tools.py --need logo --include-paid
    python3 query_tools.py --need video --commercial          # descarta tiers no comerciales
    python3 query_tools.py --validate
    python3 query_tools.py --format md -o TOOLS.md

La política "gratis por defecto, de pago solo si lo pides" no vive en la prosa:
vive aquí. Sin `--include-paid` este programa NO devuelve herramientas de pago, así
que cumplirla es más fácil que incumplirla.

Códigos de salida — son un contrato, no decoración:
    0  hay candidata gratuita  → úsala, sin preguntar
    3  no hay gratuita         → PARAR y preguntar al humano, con el importe
    4  catálogo obsoleto       → úsala, pero di de cuándo es el precio
    5  licencia incompatible   → la gratuita existe pero no vale para uso comercial
    2  error de uso o catálogo inválido

Sin dependencias externas.
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from pathlib import Path

EXIT_OK = 0
EXIT_ERROR = 2
EXIT_NO_FREE = 3
EXIT_STALE = 4
EXIT_LICENSE = 5

# Licencias que NO valen para uso comercial. Comercial ≠ cliente externo: el
# material de una empresa propia (MANNY, TPLUS) también es actividad de negocio.
LICENCIA_NO_COMERCIAL = {"non-commercial-free-tier"}


def cargar(path: Path) -> dict:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        sys.exit(f"[toolbox] ERROR: JSON inválido en {path}: {e}")


# ── validación ───────────────────────────────────────────────────────────────

def validar(cat: dict) -> int:
    tools = cat.get("tools", [])
    ids = [t["id"] for t in tools]
    errores: list[str] = []

    for dup in {i for i in ids if ids.count(i) > 1}:
        errores.append(f"id duplicado: {dup}")

    conocidos = set(ids)
    for t in tools:
        for campo in ("id", "name", "category", "does", "access", "free", "paid", "output", "status", "verified_on"):
            if campo not in t:
                errores.append(f"{t.get('id', '?')}: falta '{campo}'")

        # Las referencias cruzadas tienen que apuntar a algo que exista, o el
        # catálogo miente al sugerir alternativas.
        for ref in t.get("substitutes", []):
            if ref not in conocidos:
                errores.append(f"{t['id']}: substitutes → '{ref}' no existe")
        par = t.get("free_paid_pair", {})
        for clave in ("free_alternative_of", "paid_upgrade_of"):
            ref = par.get(clave)
            if ref and ref not in conocidos:
                errores.append(f"{t['id']}: {clave} → '{ref}' no existe")

        # Una herramienta que no es ni gratis ni de pago no se puede usar.
        if not t.get("free", {}).get("available") and not t.get("paid", {}).get("available"):
            errores.append(f"{t['id']}: ni gratis ni de pago — ¿cómo se usa?")

    for e in errores:
        print(f"[toolbox] ❌ {e}", file=sys.stderr)

    caducadas = [t for t in tools if dias_desde(t["verified_on"]) > cat["meta"].get("stale_after_days", 180)]
    if caducadas:
        print(f"[toolbox] ⚠️  {len(caducadas)} entrada(s) con datos de hace más de "
              f"{cat['meta'].get('stale_after_days', 180)} días:")
        for t in caducadas:
            print(f"    {t['id']} (verificado {t['verified_on']})")

    if errores:
        print(f"[toolbox] ❌ FALLA · {len(errores)} error(es) en {len(tools)} herramientas")
        return EXIT_ERROR

    reportados = sum(1 for t in tools if t["status"] == "reported")
    sin_verificar = sum(1 for t in tools if t["status"] == "unverified")
    print(f"[toolbox] ✅ {len(tools)} herramientas · schema OK · referencias cruzadas OK")
    print(f"           {reportados} con datos 'reported' (los dice una fuente, sin comprobar)")
    print(f"           {sin_verificar} 'unverified' (fuera del KB)")
    return EXIT_STALE if caducadas else EXIT_OK


def dias_desde(iso: str) -> int:
    try:
        return (date.today() - datetime.strptime(iso, "%Y-%m-%d").date()).days
    except ValueError:
        return 10**6


# ── consulta ─────────────────────────────────────────────────────────────────

ORDEN_CALIDAD = {"reference": 0, "good": 1, "acceptable": 2, "weak": 3}


def buscar(cat: dict, need: str | None, categoria: str | None,
           incluir_pago: bool, solo_comercial: bool) -> list[dict]:
    out = []
    for t in cat["tools"]:
        if need and need.lower() not in [n.lower() for n in t.get("needs", [])]:
            continue
        if categoria and t["category"] != categoria:
            continue

        gratis = t["free"]["available"]
        if not gratis and not incluir_pago:
            continue
        if solo_comercial:
            # Para uso comercial: o la licencia es apta, o la de pago lo arregla.
            if t["output"]["license"] in LICENCIA_NO_COMERCIAL and not incluir_pago:
                continue
            if gratis and t["free"].get("commercial_use") is False and not incluir_pago:
                continue
        out.append(t)

    out.sort(key=_clave_orden)
    return out


def _clave_orden(t: dict) -> tuple:
    """Gratis primero. Dentro de lo de pago: la mejor y más económica.

    Ojo al matiz: entre las de pago manda el COSTE, no el prestigio. Ordenar por
    calidad ponía delante opciones de referencia más caras y dejaba atrás la que
    hacía el mismo trabajo por una fracción. Lo único que aparta el coste bajo es
    que la herramienta sea floja: `acceptable` y `weak` van al final aunque salgan
    baratas, porque barato y que no sirva no es un ahorro.
    """
    tier = ORDEN_CALIDAD.get(t.get("quality", {}).get("tier", "acceptable"), 9)
    if t["free"]["available"]:
        return (0, 0, tier, 0.0)

    coste = t["paid"].get("cost_per_unit_usd")
    if coste is None:
        coste = t["paid"].get("entry_price") or 0
    floja = 1 if tier >= 2 else 0
    return (1, floja, coste, tier)


def linea(t: dict) -> str:
    no_comercial = (t["output"]["license"] in LICENCIA_NO_COMERCIAL
                    or t["free"].get("commercial_use") is False)
    if t["free"]["available"]:
        # "gratis pero no comercial" tiene que verse de un vistazo, o alguien lo
        # usará en material de MANNY o TPLUS creyendo que estaba autorizado.
        tramo = "gratis⚠" if no_comercial else "gratis "
    else:
        tramo = "pago   "
    limite = t["free"].get("limit") or ("sin límite" if t["free"]["available"] else "")
    precio = ""
    if not t["free"]["available"] and t["paid"]["available"]:
        cpu = t["paid"].get("cost_per_unit_usd")
        precio = f"${cpu}/ud" if cpu else f"desde ${t['paid'].get('entry_price')}"
    partes = [f"{tramo} {t['id']:22}", t["does"][:58]]
    if limite:
        partes.append(limite)
    if precio:
        partes.append(precio)
    partes.append(f"licencia: {t['output']['license']}")
    if t.get("site"):
        partes.append(t["site"])
    return " · ".join(p for p in partes if p)


def a_markdown(cat: dict) -> str:
    filas = ["| Herramienta | Categoría | Gratis | Coste de entrada | Licencia del output | Estado |",
             "|---|---|---|---|---|---|"]
    for t in sorted(cat["tools"], key=lambda x: (x["category"], x["id"])):
        g = "✅ " + (t["free"].get("limit") or "sin límite") if t["free"]["available"] else "❌"
        p = f"${t['paid']['entry_price']}" if t["paid"]["available"] and t["paid"].get("entry_price") else "—"
        filas.append(f"| `{t['id']}` · {t['name']} | {t['category']} | {g} | {p} | {t['output']['license']} | {t['status']} |")
    cab = (f"<!-- GENERADO por query_tools.py --format md · no editar a mano -->\n"
           f"# Catálogo de herramientas · v{cat['meta']['version']} ({cat['meta']['updated']})\n\n"
           f"Los precios son orden de magnitud, no tarifa. Ver `verified_on` de cada entrada.\n\n")
    return cab + "\n".join(filas) + "\n"


def main() -> int:
    ap = argparse.ArgumentParser(description="Consulta el catálogo · gratis por defecto")
    ap.add_argument("--catalog", type=Path, default=Path(__file__).parent / "tools.json")
    ap.add_argument("--need", help="para qué encargo: logo, video, imagen, landing, deploy…")
    ap.add_argument("--category")
    ap.add_argument("--include-paid", action="store_true",
                    help="incluir herramientas de pago · SOLO si el humano lo ha autorizado")
    ap.add_argument("--commercial", action="store_true",
                    help="el resultado sostiene una actividad de negocio (una web de MANNY, "
                         "una locución de TPLUS). Descarta los tiers no comerciales. "
                         "OJO: interno no es lo mismo que no comercial — MAN y TPL son "
                         "empresas, aunque sean del propio SAdmin")
    ap.add_argument("--validate", action="store_true")
    ap.add_argument("--format", choices=["line", "json", "md"], default="line")
    ap.add_argument("-o", "--output", type=Path)
    args = ap.parse_args()

    if not args.catalog.exists():
        sys.exit(f"[toolbox] ERROR: no existe {args.catalog}")
    cat = cargar(args.catalog)

    if args.validate:
        return validar(cat)

    if args.format == "md":
        salida = a_markdown(cat)
        if args.output:
            args.output.write_text(salida, encoding="utf-8")
            print(f"[toolbox] ✅ {args.output}", file=sys.stderr)
        else:
            sys.stdout.write(salida)
        return EXIT_OK

    res = buscar(cat, args.need, args.category, args.include_paid, args.commercial)

    if not res:
        if not args.include_paid:
            # Puede que exista de pago. Decirlo, con el importe, y PARAR.
            de_pago = buscar(cat, args.need, args.category, True, args.commercial)
            if de_pago:
                mejor = de_pago[0]
                coste = (mejor["paid"].get("cost_per_unit_usd")
                         or mejor["paid"].get("entry_price") or 0)
                print(f"[toolbox] ⛔ nada GRATUITO para «{args.need or args.category}».", file=sys.stderr)
                print(f"           La más económica que sirve: {mejor['name']} · ${coste}"
                      + (f" · {mejor['site']}" if mejor.get("site") else ""), file=sys.stderr)
                print("           Requiere autorización explícita. Alternativas por coste:", file=sys.stderr)
                for t in de_pago[:5]:
                    print(f"             {linea(t)}", file=sys.stderr)
                print("           Repite con --include-paid solo si el humano ha dicho que sí.", file=sys.stderr)
                return EXIT_NO_FREE
        print(f"[toolbox] sin resultados para «{args.need or args.category}»", file=sys.stderr)
        return EXIT_NO_FREE

    if args.format == "json":
        print(json.dumps(res, ensure_ascii=False, indent=2))
    else:
        for t in res:
            print(linea(t))

    # Avisos que no cambian el resultado pero sí cómo hay que contarlo.
    obsoletas = [t for t in res if dias_desde(t["verified_on"]) > cat["meta"].get("stale_after_days", 180)]
    riesgo = [t for t in res if t["output"]["license"] in LICENCIA_NO_COMERCIAL
              or t["free"].get("commercial_use") is False]

    if riesgo:
        print("\n[toolbox] ⚠️  licencia: el tier gratuito de estas NO vale para uso comercial",
              file=sys.stderr)
        print("             (una web de MANNY o una locución de TPLUS lo son):", file=sys.stderr)
        for t in riesgo:
            print(f"             {t['id']} ({t['output']['license']})", file=sys.stderr)
        if not args.include_paid:
            return EXIT_LICENSE
    if obsoletas:
        print(f"\n[toolbox] ⚠️  {len(obsoletas)} con datos viejos: di de cuándo es el precio.", file=sys.stderr)
        return EXIT_STALE
    return EXIT_OK


if __name__ == "__main__":
    sys.exit(main())
