# Gate 4 — Son of Gaia

> **Canonical flag:** `iFound{v1cT0ryRoRoy@l3}`  
> **Evidence status:** executable artifact proof  
> **Artifact:** `assets/son_of_gaia_assets/son_linux`  
> **SHA-256:** `cf49508b4aec01e80c33fe576f51e66013844124de8c3d9d2c8f259fb9cc820c`  
> **Solver:** `python3 scripts/solve_gate4.py` from the repository root

## Evidence boundary

This writeup is derived from the actual preserved ELF binary. It replaces the older generic reverse-engineering narrative, which contained an incorrect flag and invented details such as XOR keys/strings that are not the authoritative artifact evidence.

## Actual artifact facts

The binary is:

```text
ELF 64-bit LSB executable, x86-64, dynamically linked, not stripped
```

Useful symbols include:

```text
0000000000401186 T decrypt_flag
000000000040123c T main
```

Relevant initialized data includes the intentionally unwinnable game balance:

| Variable | Value |
|---|---:|
| player HP | 100 |
| player attack | 10 |
| enemy HP | 9999 |
| enemy attack | 50 |

That balance explains why ordinary gameplay is not the intended path.

## Byte-exact solve

`decrypt_flag` constructs data through three adjacent x86-64 `movabs` immediates. In little-endian memory order the encoded bytes are:

```text
6a 47 70 76 6f 65 7c 77  32 64 55 31 73 7a 53 70  53 70 7a 41 6d 34 7e 00
```

Concatenating the nonzero bytes gives:

```text
6a4770766f657c7732645531737a537053707a416d347e
```

The function subtracts one from each byte. Applying that transformation yields:

```text
iFound{v1cT0ryRoRoy@l3}
```

This is the canonical byte-exact answer. Near-miss transcript variants such as `v1cT0ryR0y@l3`, `v1cT0ryRoy@l3`, or capitalization differences are not equivalent.

## Reproduce

```bash
cd /path/to/google_ctf
python3 scripts/solve_gate4.py
```

Expected core output:

```text
off-by-one plaintext: iFound{v1cT0ryRoRoy@l3}
manifest match: True
```

The solver extracts the immediate-byte sequence from the ELF rather than trusting a hand transcription.

## Defensive-learning takeaway

Static reversing should preserve exact machine evidence: symbol names, offsets/immediates, byte order, transformations, and final output. A plausible-sounding flag is not evidence. Byte-exact reproduction is evidence.
