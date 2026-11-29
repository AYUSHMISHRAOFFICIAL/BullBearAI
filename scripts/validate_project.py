"""Scaffold validation helper.

Checks the repository layout, Python syntax, module imports, TOML metadata, and
YAML configuration. It does not run tests or modify project files.

Usage::

    python scripts/validate_project.py
"""

from __future__ import annotations

import importlib
import sys
import tomllib
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
EXCLUDED_DIRS = {
    ".git",
    ".venv",
    "__pycache__",
    ".pytest_cache",
    ".ruff_cache",
    ".mypy_cache",
    "htmlcov",
}

REQUIRED_PATHS = [
    "README.md",
    "LICENSE",
    ".gitignore",
    ".env.example",
    "pyproject.toml",
    "requirements.txt",
    "requirements-dev.txt",
    "Makefile",
    "docs/architecture/system-overview.md",
    "docs/architecture/data-pipeline.md",
    "docs/architecture/agentic-architecture.md",
    "docs/architecture/financial-data-model.md",
    "docs/development/setup.md",
    "docs/development/roadmap.md",
    "docs/research/data-sources.md",
    "docs/research/xbrl-notes.md",
    "config/settings.yaml",
    "config/company_universe.yaml",
    "config/logging.yaml",
    "notebooks/README.md",
    "src/bull_bear_ai/__init__.py",
    "src/bull_bear_ai/main.py",
    "tests/unit/.gitkeep",
    "tests/integration/.gitkeep",
    "tests/fixtures/.gitkeep",
    "scripts/setup_environment.py",
    ".github/workflows/tests.yml",
]


def iter_project_files() -> list[Path]:
    """Return tracked-style project files, skipping caches and virtualenvs."""
    found: list[Path] = []
    for path in sorted(ROOT.rglob("*")):
        if any(part in EXCLUDED_DIRS for part in path.parts):
            continue
        if path.is_file():
            found.append(path)
    return found


def print_tree() -> None:
    """Print the current repository tree."""
    print("Project tree:")
    for path in iter_project_files():
        print(f"  {path.relative_to(ROOT).as_posix()}")


def check_paths() -> list[str]:
    """Verify that all required scaffold files exist."""
    return [f"missing required path: {rel}" for rel in REQUIRED_PATHS if not (ROOT / rel).exists()]


def check_syntax() -> list[str]:
    """Compile every project Python file to catch syntax errors."""
    errors: list[str] = []
    for path in iter_project_files():
        if path.suffix != ".py":
            continue
        try:
            compile(path.read_text(encoding="utf-8"), str(path), "exec")
        except SyntaxError as exc:
            errors.append(f"syntax error in {path.relative_to(ROOT).as_posix()}: {exc}")
    return errors


def check_imports() -> list[str]:
    """Import every application module to verify the package graph is sound."""
    source_root = SRC / "bull_bear_ai"
    if str(SRC) not in sys.path:
        sys.path.insert(0, str(SRC))

    module_names: list[str] = []
    for path in sorted(source_root.rglob("*.py")):
        parts = list(path.relative_to(SRC).with_suffix("").parts)
        if parts[-1] == "__init__":
            parts.pop()
        module_names.append(".".join(parts))

    errors: list[str] = []
    for module_name in module_names:
        try:
            importlib.import_module(module_name)
        except Exception as exc:  # noqa: BLE001 - report any import failure honestly
            errors.append(f"import failed for {module_name}: {type(exc).__name__}: {exc}")
    return errors


def check_toml() -> list[str]:
    """Parse pyproject.toml and confirm basic project metadata."""
    try:
        data: dict[str, Any] = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError) as exc:
        return [f"pyproject.toml is invalid: {exc}"]

    errors: list[str] = []
    if data.get("project", {}).get("name") != "bull-bear-ai":
        errors.append("pyproject.toml: unexpected project name")
    return errors


def check_yaml() -> list[str]:
    """Parse all YAML configuration and workflow files."""
    try:
        import yaml
    except ImportError:
        return ["PyYAML is not installed; cannot validate YAML configuration"]

    errors: list[str] = []
    yaml_paths = sorted((ROOT / "config").glob("*.yaml")) + [ROOT / ".github/workflows/tests.yml"]
    for path in yaml_paths:
        try:
            result = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"invalid YAML in {path.relative_to(ROOT).as_posix()}: {exc}")
            continue
        if not isinstance(result, dict):
            errors.append(f"{path.relative_to(ROOT).as_posix()} must contain a mapping")
    return errors


def check_gitignore() -> list[str]:
    """Confirm that secrets and local datasets are ignored."""
    text = (ROOT / ".gitignore").read_text(encoding="utf-8")
    required_patterns = [".env", "data/raw/*", "*.csv", "__pycache__/"]
    return [f".gitignore missing pattern: {p}" for p in required_patterns if p not in text]


def main() -> int:
    """Run all checks and return a process exit code."""
    print_tree()
    checks = {
        "paths": check_paths,
        "syntax": check_syntax,
        "imports": check_imports,
        "pyproject.toml": check_toml,
        "YAML": check_yaml,
        ".gitignore": check_gitignore,
    }

    failures: list[str] = []
    for name, check in checks.items():
        errors = check()
        status = "OK" if not errors else "FAILED"
        print(f"[{status}] {name}")
        failures.extend(errors)

    if failures:
        print("\nValidation failures:")
        for failure in failures:
            print(f"  - {failure}")
        return 1

    print("\nAll scaffold checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
