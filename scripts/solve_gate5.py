#!/usr/bin/env python3
"""Extract and verify the Gate 5 flag from the real nginx access-log artifact."""
from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
import json
import re
from collections import Counter

from ctf_common import artifact, gate, load_manifest, repo_path, sha256_file

FRAGMENT_RE = re.compile(r"/telemetry/glyph\?attempt=(\d+)&fragment=([0-9a-fA-F]+)")
REQUEST_RE = re.compile(r'"([A-Z]+) (.+) HTTP/[^" ]+"')


def solve(log_path) -> dict:
    total_lines = 0
    access_entries = 0
    malformed_research_lines = 0
    targets = Counter()
    endpoint_paths = Counter()
    fragments = []

    with log_path.open("r", encoding="utf-8", errors="replace") as handle:
        for line_number, line in enumerate(handle, 1):
            line = line.rstrip("\n")
            if line and not line.startswith("#"):
                access_entries += 1
            total_lines += 1

            fragment = FRAGMENT_RE.search(line)
            if fragment:
                fragments.append({
                    "line": line_number,
                    "attempt": int(fragment.group(1)),
                    "fragment_hex": fragment.group(2).lower(),
                })

            request = REQUEST_RE.search(line)
            if request:
                target = request.group(2)
                targets[target] += 1
                endpoint_paths[target.split("?", 1)[0]] += 1
            elif line and not line.startswith("#"):
                malformed_research_lines += 1

    if [item["attempt"] for item in fragments] != sorted(item["attempt"] for item in fragments):
        raise ValueError("telemetry fragments are not in attempt order in the log")
    if [item["attempt"] for item in fragments] != list(range(1, len(fragments) + 1)):
        raise ValueError("telemetry fragment attempts are not contiguous from 1")

    combined_hex = "".join(item["fragment_hex"] for item in fragments)
    try:
        decoded = bytes.fromhex(combined_hex).decode("ascii")
    except (ValueError, UnicodeDecodeError) as exc:
        raise ValueError("combined telemetry fragments are not ASCII hex") from exc

    return {
        "total_lines": total_lines,
        "access_entries": access_entries,
        "unparsed_access_lines": malformed_research_lines,
        "unique_paths": len(targets),
        "unique_endpoint_paths": len(endpoint_paths),
        "top_paths": targets.most_common(8),
        "fragment_count": len(fragments),
        "fragments": fragments,
        "combined_hex": combined_hex,
        "plaintext": decoded,
        "sha256": sha256_file(log_path),
        "bytes": log_path.stat().st_size,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    manifest = load_manifest()
    path = "gate-5/assets/swarm.log.txt"
    expected_artifact = artifact(manifest, path)
    result = solve(repo_path(path))
    expected_flag = gate(manifest, 5)["canonical_flag"]
    result["expected_flag"] = expected_flag
    result["matches_manifest_flag"] = result["plaintext"] == expected_flag
    result["matches_manifest_hash"] = result["sha256"] == expected_artifact["sha256"]
    result["matches_manifest_size"] = result["bytes"] == expected_artifact["bytes"]

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"artifact: {path}")
        print(f"lines: {result['total_lines']} total / {result['access_entries']} access entries")
        print(f"unique raw request targets: {result['unique_paths']}")
        print(f"unique endpoint paths (query stripped): {result['unique_endpoint_paths']}")
        print(f"unparsed access rows: {result['unparsed_access_lines']}")
        print("quiet telemetry fragments:")
        for item in result["fragments"]:
            print(f"  attempt {item['attempt']} line {item['line']}: {item['fragment_hex']}")
        print(f"combined hex: {result['combined_hex']}")
        print(f"decoded flag: {result['plaintext']}")
        print(f"manifest match: {result['matches_manifest_flag'] and result['matches_manifest_hash'] and result['matches_manifest_size']}")

    return 0 if all(
        [
            result["matches_manifest_flag"],
            result["matches_manifest_hash"],
            result["matches_manifest_size"],
            result["fragment_count"] == 4,
            result["access_entries"] == 100000,
        ]
    ) else 1


if __name__ == "__main__":
    raise SystemExit(main())
