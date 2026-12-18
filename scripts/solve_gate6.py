#!/usr/bin/env python3
"""Extract and verify the Gate 6 steganography/archive evidence."""
from __future__ import annotations

import argparse
import sys

sys.dont_write_bytecode = True
import hashlib
import json
import re
import zipfile

from ctf_common import artifact, gate, load_manifest, repo_path, sha256_file


def extract_interleaved_rgb_lsb_text(image_path):
    try:
        import numpy as np
        from PIL import Image
    except ImportError as exc:
        raise RuntimeError("Gate 6 verification requires Pillow and numpy: python3 -m pip install -r requirements.txt") from exc

    pixels = np.array(Image.open(image_path).convert("RGB"), dtype=np.uint8)
    bits = (pixels & 1).reshape(-1)
    payload = np.packbits(bits).tobytes()
    runs = re.findall(rb"[ -~]{8,}", payload)
    return payload, runs


def solve(image_path, archive_path) -> dict:
    payload, printable_runs = extract_interleaved_rgb_lsb_text(image_path)
    password = None
    for run in printable_runs:
        if run == b"I_Am_Awesome":
            password = run.decode("ascii")
            break
    if password is None:
        raise ValueError("I_Am_Awesome password marker not found in interleaved RGB LSB plane")

    wrong_password_rejected = False
    with zipfile.ZipFile(archive_path) as archive:
        names = archive.namelist()
        if names != ["telemetry_data.png"]:
            raise ValueError(f"unexpected archive members: {names}")
        try:
            archive.read(names[0], pwd=b"gaia_reveals_all_secrets123")
        except RuntimeError:
            wrong_password_rejected = True
        member = archive.read(names[0], pwd=password.encode("ascii"))

    if not member.startswith(b"\x89PNG\r\n\x1a\n"):
        raise ValueError("decrypted member is not a PNG")

    dimensions = None
    try:
        from PIL import Image
        import io
        with Image.open(io.BytesIO(member)) as image:
            dimensions = list(image.size)
    except ImportError:
        pass

    return {
        "password": password,
        "password_run_index": printable_runs.index(b"I_Am_Awesome"),
        "printable_run_count": len(printable_runs),
        "wrong_writeup_password_rejected": wrong_password_rejected,
        "archive_members": names,
        "member_bytes": len(member),
        "member_sha256": hashlib.sha256(member).hexdigest(),
        "member_png_dimensions": dimensions,
        "image_sha256": sha256_file(image_path),
        "archive_sha256": sha256_file(archive_path),
        "image_bytes": image_path.stat().st_size,
        "archive_bytes": archive_path.stat().st_size,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    manifest = load_manifest()
    image_rel = "gate-6/assets/milkyway.png"
    archive_rel = "gate-6/assets/revelation.zip"
    result = solve(repo_path(image_rel), repo_path(archive_rel))

    image_manifest = artifact(manifest, image_rel)
    archive_manifest = artifact(manifest, archive_rel)
    derived = manifest["derived_artifacts"][0]
    expected_flag = gate(manifest, 6)["canonical_flag"]
    result["expected_flag"] = expected_flag
    result["visual_transcription"] = derived["visual_transcription"]
    result["matches_manifest_flag"] = derived["visual_transcription"] == expected_flag
    result["matches_manifest_password"] = result["password"] == derived["password"]
    result["matches_member_hash"] = result["member_sha256"] == derived["sha256"]
    result["matches_member_size"] = result["member_bytes"] == derived["bytes"]
    result["matches_image_hash"] = result["image_sha256"] == image_manifest["sha256"]
    result["matches_archive_hash"] = result["archive_sha256"] == archive_manifest["sha256"]

    if args.json:
        print(json.dumps(result, indent=2, sort_keys=True))
    else:
        print(f"carrier image: {image_rel}")
        print("interleaved RGB bit-0 msb-first extraction")
        print(f"archive password: {result['password']}")
        print(f"obsolete writeup password rejected: {result['wrong_writeup_password_rejected']}")
        print(f"decrypted member: telemetry_data.png / {result['member_bytes']} bytes / sha256 {result['member_sha256']}")
        print(f"member dimensions: {result['member_png_dimensions']}")
        print(f"visible transcription: {result['visual_transcription']}")
        print(f"manifest match: {all(result[key] for key in result if key.startswith('matches_'))}")

    checks = [
        result["matches_manifest_flag"],
        result["matches_manifest_password"],
        result["matches_member_hash"],
        result["matches_member_size"],
        result["matches_image_hash"],
        result["matches_archive_hash"],
        result["wrong_writeup_password_rejected"],
    ]
    return 0 if all(checks) else 1


if __name__ == "__main__":
    raise SystemExit(main())
