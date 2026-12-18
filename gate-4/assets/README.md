# Gate 4 artifact evidence

`son_of_gaia_assets/son_linux` is the authoritative ELF artifact.

- SHA-256: `cf49508b4aec01e80c33fe576f51e66013844124de8c3d9d2c8f259fb9cc820c`
- Canonical flag: `iFound{v1cT0ryRoRoy@l3}`
- Executable proof: `python3 scripts/solve_gate4.py` from the repository root

The extraction reconstructs x86-64 `movabs` immediate bytes and subtracts one per byte.
