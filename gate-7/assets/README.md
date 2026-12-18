# Gate 7 artifact evidence

`Gate7_Payload/` contains the authoritative final-gate artifacts:

- `upload_core.pyc` — Python 3.11 bytecode with the first four magic bytes wiped
- `neural_void.bin` — exactly 42 MiB of uniform `*` bytes; its SHA-256 is key material input
- `bci_diagnostic.log` — 99 decoy WARN sequences plus one FATAL PIN line (`142857`)
- `upload_core_fixed.pyc` — convenience repaired copy differing only in the restored magic bytes

Canonical flag: `iFound{hum4n_l1f3_15_7r4um471c_y37_b34u71ful}`

Executable proof: `python3 scripts/solve_gate7.py` from the repository root.
