#!/usr/bin/env python3
"""Valida SKILL.md files: frontmatter YAML válido + description + trigger words únicos.

Uso: python3 scripts/validate_skills.py [--strict]
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("ERROR: pyyaml required · pip install pyyaml", file=sys.stderr)
    sys.exit(1)


def parse_skill(path: Path) -> tuple[dict | None, list[str]]:
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None, ["missing frontmatter"]
    try:
        fm = yaml.safe_load(m.group(1))
    except yaml.YAMLError as e:
        return None, [f"invalid YAML: {e}"]
    if not isinstance(fm, dict):
        return None, ["frontmatter not a dict"]

    errors = []
    if "name" not in fm:
        errors.append("missing 'name'")
    if "description" not in fm:
        errors.append("missing 'description'")
    elif not fm["description"] or len(fm["description"]) < 20:
        errors.append(f"description too short ({len(fm.get('description',''))} chars)")

    # Trigger words (best-effort · in description)
    if fm.get("description") and "Trigger words" not in fm["description"]:
        errors.append("no 'Trigger words' in description")

    return fm, errors


def extract_triggers(description: str) -> list[str]:
    m = re.search(r"Trigger words[:\s]*['\"](.+?)['\"]", description)
    if not m:
        return []
    return [t.strip().strip("'\"") for t in m.group(1).split(",")]


def check_private_kits(root: Path) -> int:
    """Ningún brand-kit de cliente puede vivir en este repo.

    Es MIT y público: commitear `acme-corp.json` publica la paleta del cliente y,
    peor, señala la relación comercial. Los privados van a
    DRV/CORP/<ENTIDAD>/_MEDIA/. Este es el guardarraíl, no una recomendación.
    """
    import json as _json

    ofensores = []
    for kit in sorted((root / "brand-kit" / "kits").glob("*.json")):
        try:
            data = _json.loads(kit.read_text(encoding="utf-8"))
        except _json.JSONDecodeError as e:
            print(f"[validate] ❌ {kit.name}: JSON inválido — {e}")
            ofensores.append(kit.name)
            continue
        # Por defecto privado: olvidar el campo NO puede ser la vía de escape.
        visibilidad = data.get("meta", {}).get("visibility", "private")
        if visibilidad != "public":
            ofensores.append(kit.name)
            print(f"[validate] ❌ {kit.name}: visibility='{visibilidad}' — no puede estar en este repo")

    if ofensores:
        print(f"[validate] Muévelos a DRV/CORP/<ENTIDAD>/_MEDIA/ y apúntalos con --kit o $VEKTRUN_BRAND_KIT.")
    return len(ofensores)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true", help="fail on warnings")
    ap.add_argument("--root", default=".", help="root dir with skill folders")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    skills = sorted(p for p in root.iterdir() if p.is_dir() and (p / "SKILL.md").exists())

    if not skills:
        print(f"[validate] ERROR: no SKILL.md found in {root}", file=sys.stderr)
        return 2

    print(f"[validate] scanning {len(skills)} skills in {root}")

    all_triggers: dict[str, list[str]] = {}
    total_errors = 0

    for skill_dir in skills:
        skill_path = skill_dir / "SKILL.md"
        fm, errors = parse_skill(skill_path)

        if errors:
            total_errors += len(errors)
            print(f"[validate] ❌ {skill_dir.name}:")
            for e in errors:
                print(f"    - {e}")
            continue

        # Extract triggers for duplication check
        triggers = extract_triggers(fm.get("description", ""))
        for t in triggers:
            all_triggers.setdefault(t.lower(), []).append(skill_dir.name)

        name_declared = fm.get("name", "")
        if name_declared != skill_dir.name:
            print(f"[validate] ⚠️  {skill_dir.name}: name in frontmatter is '{name_declared}' (mismatch)")

    # Duplicate triggers
    dups = {t: skills for t, skills in all_triggers.items() if len(skills) > 1}
    if dups:
        print(f"[validate] ⚠️  {len(dups)} duplicate trigger word(s):")
        for t, ss in list(dups.items())[:10]:
            print(f"    '{t}' → {', '.join(ss)}")

    kit_errors = check_private_kits(root)
    total_errors += kit_errors

    if total_errors > 0:
        print(f"[validate] ❌ FAIL · {total_errors} error(s) in {len(skills)} skills")
        return 1

    print(f"[validate] ✅ PASS · {len(skills)} skills OK")
    if dups and args.strict:
        print(f"[validate] --strict: failing due to {len(dups)} duplicate triggers")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
