# Evidence Index and Boundaries

This index explains which files are canonical evidence, which are derived artifacts, and which are raw historical transcripts.

## Canonical truth layer

| File | Role |
|---|---|
| `ctf-manifest.json` | Machine-readable canonical flags, artifact hashes, evidence status, and reproduction script mapping |
| `README.md` | Human-readable corrected overview |
| `docs/REPRODUCIBILITY.md` | Exact reproduction reasoning and commands |
| `scripts/verify_repo.py` | Streaming repository integrity validator |
| `scripts/solve_gate4.py` | Gate 4 executable artifact proof |
| `scripts/solve_gate5.py` | Gate 5 executable artifact proof |
| `scripts/solve_gate6.py` | Gate 6 executable extraction proof |
| `scripts/solve_gate7.py` | Gate 7 executable cryptographic proof |

## Primary artifacts

| Artifact | Evidence value |
|---|---|
| `gate question/final.png` | Completion screenshot: 3610 points, in-app time 002:40:32, 8/8 solved, results not yet announced |
| `image (2).png` | Gate 5 challenge-page screenshot describing four quiet telemetry fragments |
| `image (1).png` / `image (3).png` | Historical screenshots of the Gate 5 log in a local editor |
| `gate-2/assets/Quantum_Scroll.png` | Gate 2 visual cipher artifact |
| `gate-4/assets/son_of_gaia_assets/son_linux` | Gate 4 ELF artifact |
| `gate-5/assets/swarm.log.txt` | Gate 5 nginx access-log artifact |
| `gate-6/assets/milkyway.png` | Gate 6 steganography carrier |
| `gate-6/assets/revelation.zip` | Gate 6 encrypted archive |
| `gate-7/assets/Gate7_Payload/upload_core.pyc` | Gate 7 corrupted bytecode |
| `gate-7/assets/Gate7_Payload/neural_void.bin` | Gate 7 42 MiB hash input container |
| `gate-7/assets/Gate7_Payload/bci_diagnostic.log` | Gate 7 noise/signal separation artifact |

## Derived artifacts

| Artifact | Evidence value |
|---|---|
| `gate-6/assets/telemetry_data.png` | Convenience copy of the decrypted archive member; byte-identical to the ZipCrypto-decrypted `telemetry_data.png` |

## Canonical writeups

The per-gate `README.md` files are canonical only after this correction pass. They state evidence status explicitly:

- Gates 0, 1, and 3 are narrative reconstructions because replayable original web-service responses are not archived.
- Gate 2 is artifact-backed but still depends on manual visual symbol decoding.
- Gates 4, 5, 6, and 7 have executable validators.

## Raw historical transcripts — not canonical truth

The following are historical working notes or model conversations:

- `chatgpt conversation.md`
- `ctfopencode.md`
- `antigravity .md`
- `CTF Challenge Assistance.md`
- `Pasted text.txt`
- `Gate 3_ The Extraction Vector.md`
- copies of the same files under `assets/` and gate asset directories
- `TESTING.md`, `problems.md`, `public.md`, `mytasks.md` unless separately verified

These files are valuable because they preserve the investigation trail, including dead ends and assistant mistakes. They are **not** authoritative where they conflict with artifact-backed validation. Examples of contradictions preserved in raw history but corrected in canonical docs:

- treating `neural_void.bin` as if it contained hidden byte/token structure rather than being uniform `*` data
- accepting assistant-transcribed Gate 4 flag variants without byte-level verification
- inventing a custom Gate 5 log format and incorrect fragment count/flag
- using the wrong Gate 6 archive password
- replacing real challenge reasoning with generic reverse-engineering boilerplate

Raw transcripts should not be silently rewritten. Corrections belong in canonical writeups and the manifest so the learning history remains visible.

## Unsupported claims

### Final rank

The archive previously stated “Final Rank: #1.” No final leaderboard screenshot or official results artifact is present. That claim is therefore **self-reported / not screenshot-evidenced** in the canonical documentation.

### Exact per-gate solve times

Older timeline files included precise minute-by-minute schedules that are not supported by preserved evidence. The in-app completion timer proves total elapsed solving time of **2:40:32** at completion, but exact wall-clock per-gate times are not independently preserved.

## Defensive-use boundary

This archive analyzes static artifacts from a completed student CTF. It does not authorize scanning, exploiting, bypassing, or probing live systems. Web exploitation descriptions are post-event education and must not be operationalized against real infrastructure without explicit permission.
