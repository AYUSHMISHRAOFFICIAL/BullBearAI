"""Local environment setup helper.

Creates a virtual environment and prints the exact install commands. This helper
does not download financial data or create configuration secrets.

Usage::

    python scripts/setup_environment.py
    python scripts/setup_environment.py --install
"""

from __future__ import annotations

import argparse
import subprocess
import sys
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VENV_DIR = ROOT / ".venv"


def create_venv() -> Path:
    """Create ``.venv`` at the repository root if it does not exist."""
    if not VENV_DIR.exists():
        venv.EnvBuilder(with_pip=True).create(VENV_DIR)
    return VENV_DIR


def install_development_requirements() -> int:
    """Install development requirements into the local virtual environment."""
    python = VENV_DIR / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    command = [str(python), "-m", "pip", "install", "-r", "requirements-dev.txt", "-e", "."]
    return subprocess.call(command, cwd=ROOT)


def main(argv: list[str] | None = None) -> int:
    """Run the setup helper."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--install",
        action="store_true",
        help="also install requirements-dev.txt and the editable package",
    )
    args = parser.parse_args(argv)

    venv_dir = create_venv()
    print(f"Virtual environment ready: {venv_dir}")
    if args.install:
        return install_development_requirements()

    print("Next steps:")
    print("  Windows: .venv\\Scripts\\activate")
    print("  macOS/Linux: source .venv/bin/activate")
    print("  python -m pip install -r requirements-dev.txt")
    print("  python -m pip install -e .")
    print("  copy .env.example .env   (then edit locally)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
