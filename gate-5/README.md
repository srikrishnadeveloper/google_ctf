# Gate 5 — The Signal and the Swarm

> **Canonical flag:** `iFound{n33d13_1n_4_h4y54ck}`  
> **Evidence status:** executable artifact proof  
> **Artifact:** `assets/swarm.log.txt`  
> **SHA-256:** `0497d74a7903afea88e8a076c5d1bdfb000b6fdfe16144f2d5bd1931aa53d4a4`  
> **Solver:** `python3 scripts/solve_gate5.py` from the repository root

## Evidence boundary

This writeup is derived from the actual `swarm.log.txt`. It replaces the older incorrect narrative describing a custom 1,247,892-entry telemetry format and the false flag `iFound{t3l3m3try_1s_k3y}`.

The challenge-page screenshot `image (2).png` is important evidence: it says the synchronization token is fragmented into **four distinct pieces** inside a quiet sequential telemetry channel, while loud 403/500 scanner noise is a distraction.

## Actual artifact facts

Header:

```text
# Synthetic nginx access log — Gaia edge eu-west-1 (Full Export)
# Fields: IP ident user [time] "request" status bytes "referer" "user-agent"
```

Executable counts:

| Measurement | Value |
|---|---:|
| total physical lines | 100,003 |
| access entries | 100,000 |
| unique raw request targets | 17 |
| unique endpoint paths, query stripped | 14 |
| unparsed access rows | 0 |
| quiet telemetry fragments | 4 |

Most of the file is deliberately noisy scanning/probing traffic: static assets, health checks, environment-file probes, old application exploits, SQL-injection-looking requests, and scanner user agents. Those lines explain the challenge name but are not the signal. The raw malicious request targets can contain literal spaces; counting only space-free targets undercounts the file. The correct accounting is therefore 17 unique raw request targets, or 14 unique endpoint paths when query strings are stripped.

## Exact extraction

The only quiet telemetry-channel requests are:

| Attempt | Log line | Hex fragment |
|---:|---:|---|
| 1 | 13,136 | `69466f756e647b` |
| 2 | 19,442 | `6e33336431335f` |
| 3 | 67,211 | `316e5f345f6834` |
| 4 | 84,453 | `793534636b7d` |

Concatenated in attempt order:

```text
69466f756e647b6e33336431335f316e5f345f6834793534636b7d
```

ASCII decode:

```text
iFound{n33d13_1n_4_h4y54ck}
```

## Reproduce

```bash
cd /path/to/google_ctf
python3 scripts/solve_gate5.py
```

Expected core output:

```text
lines: 100003 total / 100000 access entries
unique raw request targets: 17
unique endpoint paths (query stripped): 14
unparsed access rows: 0
decoded flag: iFound{n33d13_1n_4_h4y54ck}
manifest match: True
```

## Why the older writeup failed

The older writeup invented a bespoke telemetry schema instead of parsing the actual file. It also invented twelve fragments and a plausible-sounding telemetry flag. The real artifact contradicts all three claims. This is exactly why the repository now treats executable parsing as canonical evidence.

## Defensive-learning takeaway

Large-log analysis is rarely about reading everything linearly. Start with the challenge/specification invariant — here, four quiet sequential telemetry fragments — then measure frequency, path shape, ordering, and noise classes. Validate the final decode byte-for-byte.
