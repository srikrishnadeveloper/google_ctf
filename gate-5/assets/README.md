# Gate 5 artifact evidence

`swarm.log.txt` is the authoritative synthetic nginx access-log artifact.

- SHA-256: `0497d74a7903afea88e8a076c5d1bdfb000b6fdfe16144f2d5bd1931aa53d4a4`
- 100,000 access entries / 17 unique raw request targets / 14 query-stripped endpoint paths
- exactly four `/telemetry/glyph` fragments
- Canonical flag: `iFound{n33d13_1n_4_h4y54ck}`
- Executable proof: `python3 scripts/solve_gate5.py` from the repository root

It is not a custom 1.2-million-line telemetry database.
