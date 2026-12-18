#!/usr/bin/env python3
"""Reproduce the Gate 7 cryptographic solve from the real payload artifacts."""
from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
import base64
import hashlib
import json
import re

from ctf_common import artifact, gate, load_manifest, repo_path, sha256_file

PYTHON_311_MAGIC = bytes.fromhex("cb0d0d0a")
PAYLOAD_RE = re.compile(rb"gAAAA[A-Za-z0-9_+/\-]+==")
PIN_RE = re.compile(r"EGO_FILTER\s*\] \[FATAL\s*\] .*?forced: (\d+)")
WARN_RE = re.compile(r"BCI_GATE\s*\] \[WARN\s*\] temporary semantic token rejected sequence: (\d+)")


def solve(pyc_path, void_path, log_path) -> dict:
    try:
        from cryptography.fernet import Fernet
    except ImportError as exc:
        raise RuntimeError("Gate 7 verification requires cryptography: python3 -m pip install -r requirements.txt") from exc

    corrupted = pyc_path.read_bytes()
    if corrupted[:4] != b"\0" * 4:
        raise ValueError("upload_core.pyc does not have the documented wiped magic bytes")
    repaired = PYTHON_311_MAGIC + corrupted[4:]

    payload_match = PAYLOAD_RE.search(corrupted)
    if not payload_match:
        raise ValueError("embedded Fernet payload not found in upload_core.pyc")
    payload = payload_match.group(0)

    void_data = void_path.read_bytes()
    void_size = len(void_data)
    void_unique_bytes = len(set(void_data))
    void_is_asterisks = void_data == b"*" * void_size
    void_hash = hashlib.sha256(void_data).hexdigest()

    warn_sequences = []
    fatal_pins = []
    fatal_lines = []
    with log_path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_number, line in enumerate(handle, 1):
            warn = WARN_RE.search(line)
            if warn:
                warn_sequences.append(int(warn.group(1)))
            fatal = PIN_RE.search(line)
            if fatal:
                fatal_pins.append(fatal.group(1))
                fatal_lines.append(line_number)

    if len(fatal_pins) != 1:
        raise ValueError(f"expected exactly one fatal PIN line, found {len(fatal_pins)}")
    pin = fatal_pins[0]

    key_material = (void_hash + pin).encode("ascii")
    derived_key = base64.urlsafe_b64encode(hashlib.sha256(key_material).digest())
    decrypted = Fernet(derived_key).decrypt(payload).decode("utf-8")
    flag_match = re.search(r"iFound\{[^}\r\n]+\}", decrypted)
    if not flag_match:
        raise ValueError(f"decrypted payload did not contain a flag: {decrypted!r}")

    return {
        "wiped_magic_hex": corrupted[:4].hex(),
        "repair_magic_hex": PYTHON_311_MAGIC.hex(),
        "repair_changes_only_first_four_bytes": corrupted[4:] == repaired[4:],
        "payload_bytes": len(payload),
        "void_size": void_size,
        "void_size_is_42_mib": void_size == 42 * 1024 * 1024,
        "void_unique_bytes": void_unique_bytes,
        "void_is_asterisks": void_is_asterisks,
        "void_sha256": void_hash,
        "warn_decoy_count": len(warn_sequences),
        "fatal_pin": pin,
        "fatal_lines": fatal_lines,
        "decrypted_payload": decrypted,
        "plaintext": flag_match.group(0),
        "pyc_sha256": sha256_file(pyc_path),
        "void_file_sha256": sha256_file(void_path),
        "log_sha256": sha256_file(log_path),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    manifest = load_manifest()
    pyc_rel = "gate-7/assets/Gate7_Payload/upload_core.pyc"
    void_rel = "gate-7/assets/Gate7_Payload/neural_void.bin"
    log_rel = "gate-7/assets/Gate7_Payload/bci_diagnostic.log"
    result = solve(repo_path(pyc_rel), repo_path(void_rel), repo_path(log_rel))

    expected_flag = gate(manifest, 7)["canonical_flag"]
    result["expected_flag"] = expected_flag
    result["matches_manifest_flag"] = result["plaintext"] == expected_flag
    result["matches_pyc_hash"] = result["pyc_sha256"] == artifact(manifest, pyc_rel)["sha256"]
    result["matches_void_hash"] = result["void_file_sha256"] == artifact(manifest, void_rel)["sha256"]
    result["matches_log_hash"] = result["log_sha256"] == artifact(manifest, log_rel)["sha256"]

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"pyc wiped magic: {result['wiped_magic_hex']} -> repaired magic {result['repair_magic_hex']}")
        print(f"neural void: {result['void_size']} bytes / 42 MiB={result['void_size_is_42_mib']} / unique bytes={result['void_unique_bytes']} / all asterisks={result['void_is_asterisks']}")
        print(f"neural void sha256: {result['void_sha256']}")
        print(f"BCI decoy WARN sequences: {result['warn_decoy_count']}")
        print(f"unique fatal PIN line {result['fatal_lines'][0]}: {result['fatal_pin']}")
        print(f"decrypted payload: {result['decrypted_payload'].strip()}")
        print(f"flag: {result['plaintext']}")
        print(f"manifest match: {all(result[key] for key in result if key.startswith('matches_'))}")

    checks = [
        result["matches_manifest_flag"],
        result["matches_pyc_hash"],
        result["matches_void_hash"],
        result["matches_log_hash"],
        result["void_size_is_42_mib"],
        result["void_is_asterisks"],
        result["warn_decoy_count"] == 99,
        result["fatal_pin"] == "142857",
    ]
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
