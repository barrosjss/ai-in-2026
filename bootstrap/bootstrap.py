#!/usr/bin/env python3
"""Materialize a curated Developer AI profile in a target project."""

from __future__ import annotations

import argparse
import json
import shutil
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable


ROOT = Path(__file__).resolve().parents[1]
PROFILES_DIR = ROOT / "bootstrap" / "profiles"
REQUIRED_PATH = ROOT / "bootstrap" / "required.json"


@dataclass(frozen=True)
class Operation:
    source: Path | None
    destination: Path
    content: bytes


def available_profiles() -> list[Path]:
    return sorted(PROFILES_DIR.glob("*.json"))


def load_required() -> dict:
    if not REQUIRED_PATH.is_file():
        return {"skills": [], "standards": []}
    required = json.loads(REQUIRED_PATH.read_text(encoding="utf-8"))
    return {
        "skills": list(required.get("skills", [])),
        "standards": list(required.get("standards", [])),
    }


def merge_unique(first: list[str], second: list[str]) -> list[str]:
    return list(dict.fromkeys([*first, *second]))


def load_profile(name: str) -> dict:
    path = PROFILES_DIR / f"{name}.json"
    if not path.is_file():
        choices = ", ".join(item.stem for item in available_profiles())
        raise ValueError(f"Perfil desconocido: {name}. Disponibles: {choices}")

    profile = json.loads(path.read_text(encoding="utf-8"))
    required_keys = {"name", "description", "skills", "standards"}
    missing = required_keys.difference(profile)
    if missing:
        raise ValueError(f"{path} no contiene: {', '.join(sorted(missing))}")

    required = load_required()
    profile["skills"] = merge_unique(required["skills"], profile["skills"])
    profile["standards"] = merge_unique(
        required["standards"], profile["standards"]
    )
    profile["required_skills"] = required["skills"]
    return profile


def safe_source(relative: str, base: Path) -> Path:
    source = (base / relative).resolve()
    if not source.is_relative_to(base.resolve()):
        raise ValueError(f"Ruta fuera del catálogo: {relative}")
    if not source.exists():
        raise ValueError(f"No existe la fuente declarada: {relative}")
    return source


def files_under(source: Path) -> Iterable[Path]:
    if source.is_file():
        yield source
        return
    yield from sorted(path for path in source.rglob("*") if path.is_file())


def add_tree(
    operations: list[Operation], source: Path, destination: Path
) -> None:
    for file_path in files_under(source):
        relative = file_path.relative_to(source) if source.is_dir() else Path()
        operations.append(
            Operation(file_path, destination / relative, file_path.read_bytes())
        )


def build_operations(
    profile: dict, target: Path, agents: list[str]
) -> list[Operation]:
    operations: list[Operation] = []

    for standard in profile["standards"]:
        source = safe_source(standard, ROOT)
        add_tree(operations, source, target / ".developer-ai" / standard)

    add_tree(
        operations,
        ROOT / "CONTEXT.md",
        target / ".developer-ai" / "CONTEXT.md",
    )

    for skill in profile["skills"]:
        source = safe_source(skill, ROOT / "skills")
        skill_name = source.name
        if "cursor" in agents:
            add_tree(operations, source, target / ".cursor" / "skills" / skill_name)
        if "claude" in agents:
            add_tree(operations, source, target / ".claude" / "skills" / skill_name)

    add_tree(
        operations,
        ROOT / "bootstrap" / "templates" / "AGENTS.md",
        target / "AGENTS.md",
    )
    if "claude" in agents:
        add_tree(
            operations,
            ROOT / "bootstrap" / "templates" / "CLAUDE.md",
            target / "CLAUDE.md",
        )

    manifest = {
        "schema_version": 1,
        "catalog": profile.get("catalog"),
        "profile": profile["name"],
        "agents": agents,
        "skills": [Path(skill).name for skill in profile["skills"]],
        "required_skills": [
            Path(skill).name for skill in profile.get("required_skills", [])
        ],
        "standards": profile["standards"],
    }
    manifest_content = (
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    ).encode()
    operations.append(
        Operation(
            None,
            target / ".developer-ai" / "manifest.json",
            manifest_content,
        )
    )
    return operations


def classify(operation: Operation) -> str:
    if not operation.destination.exists():
        return "CREATE"
    if operation.destination.is_file():
        if operation.destination.read_bytes() == operation.content:
            return "UNCHANGED"
        return "OVERWRITE"
    return "CONFLICT"


def apply(
    operations: list[Operation], *, force: bool, dry_run: bool
) -> tuple[int, int]:
    statuses = [(operation, classify(operation)) for operation in operations]
    conflicts = [
        (operation, status)
        for operation, status in statuses
        if status == "CONFLICT" or (status == "OVERWRITE" and not force)
    ]
    if conflicts:
        for operation, status in conflicts:
            print(f"{status}: {operation.destination}", file=sys.stderr)
        raise RuntimeError(
            "Hay archivos incompatibles. Revisa el destino o usa --force."
        )

    changed = 0
    unchanged = 0
    for operation, status in statuses:
        print(f"{status}: {operation.destination}")
        if status == "UNCHANGED":
            unchanged += 1
            continue
        changed += 1
        if not dry_run:
            operation.destination.parent.mkdir(parents=True, exist_ok=True)
            operation.destination.write_bytes(operation.content)
    return changed, unchanged


def parse_agents(value: str) -> list[str]:
    agents = list(dict.fromkeys(item.strip() for item in value.split(",")))
    allowed = {"cursor", "claude"}
    invalid = set(agents).difference(allowed)
    if invalid or not agents:
        raise argparse.ArgumentTypeError(
            "Usa cursor, claude o cursor,claude."
        )
    return agents


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(
        description="Instala un perfil selectivo de estándares y skills."
    )
    result.add_argument("--profile", help="Nombre del perfil a materializar.")
    result.add_argument("--target", type=Path, help="Directorio del proyecto.")
    result.add_argument(
        "--agents",
        type=parse_agents,
        default=["cursor", "claude"],
        help="cursor, claude o ambos separados por coma.",
    )
    result.add_argument(
        "--dry-run", action="store_true", help="Muestra cambios sin escribir."
    )
    result.add_argument(
        "--force", action="store_true", help="Sobrescribe archivos diferentes."
    )
    result.add_argument(
        "--list-profiles", action="store_true", help="Lista perfiles disponibles."
    )
    return result


def main() -> int:
    args = parser().parse_args()
    if args.list_profiles:
        for profile_path in available_profiles():
            profile = load_profile(profile_path.stem)
            print(f"{profile['name']}: {profile['description']}")
        return 0

    if not args.profile or not args.target:
        parser().error("--profile y --target son obligatorios.")

    try:
        profile = load_profile(args.profile)
        target = args.target.expanduser().resolve()
        if target.exists() and not target.is_dir():
            raise ValueError(f"El destino no es un directorio: {target}")
        operations = build_operations(profile, target, args.agents)
        changed, unchanged = apply(
            operations, force=args.force, dry_run=args.dry_run
        )
    except (OSError, ValueError, RuntimeError, json.JSONDecodeError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    mode = "planificados" if args.dry_run else "aplicados"
    print(f"{changed} cambios {mode}; {unchanged} archivos sin cambios.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
