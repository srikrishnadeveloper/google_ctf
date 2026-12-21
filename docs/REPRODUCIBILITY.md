# Reproducibility Guide

This guide separates **executable evidence** from **historical narrative**. Run everything from the repository root.

## Environment

```bash
python3 -m pip install -r requirements.txt
```

The executable verification scripts use only local files. They do not contact the original CTF infrastructure.

Python 3.11 is required only if you want to `marshal.loads` or execute the repaired Python bytecode exactly as the challenge runtime did. The repository's static Gate 7 solver does not execute the challenge bytecode; it extracts the embedded Fernet payload and verifies the cryptographic reconstruction.

## One-command validation

```bash
python3 scripts/verify_repo.py
```

Expected final shape:

```text
[SUMMARY] N passed, 0 failed in ...s
```

The validator streams progress while it hashes the large artifacts and runs all solvers. It verifies:

- `ctf-manifest.json` structure and canonical flags
- artifact existence, byte size, and SHA-256 provenance
- the completion screenshot hash
- corrected canonical documentation
- executable Gate 4/5/6/7 solver outputs
- evidence-boundary language for unsupported claims

## Gate 4 — Son of Gaia

Artifact: `gate-4/assets/son_of_gaia_assets/son_linux`

Run:

```bash
python3 scripts/solve_gate4.py
```

Expected core output:

```text
off-by-one plaintext: iFound{v1cT0ryRoRoy@l3}
manifest match: True
```

Reasoning:

1. The file is a 64-bit x86-64 Linux ELF and is not stripped.
2. Symbols include `main` and `decrypt_flag`.
3. `decrypt_flag` constructs bytes through three adjacent `movabs` immediates, then subtracts one from each nonzero byte.
4. Concatenating those immediates gives:

   ```text
   6a4770766f657c77 32645531737a5370 53707a416d347e
   ```

5. Subtracting one byte-wise yields:

   ```text
   iFound{v1cT0ryRoRoy@l3}
   ```

Important correction: this is **not** the older writeup's `iFound{r3v3r53_3ng1n33}` and it is not the exact string `iFound{v1cT0ryR0y@l3}` sometimes produced by transcription errors. The executable byte extraction is authoritative.

## Gate 5 — The Signal and the Swarm

Artifact: `gate-5/assets/swarm.log.txt`

Run:

```bash
python3 scripts/solve_gate5.py
```

Expected core output:

```text
lines: 100003 total / 100000 access entries
unique raw request targets: 17
unique endpoint paths (query stripped): 14
unparsed access rows: 0
quiet telemetry fragments:
  attempt 1 line 13136: 69466f756e647b
  attempt 2 line 19442: 6e33336431335f
  attempt 3 line 67211: 316e5f345f6834
  attempt 4 line 84453: 793534636b7d
decoded flag: iFound{n33d13_1n_4_h4y54ck}
manifest match: True
```

Reasoning:

1. The file is a synthetic nginx access log, not a custom 1.2-million-line telemetry database.
2. The challenge screenshot [`image (2).png`](../image%20(2).png) says the token is fragmented into four pieces in a quiet sequential telemetry channel.
3. Most noisy requests are bot-like scans, 403/500 alarms, outdated exploit probes, static assets, and health checks. They are distractions. Raw malicious request targets can contain spaces, so target accounting must parse the full target through the final `HTTP/` token rather than stopping at the first space.
4. Exactly four lines contain `/telemetry/glyph?attempt=N&fragment=HEX`.
5. Ordering by `attempt`, concatenating the hex fragments, and decoding ASCII yields the canonical flag.

## Gate 6 — Macro Illusion

Artifacts:

- `gate-6/assets/milkyway.png`
- `gate-6/assets/revelation.zip`
- `gate-6/assets/telemetry_data.png` (already-extracted convenience copy)

Run:

```bash
python3 scripts/solve_gate6.py
```

Expected core output:

```text
archive password: I_Am_Awesome
obsolete writeup password rejected: True
decrypted member: telemetry_data.png / 6696 bytes / sha256 ed8c9b2be2b848f84af99cd7e9da9371506055ef797b6db1add7ae06dbf719df
visible transcription: iFound{w3_4r3_5m4r7_4p35}
manifest match: True
```

Reasoning:

1. Treat the image as RGB bytes ordered pixel-by-pixel.
2. Extract bit 0 from every color channel in the image's natural interleaved `R,G,B,R,G,B,...` order.
3. Pack the bits most-significant-bit first.
4. The first long printable run is `I_Am_Awesome`.
5. That string is the correct ZipCrypto archive password.
6. The older writeup password `gaia_reveals_all_secrets123` is rejected by the archive.
7. The decrypted member is a 720×360 PNG. It visibly reads:

   ```text
   iFound{w3_4r3_5m4r7_4p35}
   Coordinates confirmed. Proceed to final gate.
   ```

Boundary: the script proves the carrier extraction, password rejection/acceptance, archive member bytes, dimensions, and hash. The human-visible flag transcription is corroborated by the extracted image and recorded in the manifest; the repository does not currently include OCR automation for the rendered text.

## Gate 7 — Neural Void

Artifacts:

- `gate-7/assets/Gate7_Payload/upload_core.pyc`
- `gate-7/assets/Gate7_Payload/neural_void.bin`
- `gate-7/assets/Gate7_Payload/bci_diagnostic.log`

Run:

```bash
python3 scripts/solve_gate7.py
```

Expected core output:

```text
pyc wiped magic: 00000000 -> repaired magic cb0d0d0a
neural void: 44040192 bytes / 42 MiB=True / unique bytes=1 / all asterisks=True
BCI decoy WARN sequences: 99
unique fatal PIN line 130769: 142857
decrypted payload: print("iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}")
manifest match: True
```

Reasoning:

1. `upload_core.pyc` starts with four zero bytes where Python bytecode magic belongs. Restoring Python 3.11 magic `cb0d0d0a` repairs the header shape; the rest of the file is otherwise intact.
2. Disassembly shows a placeholder `VOID_HASH` of sixty-four zero characters. That placeholder must be replaced conceptually with the SHA-256 of the actual neural void artifact.
3. `neural_void.bin` is exactly 44,040,192 bytes = 42 MiB. It is not random noise and it does not contain hidden tokens: every byte is ASCII `*` (`0x2a`).
4. Its SHA-256 is:

   ```text
   534efd8ae1d6083b7601fef4ad43ec2db0fad67469e89044f5a5bd3bc91be507
   ```

5. `bci_diagnostic.log` contains 99 decoy `BCI_GATE`/`WARN` six-digit “temporary semantic token rejected sequence” values. They are noise.
6. Exactly one `EGO_FILTER`/`FATAL` line exists at line 130,769:

   ```text
   human consciousness collapsing emergency stabilization forced: 142857
   ```

7. The key material is therefore:

   ```text
   sha256(neural_void.bin) + "142857"
   ```

8. The bytecode logic derives the Fernet key with:

   ```python
   base64.urlsafe_b64encode(hashlib.sha256(key_material.encode()).digest())
   ```

9. Decrypting the embedded payload yields Python source that prints the canonical final flag.

## Gate 2 — Quantum Scroll

Artifact: `gate-2/assets/Quantum_Scroll.png`

This gate is not fully executable-verified because the archive does not include a machine-readable symbol grid or glyph segmentation data. The artifact and transcript support this manual decoding boundary:

1. The image is reversed/mirrored.
2. The symbols are pigpen-like geometric glyphs.
3. Manual glyph mapping reconstructs `SCROLLISEMPTY`.
4. Leet substitutions produce `5cr0ll_15_3mpty`.
5. The accepted canonical flag is recorded as `iFound{5cr0ll_15_3mpty}`.

The artifact hash is verified, but symbol-by-symbol proof remains manual unless a future revision adds a reproducible computer-vision/segmentation transcript.

## Gates 0, 1, and 3 — narrative-only gates

These flags are retained as canonical event-history values, but the original live web services and response bodies are not archived in a replayable form. Their writeups are therefore **narrative reconstructions**, not executable evidence.

Do not cite those writeups as proof of exactly reproducible exploitation steps. They are useful for learning method and reasoning, but the evidence boundary is explicit in each gate document.

## Historical transcripts

Files such as `chatgpt conversation.md`, `ctfopencode.md`, `CTF Challenge Assistance.md`, and the duplicated copies under `assets/` are raw historical evidence. They contain both correct reasoning and assistant/model hallucinations. They are intentionally not canonical truth.

When a raw transcript conflicts with executable artifact evidence, the executable artifact evidence wins.
