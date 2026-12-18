# Seven Gates of Shell — Corrected Summary

This is the canonical human summary. It follows `ctf-manifest.json` and the executable validators; raw model transcripts remain historical evidence only.

## Event evidence

- Event name in the screenshots: **Seven Gates of Shell**
- Solver shown in the completion screen: **SRIKRISHNA**
- Points: **3610**
- In-app completion time: **002:40:32**
- Progress: **8/8 solved**
- Completion screen: `gate question/final.png`

The completion screenshot says results would be announced after the competition. No final leaderboard screenshot is present in this repository. Therefore “rank #1” is retained only as a **self-reported / not screenshot-evidenced** claim, not as an independently verified fact.

## Canonical flags

| Gate | Title | Canonical flag | Evidence boundary |
|---:|---|---|---|
| 0 | Tutorial | `iFound{b3110g414}` | Narrative; live page not archived replayably |
| 1 | The Presentation Layer | `iFound{1_4m_54n3}` | Narrative; live linked-site console output not archived replayably |
| 2 | The Quantum Scroll | `iFound{5cr0ll_15_3mpty}` | Image artifact plus manual visual decoding |
| 3 | The Extraction Vector | `iFound{Sn3kym@dlad}` | Narrative plus screenshots; original web service not replayable here |
| 4 | Son of Gaia | `iFound{v1cT0ryRoRoy@l3}` | Executable byte-level ELF extraction |
| 5 | The Signal and the Swarm | `iFound{n33d13_1n_4_h4y54ck}` | Executable nginx-log extraction |
| 6 | Macro Illusion | `iFound{w3_4r3_5m4r7_4p35}` | Executable LSB/archive extraction plus visible image transcription |
| 7 | Neural Void | `iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}` | Executable bytecode/artifact cryptographic reconstruction |

## Corrected technical narrative

### Gate 0 — Tutorial

The introductory flag was found through basic page inspection. The exact HTML response is not archived, so the writeup is a narrative reconstruction rather than executable proof.

### Gate 1 — The Presentation Layer

The solution followed browser-side evidence: linked front-end resources, console output, and hexadecimal byte decoding to ASCII. The original live service state is not archived replayably.

### Gate 2 — The Quantum Scroll

`Quantum_Scroll.png` contains reversed pigpen-like symbols. Manual visual decoding reconstructs `SCROLLISEMPTY`; leet substitutions produce `5cr0ll_15_3mpty`. The artifact hash is verified, but symbol segmentation is not yet automated.

### Gate 3 — The Extraction Vector

The preserved screenshots and historical transcript describe client-side authorization trust in a hostel gatepass workflow. This is a post-event lesson about broken object-level/role validation. The live application and exact vulnerable API responses are not archived as replayable evidence, so this remains narrative writeup material.

### Gate 4 — Son of Gaia

The real ELF artifact is not stripped and contains `decrypt_flag`. The decryption routine concatenates immediate bytes and subtracts one per byte. Executable extraction proves:

```text
iFound{v1cT0ryRoRoy@l3}
```

The older generic flag `iFound{r3v3r53_3ng1n33}` and several near-miss transcript variants are not byte-accurate.

### Gate 5 — The Signal and the Swarm

The real artifact is a 13.3 MB synthetic nginx access log with 100,000 access entries. The challenge page says four quiet sequential telemetry fragments matter. Exactly four `/telemetry/glyph` requests carry ordered hex fragments. Concatenating and ASCII-decoding them proves:

```text
iFound{n33d13_1n_4_h4y54ck}
```

The older custom 1.2-million-entry telemetry story and `iFound{t3l3m3try_1s_k3y}` are contradicted by the file itself.

### Gate 6 — Macro Illusion

Interleaved RGB bit-0, packed most-significant-bit first, yields the archive password:

```text
I_Am_Awesome
```

The incorrect older password is rejected by `revelation.zip`. The correct password decrypts `telemetry_data.png`, a 720×360 PNG byte-identical to the checked-in convenience copy. The image visibly reads:

```text
iFound{w3_4r3_5m4r7_4p35}
```

### Gate 7 — Neural Void

Gate 7 combines bytecode repair, artifact hashing, noise rejection, and Fernet key derivation:

1. `upload_core.pyc` has its first four magic bytes wiped.
2. Python 3.11 magic `cb0d0d0a` repairs the header shape.
3. `neural_void.bin` is exactly 42 MiB of repeated `*` bytes.
4. Its SHA-256 replaces the placeholder `VOID_HASH` conceptually.
5. 99 `BCI_GATE` WARN sequences are decoys.
6. One `EGO_FILTER` FATAL line supplies PIN `142857`.
7. Fernet decryption yields source printing:

```text
iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}
```

## Verification

Run:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/verify_repo.py
```

The validator should finish with zero failures. See `docs/REPRODUCIBILITY.md` for exact expected outputs and `docs/EVIDENCE_INDEX.md` for the raw-transcript boundary.

## Lessons

1. **Artifact evidence beats polished narrative.** Several old writeups sounded plausible but contradicted the actual files.
2. **Noise is often intentional.** Gate 5 and Gate 7 both hide a tiny signal inside large noisy artifacts.
3. **Exact bytes matter.** CTF flags are case-sensitive and punctuation-sensitive; near-miss transcription is failure.
4. **Dead ends are useful when labeled.** Raw transcripts remain valuable because they show rejected hypotheses.
5. **Claims need proof.** Completion time and rank must be tied to screenshots or explicitly labeled self-reported.
