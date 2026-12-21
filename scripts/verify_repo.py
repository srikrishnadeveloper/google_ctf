#!/usr/bin/env python3
"""Streaming repository integrity and reproducibility validator for Seven Gates of Shell."""
from __future__ import annotations

import json
import subprocess
import sys

sys.dont_write_bytecode = True
import time
from pathlib import Path

from ctf_common import ROOT, artifact, gate, load_manifest, repo_path, sha256_file

CANONICAL_DOCS = [
    "README.md",
    "SUMMARY.md",
    "timeline.md",
    "tools_used.md",
    "docs/REPRODUCIBILITY.md",
    "docs/EVIDENCE_INDEX.md",
    "gate-0/README.md",
    "gate-1/README.md",
    "gate-2/README.md",
    "gate-3/README.md",
    "gate-4/README.md",
    "gate-5/README.md",
    "gate-6/README.md",
    "gate-7/README.md",
    "gate-1/assets/README.md",
    "gate-2/assets/README.md",
    "gate-3/assets/README.md",
    "gate-4/assets/README.md",
    "gate-5/assets/README.md",
    "gate-6/assets/README.md",
    "gate-7/assets/README.md",
]

RETIRED_FALSE_FLAGS = [
    "iFound{r3v3r53_3ng1n33}",
    "iFound{t3l3m3try_1s_k3y}",
    "iFound{st3g0_1s_h1dd3n}",
    "iFound{f1n4l_br34kthr0ugh}",
]

passed = 0
failed = 0


def report(ok: bool, name: str, detail: str = "") -> bool:
    global passed, failed
    if ok:
        passed += 1
        print(f"[PASS] {name}" + (f" — {detail}" if detail else ""), flush=True)
    else:
        failed += 1
        print(f"[FAIL] {name}" + (f" — {detail}" if detail else ""), flush=True)
    return ok


def run_solver(script: str) -> dict:
    start = time.time()
    proc = subprocess.run(
        [sys.executable, str(ROOT / "scripts" / script), "--json"],
        cwd=ROOT,
        text=True,
        capture_output=True,
        timeout=120,
    )
    elapsed = time.time() - start
    if proc.returncode != 0:
        raise RuntimeError(f"{script} failed after {elapsed:.1f}s\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    result = json.loads(proc.stdout)
    result["_elapsed_seconds"] = round(elapsed, 2)
    return result


def main() -> int:
    started = time.time()
    print("Seven Gates of Shell repository verification", flush=True)
    print("Progress streams check-by-check; large log hashing can take a few seconds.", flush=True)

    manifest = load_manifest()
    report(manifest.get("schema_version") == 1, "manifest schema version", str(manifest.get("schema_version")))
    report(manifest["event"]["name"] == "Seven Gates of Shell", "canonical event name", manifest["event"]["name"])
    report(len(manifest["gates"]) == 8, "eight gate entries declared", str(len(manifest["gates"])))
    flags = [item["canonical_flag"] for item in manifest["gates"]]
    report(len(flags) == len(set(flags)), "canonical flags unique", str(len(flags)))

    artifacts_ok = True
    for item in manifest["artifacts"]:
        path = repo_path(item["path"])
        exists = path.is_file()
        artifacts_ok &= report(exists, f"artifact exists: {item['path']}")
        if exists:
            artifacts_ok &= report(path.stat().st_size == item["bytes"], f"artifact size: {item['path']}", f"{path.stat().st_size} bytes")
            artifacts_ok &= report(sha256_file(path) == item["sha256"], f"artifact sha256: {item['path']}", item["sha256"][:16] + "…")

    completion = manifest["event"]["completion_evidence"]
    completion_path = repo_path(completion["path"])
    report(completion_path.is_file(), "completion screenshot exists", completion["path"])
    if completion_path.is_file():
        report(sha256_file(completion_path) == completion["sha256"], "completion screenshot sha256", completion["observed_text"])

    for item in manifest["gates"]:
        report(repo_path(item["writeup"]).is_file(), f"gate {item['gate']} canonical writeup exists", item["writeup"])

    print("[INFO] running executable artifact solvers", flush=True)
    g4 = run_solver("solve_gate4.py")
    report(g4["plaintext"] == gate(manifest, 4)["canonical_flag"], "Gate 4 solver flag", g4["plaintext"])
    report(g4["matches_manifest_hash"] and g4["matches_manifest_size"], "Gate 4 binary provenance", g4["sha256"][:16] + "…")

    g5 = run_solver("solve_gate5.py")
    report(g5["plaintext"] == gate(manifest, 5)["canonical_flag"], "Gate 5 solver flag", g5["plaintext"])
    report(g5["fragment_count"] == 4, "Gate 5 four quiet fragments", str(g5["fragment_count"]))
    report(g5["access_entries"] == 100000, "Gate 5 access-entry count", str(g5["access_entries"]))
    report(
        g5["unique_paths"] == 17 and g5["unique_endpoint_paths"] == 14 and g5["unparsed_access_lines"] == 0,
        "Gate 5 request-target accounting",
        f"{g5['unique_paths']} raw targets / {g5['unique_endpoint_paths']} endpoint paths / {g5['unparsed_access_lines']} unparsed rows",
    )

    g6 = run_solver("solve_gate6.py")
    report(g6["password"] == "I_Am_Awesome", "Gate 6 hidden archive password", g6["password"])
    report(g6["wrong_writeup_password_rejected"], "Gate 6 obsolete writeup password rejected")
    report(g6["visual_transcription"] == gate(manifest, 6)["canonical_flag"], "Gate 6 visual flag transcription", g6["visual_transcription"])
    report(g6["matches_member_hash"] and g6["matches_member_size"], "Gate 6 decrypted member provenance", g6["member_sha256"][:16] + "…")
    extracted_copy = repo_path("gate-6/assets/telemetry_data.png")
    report(extracted_copy.is_file(), "Gate 6 extracted telemetry copy exists")
    if extracted_copy.is_file():
        report(sha256_file(extracted_copy) == g6["member_sha256"], "Gate 6 extracted copy byte-identical", f"{extracted_copy.stat().st_size} bytes")

    g7 = run_solver("solve_gate7.py")
    report(g7["plaintext"] == gate(manifest, 7)["canonical_flag"], "Gate 7 decrypted flag", g7["plaintext"])
    report(g7["void_size_is_42_mib"] and g7["void_is_asterisks"], "Gate 7 void truth", f"{g7['void_size']} bytes, {g7['void_unique_bytes']} unique byte")
    report(g7["warn_decoy_count"] == 99 and g7["fatal_pin"] == "142857", "Gate 7 BCI signal separation", f"99 decoys + PIN {g7['fatal_pin']}")
    report(g7["matches_pyc_hash"] and g7["matches_void_hash"] and g7["matches_log_hash"], "Gate 7 artifact provenance")

    docs_ok = True
    for rel in CANONICAL_DOCS:
        path = repo_path(rel)
        exists = path.is_file()
        docs_ok &= report(exists, f"canonical doc exists: {rel}")
        if exists:
            text = path.read_text(encoding="utf-8", errors="replace")
            bad_lines = []
            for line_number, line in enumerate(text.splitlines(), 1):
                for retired in RETIRED_FALSE_FLAGS:
                    if retired not in line:
                        continue
                    lower = line.lower()
                    correction_markers = [
                        "incorrect", "false", "older", "obsolete", "not byte-accurate",
                        "near-miss", "placeholder", "contradicted", "rejected", "replaces",
                    ]
                    if not any(marker in lower for marker in correction_markers):
                        bad_lines.append(f"line {line_number}: {retired}")
            docs_ok &= report(not bad_lines, f"retired false flags only corrective in: {rel}", "; ".join(bad_lines) if bad_lines else "clean")

    for item in manifest["gates"]:
        writeup = repo_path(item["writeup"])
        if writeup.is_file():
            text = writeup.read_text(encoding="utf-8", errors="replace")
            docs_ok &= report(item["canonical_flag"] in text, f"gate {item['gate']} writeup contains canonical flag", item["canonical_flag"])

    readme = repo_path("README.md").read_text(encoding="utf-8", errors="replace")
    report("Seven Gates of Shell" in readme and "Seven Gates of Shells" not in readme, "root README canonical event naming")
    report("self-reported" in readme.lower() and "rank" in readme.lower(), "root README labels rank claim boundary")
    report("2:40:32" in readme and "6 hours" not in readme.lower(), "root README completion-time correction")

    repro = repo_path("docs/REPRODUCIBILITY.md").read_text(encoding="utf-8", errors="replace")
    for command in ["solve_gate4.py", "solve_gate5.py", "solve_gate6.py", "solve_gate7.py", "verify_repo.py"]:
        report(command in repro, f"reproducibility guide documents {command}")

    for script in sorted((ROOT / "scripts").glob("*.py")):
        try:
            compile(script.read_text(encoding="utf-8"), str(script), "exec")
            report(True, f"python syntax: {script.name}")
        except SyntaxError as exc:
            report(False, f"python syntax: {script.name}", str(exc))

    elapsed = time.time() - started
    print(f"[SUMMARY] {passed} passed, {failed} failed in {elapsed:.1f}s", flush=True)
    return 0 if failed == 0 and artifacts_ok and docs_ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
