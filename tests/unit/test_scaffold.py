"""Sanity tests for the repository scaffold.

These tests verify structure and configuration only; they do not assert any
financial behavior because no application logic is implemented yet.
"""

from __future__ import annotations

from pathlib import Path

import yaml

from bull_bear_ai import __version__
from bull_bear_ai.main import main

ROOT = Path(__file__).resolve().parents[2]


def test_package_version_is_scaffold_version() -> None:
    assert __version__ == "0.0.1"


def test_source_layout_exists() -> None:
    assert (ROOT / "src/bull_bear_ai/ingestion/providers/india").is_dir()
    assert (ROOT / "src/bull_bear_ai/agents").is_dir()
    assert (ROOT / "docs/architecture").is_dir()


def test_company_universe_contains_no_records() -> None:
    data = yaml.safe_load((ROOT / "config/company_universe.yaml").read_text(encoding="utf-8"))
    assert data["universe"]["companies"] == []


def test_data_directories_have_no_committed_datasets() -> None:
    for name in ("raw", "interim", "processed", "external"):
        files = [p.name for p in (ROOT / "data" / name).iterdir()]
        assert files == [".gitkeep"]


def test_main_entry_point_is_a_safe_placeholder(capsys: object) -> None:
    assert main([]) == 0
    captured = capsys.readouterr()  # type: ignore[attr-defined]
    assert "scaffold only" in captured.out
