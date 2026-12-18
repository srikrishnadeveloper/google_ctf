# Tools and Methods — Corrected Inventory

This inventory separates tools that are evidenced by artifact/output from tools mentioned only in historical transcripts. It avoids presenting every generic security tool as if it were required for the final solve.

## Repository verification toolchain

These are the tools needed to reproduce the current corrected archive:

| Tool | Purpose |
|---|---|
| Python 3 | Solver/validator runtime |
| `cryptography` | Fernet validation for Gate 7 |
| Pillow | Image loading/dimensions for Gate 6 |
| NumPy | Efficient bit-plane extraction for Gate 6 |
| SHA-256 | Artifact provenance and Gate 7 key material |
| `zipfile` | Offline ZipCrypto archive validation |
| `ctf-manifest.json` | Canonical machine-readable metadata |

Install and run:

```bash
python3 -m pip install -r requirements.txt
python3 scripts/verify_repo.py
```

## Browser and web-analysis methods

Evidence-supported methods:

- browser page/source inspection for introductory gates
- browser developer console inspection for Gate 1
- network/request inspection in the Gate 3 historical workflow
- visual comparison of challenge-page text in screenshots

Boundary: the original live services and response bodies are not archived replayably. Browser methods are documented as narrative learning, not executable proof.

## Cryptography and encoding

Evidence-supported methods:

- pigpen-like symbol recognition and manual visual transcription for Gate 2
- leet substitution for Gate 2
- hexadecimal fragment concatenation/ASCII decoding for Gate 5
- RGB least-significant-bit extraction for Gate 6
- ZipCrypto archive decryption for Gate 6
- SHA-256 key-material construction for Gate 7
- Fernet token validation/decryption for Gate 7

Important correction: Gate 4 uses subtraction-by-one over embedded bytes, not the older writeup's invented XOR-with-hidden-key narrative.

## Reverse engineering

Evidence-supported methods:

- ELF metadata inspection (`file`-style identification)
- symbol inspection (`nm`-style; binary is not stripped)
- disassembly reading (`objdump`-style)
- immediate-value reconstruction from x86-64 `movabs` instructions
- Python `.pyc` magic/header analysis
- Python 3.11 bytecode disassembly concepts
- static extraction of the embedded Fernet payload without executing challenge bytecode

## Forensics and log analysis

Evidence-supported methods:

- large-file streaming/hash verification
- nginx access-log parsing
- rare-path frequency analysis
- false-positive rejection based on challenge wording
- structured diagnostic-log parsing
- counting and separating 99 decoy WARN sequences from one FATAL PIN line

## Historical tools mentioned in transcripts

The raw transcripts mention tools such as Ghidra, CyberChef, binwalk, steghide, Wireshark, Burp-style workflows, AI IDEs, and browser automation. Some may have been used interactively during the original solve, but they are not required to validate the corrected archive and are not independently evidenced for every claim.

Do not cite a tool as evidence merely because it appears in a transcript. The executable validator and artifact outputs are the authoritative reproducibility layer.

## Defensive-use note

These methods are documented for post-event static analysis of a completed student CTF. They are not authorization to test or exploit live systems.
