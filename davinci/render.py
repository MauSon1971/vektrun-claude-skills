#!/usr/bin/env python3
"""Genera los assets de imagen de un encargo. Camino gratuito por defecto.

    python3 render.py plan.json                    # instrucciones, sin gastar
    python3 render.py plan.json --budget 3.00      # ejecuta hasta ese tope

`plan.json` es lo que produce la fase F de `frame`:

    { "slug": "acme-landing",
      "assets": [ {"name":"hero", "prompt":"…", "aspect":"16:9", "kind":"photo"} ] }

Por defecto NO llama a ninguna API ni gasta un céntimo: consulta el catálogo
(`toolbox`), elige la herramienta gratuita adecuada a cada asset y devuelve las
instrucciones para producirlo a mano, con su enlace.

`--budget N` autoriza gasto hasta N dólares. Es la única forma de que se cobre algo,
y hay que escribirlo a propósito.

No importa `browser-agent/agents/davinci.py`: son 586 líneas acopladas a Vektrun
Desk (lee /var/www/ksi-finance/backend/.env), a Google Drive y a anthropic+httpx+
jwt+googleapiclient, y no tiene CLI. Este camino es stdlib puro; solo `--budget`
delega en él.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

AQUI = Path(__file__).parent
# El catálogo puede estar en el repo o en la copia instalada de la skill hermana.
CANDIDATOS_TOOLBOX = [
    AQUI.parent / "toolbox" / "query_tools.py",
    Path.home() / ".claude" / "skills" / "toolbox" / "query_tools.py",
]

# Qué necesita cada tipo de asset. La clave la entiende `query_tools.py --need`.
NECESIDAD = {
    "photo":  "imagen",
    "hero":   "hero",
    "vector": "vector",
    "icon":   "icono",
    "logo":   "logo",
    "text":   "texto-en-imagen",
    "stock":  "stock",
}


def localizar_toolbox() -> Path | None:
    return next((p for p in CANDIDATOS_TOOLBOX if p.exists()), None)


def consultar(toolbox: Path, need: str, incluir_pago: bool) -> tuple[int, list[dict]]:
    cmd = [sys.executable, str(toolbox), "--need", need, "--format", "json"]
    if incluir_pago:
        cmd.append("--include-paid")
    r = subprocess.run(cmd, capture_output=True, text=True)
    try:
        datos = json.loads(r.stdout) if r.stdout.strip() else []
    except json.JSONDecodeError:
        datos = []
    return r.returncode, datos


def main() -> int:
    ap = argparse.ArgumentParser(description="assets de imagen · gratis por defecto")
    ap.add_argument("plan", type=Path, help="plan de assets de la fase F de /frame")
    ap.add_argument("--budget", type=float, default=0.0,
                    help="dólares autorizados. 0 = no se gasta nada (por defecto)")
    ap.add_argument("--out", type=Path, default=Path("_TEMP/assets"))
    args = ap.parse_args()

    if not args.plan.exists():
        sys.exit(f"[davinci] ERROR: no existe {args.plan}")
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    assets = plan.get("assets", [])
    if not assets:
        sys.exit("[davinci] el plan no lleva `assets`.")

    toolbox = localizar_toolbox()
    if not toolbox:
        sys.exit("[davinci] ERROR: no encuentro query_tools.py (skill toolbox). "
                 "Instálala o exporta la ruta.")

    incluir_pago = args.budget > 0
    print(f"[davinci] {len(assets)} asset(s) · plan «{plan.get('slug', '?')}»")
    print(f"[davinci] presupuesto autorizado: ${args.budget:.2f}"
          + ("" if incluir_pago else "  → modo gratuito, no se gastará nada"))
    print()

    coste_estimado = 0.0
    manual: list[str] = []

    for a in assets:
        kind = a.get("kind", "photo")
        need = NECESIDAD.get(kind, "imagen")
        code, opciones = consultar(toolbox, need, incluir_pago)

        print(f"── {a['name']}  ({kind}, {a.get('aspect', '1:1')})")

        if not opciones:
            print(f"   ⛔ el catálogo no ofrece nada para «{need}»"
                  + ("" if incluir_pago else " sin gastar."))
            print("      Autoriza presupuesto con --budget, o cambia el tipo de asset.")
            continue

        elegida = opciones[0]
        gratis = elegida["free"]["available"]
        no_comercial = (elegida["output"]["license"] == "non-commercial-free-tier"
                        or elegida["free"].get("commercial_use") is False)

        etiqueta = "GRATIS" if gratis else "PAGO"
        print(f"   → {etiqueta} · {elegida['name']} — {elegida['does']}")

        # "Gratis" no es lo mismo que "usable". El límite decide si de verdad sirve.
        limite = elegida["free"].get("limit")
        if gratis and limite:
            print(f"      límite: {limite}")

        if gratis and no_comercial:
            print("   ⚠️  su tier gratuito NO permite uso comercial: no vale para un")
            print("       encargo de cliente. Elige otra o autoriza la de pago.")
        elif elegida["output"]["license"] in ("platform-restricted", "unclear"):
            print(f"   ⚠️  licencia '{elegida['output']['license']}': revisa sus términos")
            print("       antes de entregar el resultado a un cliente.")

        if not gratis:
            cpu = elegida["paid"].get("cost_per_unit_usd") or 0
            coste_estimado += cpu
            print(f"      coste estimado: ${cpu}")

        if "api" in elegida["access"] and incluir_pago:
            print("      ejecutable por API · delega en browser-agent/agents/davinci.py")
        else:
            manual.append(f"{a['name']} → {elegida['name']}: {a['prompt'][:70]}…")
            print("      producir a mano · prompt listo abajo")
        print()

    if coste_estimado > args.budget:
        print(f"[davinci] ⛔ el coste estimado (${coste_estimado:.2f}) supera lo "
              f"autorizado (${args.budget:.2f}). No se ejecuta nada.")
        return 3

    if manual:
        print("[davinci] Prompts para producir a mano:")
        for m in manual:
            print(f"    · {m}")
        print(f"\n[davinci] Guarda los ficheros en {args.out}/ con el nombre del asset.")

    if incluir_pago and coste_estimado > 0:
        print(f"\n[davinci] ⚠️  Anota el gasto real en spend.jsonl "
              f"($VEKTRUN_SPEND_LOG). Sin registro, 'nunca gasto sin pedirlo' "
              f"es inverificable.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
