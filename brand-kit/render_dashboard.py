#!/usr/bin/env python3
"""Rellena un template.html de dashboard con datos y los tokens del brand kit.

Es el paso que ata los dashboards al kit: sustituye `{{TOKENS_CSS}}` por el CSS
generado y el resto de `{{PLACEHOLDERS}}` por los datos. Sin esto cada dashboard
volvería a tener su paleta escrita a mano, que es como divergieron al principio.

    python3 render_dashboard.py ../roi/template.html datos.json \
        --kit kits/vektrun-suite.json -o roi-dashboard.html

`datos.json` es un objeto plano: cada clave es un placeholder sin las llaves.
Los valores que no sean cadena se serializan a JSON (para los `*_JSON`).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from build_tokens import load, to_css  # noqa: E402

PLACEHOLDER = re.compile(r"\{\{([A-Z0-9_]+)\}\}")


def render(template: str, kit: dict, data: dict) -> tuple[str, list[str]]:
    out = template.replace("{{TOKENS_CSS}}", to_css(kit, inline=True))

    for key, value in data.items():
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False)
        out = out.replace("{{%s}}" % key, text)

    faltan = sorted(set(PLACEHOLDER.findall(out)))
    return out, faltan


def main() -> int:
    ap = argparse.ArgumentParser(description="template + datos + brand kit → dashboard")
    ap.add_argument("template", type=Path)
    ap.add_argument("data", type=Path, help="JSON con un valor por placeholder")
    ap.add_argument("--kit", type=Path, required=True)
    ap.add_argument("-o", "--output", type=Path)
    ap.add_argument("--allow-missing", action="store_true",
                    help="no fallar si quedan placeholders sin sustituir")
    args = ap.parse_args()

    kit = load(args.kit)
    data = json.loads(args.data.read_text(encoding="utf-8"))
    html, faltan = render(args.template.read_text(encoding="utf-8"), kit, data)

    if faltan:
        for k in faltan:
            print(f"[render] ⚠️  sin datos para {{{{{k}}}}}", file=sys.stderr)
        if not args.allow_missing:
            print(f"[render] ❌ {len(faltan)} placeholder(s) sin rellenar", file=sys.stderr)
            return 1

    if args.output:
        args.output.write_text(html, encoding="utf-8")
        print(f"[render] ✅ {args.output} ({len(html.splitlines())} líneas)", file=sys.stderr)
    else:
        sys.stdout.write(html)
    return 0


if __name__ == "__main__":
    sys.exit(main())
