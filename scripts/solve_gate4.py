#!/usr/bin/env python3
"""Extract and verify the Gate 4 flag from the real Linux ELF artifact."""
from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
import json
import re

from ctf_common import artifact, gate, load_manifest, repo_path, sha256_file

EXPECTED_CIPHER_HEX = "6a4770766f657c7732645531737a537053707a416d347e"


def extract_movabs_cipher(data: bytes) -> tuple[int, bytes]:
    """Find the three adjacent RAX/RDX/RAX immediate stores used by decrypt_flag."""
    for first in re.finditer(b"\x48\xb8", data):
        window_start = first.start()
        window = data[window_start:window_start + 80]
        second = re.search(b"\x48\xba", window[2:20])
        third = re.search(b"\x48\xb8", window[2:45])
        if not second or not third:
            continue

        first_pos = 0
        second_pos = 2 + second.start()
        third_pos = 2 + third.start()
        if not (first_pos < second_pos < third_pos):
            continue

        part1 = window[first_pos + 2:first_pos + 10]
        part2 = window[second_pos + 2:second_pos + 10]
        part3 = window[third_pos + 2:third_pos + 10]
        encoded = (part1 + part2 + part3).split(b"\0", 1)[0]
        if len(encoded) < 8:
            continue
        try:
            decoded = bytes(byte - 1 for byte in encoded).decode("ascii")
        except (ValueError, UnicodeDecodeError):
            continue
        if re.fullmatch(r"iFound\{[^}\r\n]+\}", decoded):
            return window_start, encoded
    raise ValueError("decrypt_flag immediate-byte cipher not found in ELF")


def solve(binary_path) -> dict:
    data = binary_path.read_bytes()
    offset, encoded = extract_movabs_cipher(data)
    decoded = bytes(byte - 1 for byte in encoded).decode("ascii")
    return {
        "offset": offset,
        "cipher_hex": encoded.hex(),
        "expected_cipher_hex": EXPECTED_CIPHER_HEX,
        "matches_expected_cipher": encoded.hex() == EXPECTED_CIPHER_HEX,
        "plaintext": decoded,
        "sha256": sha256_file(binary_path),
        "bytes": binary_path.stat().st_size,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    manifest = load_manifest()
    path = "gate-4/assets/son_of_gaia_assets/son_linux"
    expected_artifact = artifact(manifest, path)
    result = solve(repo_path(path))
    expected_flag = gate(manifest, 4)["canonical_flag"]
    result["expected_flag"] = expected_flag
    result["matches_manifest_flag"] = result["plaintext"] == expected_flag
    result["matches_manifest_hash"] = result["sha256"] == expected_artifact["sha256"]
    result["matches_manifest_size"] = result["bytes"] == expected_artifact["bytes"]

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"artifact: {path}")
        print(f"sha256: {result['sha256']}")
        print(f"embedded cipher offset: {result['offset']}")
        print(f"off-by-one plaintext: {result['plaintext']}")
        print(f"manifest match: {result['matches_manifest_flag'] and result['matches_manifest_hash'] and result['matches_manifest_size']}")

    return 0 if all(
        [result["matches_manifest_flag"], result["matches_manifest_hash"], result["matches_manifest_size"], result["matches_expected_cipher"]]
    ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
