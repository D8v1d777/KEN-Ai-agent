#!/usr/bin/env python3
"""Static release-contract checks for KEN.

This script checks repository policy artifacts and a few mechanically
detectable anti-patterns. It is not a substitute for runtime tests,
human review, adapter integration tests, or real-device verification.
"""
from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED_FILES = (
    "AGENTS.md",
    "CLAUDE.md",
    "docs/ARCHITECTURE_DIRECTION.md",
    "docs/EVIDENCE_AND_VERIFICATION_STANDARD.md",
    "docs/REMEDIATION_ROADMAP.md",
    "docs/RESEARCH_REFERENCES.md",
    "benchmarks/REAL_WORLD_CHALLENGE_SUITE.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
)

CHALLENGE_ID = re.compile(r"^\|\s*((?:NET|WIN|LNX|HW|DEV|X)-\d{2})\s*\|")
FORBIDDEN_RUNTIME_NAMES = {
    "MODEL_PARAMETER_CLASS",
    "MODEL_QUANTIZATION",
    "MODEL_LOADED",
}
FORBIDDEN_IMPORT_ROOTS = {
    "openai",
    "anthropic",
    "langchain_openai",
}
RUNTIME_DIRS = ("core", "skills", "storage", "knowledge", "interface")


def iter_runtime_python():
    for dirname in RUNTIME_DIRS:
        root = ROOT / dirname
        if root.exists():
            yield from root.rglob("*.py")


def check_required_files(errors: list[str]) -> None:
    for relative in REQUIRED_FILES:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required contract file: {relative}")


def check_challenge_suite(errors: list[str]) -> None:
    path = ROOT / "benchmarks" / "REAL_WORLD_CHALLENGE_SUITE.md"
    if not path.exists():
        return
    seen: set[str] = set()
    duplicates: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        match = CHALLENGE_ID.match(line)
        if not match:
            continue
        case_id = match.group(1)
        if case_id in seen:
            duplicates.add(case_id)
        seen.add(case_id)
    if len(seen) < 80:
        errors.append(
            f"challenge suite has only {len(seen)} unique case IDs; expected at least 80"
        )
    if duplicates:
        errors.append(f"duplicate challenge IDs: {sorted(duplicates)}")


def check_runtime_source(errors: list[str]) -> None:
    for path in iter_runtime_python():
        try:
            source = path.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(path))
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"cannot parse runtime source {path.relative_to(ROOT)}: {exc}")
            continue

        for node in ast.walk(tree):
            if isinstance(node, ast.Name) and node.id in FORBIDDEN_RUNTIME_NAMES:
                errors.append(
                    f"{path.relative_to(ROOT)}:{node.lineno}: legacy quantized-model "
                    f"constant {node.id} must be removed; KEN has no model-load path"
                )

            if isinstance(node, ast.Import):
                for alias in node.names:
                    root_name = alias.name.split(".", 1)[0]
                    if root_name in FORBIDDEN_IMPORT_ROOTS:
                        errors.append(
                            f"{path.relative_to(ROOT)}:{node.lineno}: forbidden "
                            f"external model import {alias.name}"
                        )

            if isinstance(node, ast.ImportFrom) and node.module:
                root_name = node.module.split(".", 1)[0]
                if root_name in FORBIDDEN_IMPORT_ROOTS:
                    errors.append(
                        f"{path.relative_to(ROOT)}:{node.lineno}: forbidden "
                        f"external model import from {node.module}"
                    )

            if isinstance(node, ast.Call):
                func = node.func
                if (
                    isinstance(func, ast.Attribute)
                    and func.attr in {"run", "Popen", "call", "check_call", "check_output"}
                    and any(
                        kw.arg == "shell"
                        and isinstance(kw.value, ast.Constant)
                        and kw.value.value is True
                        for kw in node.keywords
                    )
                ):
                    errors.append(
                        f"{path.relative_to(ROOT)}:{node.lineno}: shell=True is "
                        "blocked; use a typed allowlisted adapter and argv array"
                    )


def main() -> int:
    errors: list[str] = []
    check_required_files(errors)
    check_challenge_suite(errors)
    check_runtime_source(errors)

    if errors:
        print("KEN policy contract: FAIL")
        for item in errors:
            print(f" - {item}")
        return 1

    print("KEN policy contract: PASS")
    print(f" - {len(REQUIRED_FILES)} required policy artifacts present")
    print(" - challenge IDs are unique and meet the minimum suite size")
    print(" - runtime source has no detected legacy model constants/imports")
    print(" - runtime source has no detected subprocess shell=True calls")
    print("Note: this static check does not prove runtime safety or diagnosis quality.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
