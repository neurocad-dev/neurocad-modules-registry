#!/usr/bin/env python3
"""Проверка PR в реестре модулей: формат файла modules/<name>.json и уникальность имени."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z][a-z0-9_]{2,30}$")
ROOT = Path(__file__).resolve().parent.parent
MODULES = ROOT / "modules"


def main() -> int:
    errors: list[str] = []
    seen: dict[str, str] = {}
    for path in sorted(MODULES.glob("*.json")):
        stem = path.stem
        if not NAME_RE.match(stem):
            errors.append(f"{path.name}: недопустимое имя модуля (нужно ^[a-z][a-z0-9_]{{2,30}}$)")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path.name}: некорректный JSON ({exc})")
            continue
        if not isinstance(data, dict):
            errors.append(f"{path.name}: ожидается объект")
            continue
        if data.get("name") != stem:
            errors.append(f"{path.name}: поле name={data.get('name')!r} не совпадает с именем файла")
        for key in ("owner", "version", "description"):
            if not str(data.get(key) or "").strip():
                errors.append(f"{path.name}: пустое поле {key}")
        # Короткие имена (<= 8 символов) — только после ревью (reviewed=true)
        if len(stem) <= 8 and not data.get("reviewed"):
            errors.append(
                f"{path.name}: короткое имя (<= 8 символов) — нужно ревью: добавьте \"reviewed\": true при одобрении"
            )
        if stem in seen:
            errors.append(f"{path.name}: имя уже занято файлом {seen[stem]}")
        seen[stem] = path.name
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(f"OK: модулей в реестре — {len(seen)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
