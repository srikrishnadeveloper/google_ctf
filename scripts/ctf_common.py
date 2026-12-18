#!/usr/bin/env python3
"""Shared helpers for the Seven Gates artifact verification scripts."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST_PATH = ROOT / "ctf-manifest.json"


def repo_path(path: str) -> Path:
    return ROOT / path


def load_manifest() -> dict:
    return json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while True:
            chunk = handle.read(chunk_size)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def artifact(manifest: dict, path: str) -> dict:
    for item in manifest["artifacts"]:
        if item["path"] == path:
            return item
    raise KeyError(f"artifact not declared in manifest: {path}")


def gate(manifest: dict, number: int) -> dict:
    for item in manifest["gates"]:
        if item["gate"] == number:
            return item
    raise KeyError(f"gate not declared in manifest: {number}")
