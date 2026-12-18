# Seven Gates of Shell — Evidence-Bounded Timeline

This corrected timeline distinguishes timestamps directly visible in artifacts from historical recollection. It replaces the older unsupported minute-by-minute schedule.

## Directly evidenced timestamps

| Evidence file | Visible in-app time | Meaning |
|---|---:|---|
| `image (2).png` | `002:11:29` | Gate 5 challenge page open; progress indicator appears at 5/8 solved |
| `gate question/final.png` | `002:40:32` | Completion screen; 3610 points and 8/8 solved |

The completion screenshot also states that results would be announced after the competition ended. It does **not** establish a final rank.

## Corrected duration truth

- The screenshot-evidenced in-app solving duration is **2:40:32**.
- The older claim of “about six hours” is not supported and contradicts the final screen.
- Exact wall-clock start/end timestamps are not preserved in a verifiable artifact.
- Exact per-gate solve times in the older timeline were narrative reconstructions, not evidence.

## Reconstructed high-level sequence

The ordering below is supported by gate progression and the preserved challenge artifacts, but not by exact per-gate timestamps:

1. **Gates 0–1 — introductory web inspection**
   - Basic page inspection and browser-console evidence.
   - No replayable original service artifacts are archived.

2. **Gate 2 — visual cryptography**
   - `Quantum_Scroll.png` analyzed as reversed pigpen-like symbols.
   - Manual visual decoding produced the canonical scroll flag.

3. **Gate 3 — web authorization logic**
   - Hostel gatepass workflow analyzed for client-side trust/authorization assumptions.
   - Preserved as post-event narrative evidence, not a replayable exploit bundle.

4. **Gate 4 — binary reversing**
   - ELF analyzed statically.
   - Hidden `decrypt_flag` routine extracted byte-exactly.

5. **Gate 5 — large-log signal extraction**
   - In-app timer at 2:11:29 while the challenge page was open.
   - The page text directs attention away from loud scanner noise toward four quiet sequential telemetry fragments.
   - Executable parsing now proves the canonical flag.

6. **Gate 6 — steganography and encrypted archive**
   - RGB LSB extraction produced the archive password.
   - Zip archive decrypted to the telemetry image containing the visible flag.

7. **Gate 7 — final bytecode/cryptographic chain**
   - Corrupted bytecode header identified.
   - Uniform 42 MiB neural void hashed.
   - 99 decoy WARN sequences rejected.
   - Unique fatal PIN `142857` selected.
   - Fernet payload decrypted.

8. **Completion**
   - In-app timer at 2:40:32.
   - 3610 points.
   - 8/8 solved.

## Historical investigation rhythm preserved in transcripts

The raw transcripts show iterative work rather than a linear solve:

- initial plausible interpretations were tested and rejected
- assistant-generated writeups sometimes overconfidently accepted near-miss flags
- Gate 5 required rereading the real nginx log instead of trusting the invented telemetry schema
- Gate 7 required separating three kinds of evidence: bytecode constants, uniform void bytes, and noisy diagnostic-log rows

Those dead ends are learning evidence, but they are not canonical truth unless confirmed by executable validation.

## Validation checkpoint

The current repository state can be revalidated at any time:

```bash
python3 scripts/verify_repo.py
```

The validator checks the exact artifact hashes and executable extraction logic described in this timeline.
