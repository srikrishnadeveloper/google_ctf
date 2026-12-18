# Gate 6 — Macro Illusion

> **Canonical flag:** `iFound{w3_4r3_5m4r7_4p35}`  
> **Evidence status:** executable extraction proof + visual transcription  
> **Artifacts:** `assets/milkyway.png`, `assets/revelation.zip`, `assets/telemetry_data.png`  
> **Solver:** `python3 scripts/solve_gate6.py` from the repository root

## Evidence boundary

The executable proof covers the LSB extraction, correct/incorrect password behavior, decrypted member bytes, dimensions, and hashes. The final flag is a human-visible transcription from the decrypted image; the repository does not yet include OCR automation for that rendered text.

## Actual artifact facts

| Artifact | SHA-256 | Purpose |
|---|---|---|
| `assets/milkyway.png` | `8b8f946f16862382b7de718c2037a50272b7a75adcbe733301a9eb8627808fab` | RGB bit-plane password carrier |
| `assets/revelation.zip` | `61f1f5defd1bb1f638135fff6859963d1bf32aeae72198dd998b9884829ebdf0` | encrypted archive |
| decrypted `telemetry_data.png` | `ed8c9b2be2b848f84af99cd7e9da9371506055ef797b6db1add7ae06dbf719df` | 720×360 visible flag image |

## Corrected extraction

The correct carrier interpretation is:

1. Read the PNG as RGB pixels.
2. Take bit 0 from every channel in the image's natural interleaved order:

   ```text
   R0,G0,B0,R1,G1,B1,...
   ```

3. Pack the bits most-significant-bit first.
4. Scan for printable strings.
5. The first long printable run is:

   ```text
   I_Am_Awesome
   ```

The older writeup claimed the password was `gaia_reveals_all_secrets123`. That string is rejected by the archive. `I_Am_Awesome` decrypts the member successfully.

## Decrypted image

`telemetry_data.png` visibly reads:

```text
iFound{w3_4r3_5m4r7_4p35}
Coordinates confirmed. Proceed to final gate.
```

Canonical flag:

```text
iFound{w3_4r3_5m4r7_4p35}
```

## Reproduce

```bash
cd /path/to/google_ctf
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

## Defensive-learning takeaway

Steganography validation should enumerate channel order, bit order, byte packing, and negative controls. The decisive evidence here is not merely that a password appears in a bit plane; it is that the extracted password decrypts a byte-identical PNG while the older claimed password fails.
