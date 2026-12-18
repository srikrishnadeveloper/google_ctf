# Seven Gates of Shell — Corrected Writeup Archive

A defensive, post-event writeup archive for the **Seven Gates of Shell** CTF, with executable artifact verification for the gates whose original files are present.

This repository is a learning archive, not an exploit toolkit. All analysis is performed offline against completed-CTF artifacts already stored in the repository.

## Canonical results

| Gate | Challenge title | Canonical flag | Evidence status |
|---:|---|---|---|
| 0 | Tutorial | `iFound{b3110g414}` | Narrative writeup; live service artifact unavailable |
| 1 | The Presentation Layer | `iFound{1_4m_54n3}` | Narrative writeup; live service artifact unavailable |
| 2 | The Quantum Scroll | `iFound{5cr0ll_15_3mpty}` | Image artifact + manual visual decoding |
| 3 | The Extraction Vector | `iFound{Sn3kym@dlad}` | Narrative writeup + screenshots; live service artifact unavailable |
| 4 | Son of Gaia | `iFound{v1cT0ryRoRoy@l3}` | **Executable artifact proof** |
| 5 | The Signal and the Swarm | `iFound{n33d13_1n_4_h4y54ck}` | **Executable artifact proof** |
| 6 | Macro Illusion | `iFound{w3_4r3_5m4r7_4p35}` | **Executable extraction proof + visual transcription** |
| 7 | Neural Void | `iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}` | **Executable artifact proof** |

The canonical machine-readable source of truth is [`ctf-manifest.json`](ctf-manifest.json).

## What the evidence proves

The completion screenshot [`gate question/final.png`](gate%20question/final.png) shows:

- solver name: **SRIKRISHNA**
- points: **3610**
- in-app time: **002:40:32**
- progress: **8/8 solved**
- the results had **not yet been announced** when the screenshot was captured

### Evidence boundary

The repository previously claimed a final rank of **#1**. That may be true, but the repository does not currently contain a leaderboard screenshot or other final-results artifact proving it. Treat “rank #1” as **self-reported / not screenshot-evidenced**, not as an independently verified fact.

Likewise, the older “about six hours” completion claim is contradicted by the in-app completion screen. The screenshot-evidenced solving time is **2:40:32**; the exact wall-clock start/end times are not preserved.

## Reproducing the artifact-backed solves

```bash
python3 -m pip install -r requirements.txt
python3 scripts/verify_repo.py
```

The validator streams progress and checks the manifest, artifact hashes, canonical writeups, executable solvers, provenance, and corrected evidence boundaries. Individual solvers:

```bash
python3 scripts/solve_gate4.py
python3 scripts/solve_gate5.py
python3 scripts/solve_gate6.py
python3 scripts/solve_gate7.py
```

See [`docs/REPRODUCIBILITY.md`](docs/REPRODUCIBILITY.md) for the exact reasoning and command output expectations, and [`docs/EVIDENCE_INDEX.md`](docs/EVIDENCE_INDEX.md) for the distinction between canonical docs, screenshots, artifacts, and historical raw transcripts.

## Important corrections made in this archive

| Gate | Earlier incorrect writeup claim | Corrected artifact-backed truth |
|---|---|---|
| 4 | Incorrect flag `iFound{r3v3r53_3ng1n33}` and XOR-style hidden-key narrative | Binary immediates decode by subtracting one byte to `iFound{v1cT0ryRoRoy@l3}` |
| 5 | Incorrect 1,247,892 custom telemetry entries and false `iFound{t3l3m3try_1s_k3y}` | The real file is a 100,000-entry nginx access log; four `/telemetry/glyph` fragments decode to `iFound{n33d13_1n_4_h4y54ck}` |
| 6 | Incorrect password `gaia_reveals_all_secrets123` and false `iFound{st3g0_1s_h1dd3n}` | Interleaved RGB bit-0 msb-first extraction yields `I_Am_Awesome`; the decrypted image visibly reads `iFound{w3_4r3_5m4r7_4p35}` |
| 7 | Incorrect `iFound{f1n4l_br34kthr0ugh}` and hidden tokens inside `neural_void.bin` | `neural_void.bin` is uniform `*` bytes; its SHA-256 plus the unique fatal PIN `142857` decrypts `iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}` |

## Repository layout

```text
ctf-manifest.json           Canonical machine-readable truth layer
requirements.txt            Python dependencies for verification
scripts/                    Executable solvers and streaming repository validator
docs/                       Reproducibility and evidence-boundary documentation
gate-0/ ... gate-7/          Canonical per-gate writeups and original artifacts
assets/                      Historical/raw evidence copies
```

Large artifacts are intentionally retained for provenance. Some files are duplicated in multiple folders; duplicates are not removed unless byte-identical duplication is verified and a canonical copy remains intact.

## Defensive scope

These are post-event analyses of a completed student CTF. The writeups explain reasoning, validation, and artifact provenance. They must not be used as instructions for attacking live systems, bypassing real authorization controls, or probing infrastructure without authorization.
