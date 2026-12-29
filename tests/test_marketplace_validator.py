"""Testes automatizados do validador de Plugins para Marketplaces de IA."""

from __future__ import annotations

from pathlib import Path

from scripts.validate_plugin_marketplace import validate_plugin_bundle

ROOT = Path(__file__).resolve().parent.parent


def test_plugin_template_passes_marketplace_validator() -> None:
    errors, stats = validate_plugin_bundle(ROOT / "plugin-template")
    assert errors == [], f"Template oficial deveria passar sem erros: {errors}"
    assert stats["eager_tools"] == 2
    assert stats["skill_tokens"] < 400
