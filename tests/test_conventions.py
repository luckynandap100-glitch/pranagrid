"""Architectural and code-quality convention tests."""

from __future__ import annotations

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / "src"
JS_DIR = ROOT / "static" / "js"


def test_python_files_stay_modular() -> None:
    """Every backend Python file must remain concise (<= 130 lines)."""
    for path in SRC_DIR.rglob("*.py"):
        lines = path.read_text(encoding="utf-8").splitlines()
        assert len(lines) <= 130, f"{path.relative_to(ROOT)} has {len(lines)} lines"


def test_js_files_stay_modular() -> None:
    """Every frontend ES6 module must remain concise (<= 100 lines)."""
    for path in JS_DIR.glob("*.js"):
        lines = path.read_text(encoding="utf-8").splitlines()
        assert len(lines) <= 100, f"{path.relative_to(ROOT)} has {len(lines)} lines"


def test_domain_layer_has_no_web_imports() -> None:
    """Pure domain modules must never import FastAPI, Starlette, or google.genai."""
    forbidden = {"fastapi", "starlette", "google"}
    for path in (SRC_DIR / "domain").glob("*.py"):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name.split(".")[0] not in forbidden
            elif isinstance(node, ast.ImportFrom) and node.module:
                assert node.module.split(".")[0] not in forbidden
