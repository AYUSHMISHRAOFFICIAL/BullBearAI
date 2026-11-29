"""Application entry point placeholder.

Responsibility: parse CLI arguments, bootstrap configuration/logging, and dispatch
to the planned ingestion, API, or dashboard commands.

TODO: add a real CLI (e.g. argparse) once the command handlers exist.
"""

from __future__ import annotations


def main(argv: list[str] | None = None) -> int:
    """Run the entry point. No application behavior is implemented yet."""
    # TODO: dispatch argv to ingestion / API / dashboard handlers.
    del argv
    print("bull-bear-ai: scaffold only; no application commands are implemented yet.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
