# Gate 3 — The Extraction Vector

> **Canonical flag:** `iFound{Sn3kym@dlad}`  
> **Evidence status:** narrative writeup + screenshots; original live service is not archived replayably  
> **Category:** web authorization logic / client-side trust — post-event educational analysis

## Evidence boundary

This gate targeted a temporary CTF web application. The repository preserves screenshots and historical transcripts, but not a complete replayable server, database, or exact HTTP response archive. Therefore this writeup explains the defensive lesson at a high level and does not claim byte-exact reproducibility.

This is not an operational exploit guide. Do not use it to probe or bypass authorization on live systems.

## Corrected solution summary

The challenge narrative described a hierarchical approval system that “does not question the origin of authority.” The defensive weakness concept was:

1. A multi-step approval workflow appeared to encode authority state in client-controllable data.
2. The backend trusted user-supplied state too strongly instead of independently deriving the requester's role, object ownership, and approval authority on the server.
3. Manipulating the client-side representation of approval state caused the application to present the challenge flag.

Canonical value:

```text
iFound{Sn3kym@dlad}
```

## Defensive lesson

The correct defensive pattern is:

- authenticate the user independently on the server
- authorize every state transition against server-side roles and object ownership
- never trust client-submitted `role`, `approved`, `isAdmin`, or equivalent privilege fields
- make approval records append-only/auditable where possible
- test both direct API access and UI-mediated access

## Evidence inventory

- `assets/image (1).png`, `assets/image (2).png`, `assets/image (3).png`: historical UI/screenshot evidence
- `assets/Gate 3_ The Extraction Vector.md`: raw transcript evidence
- `assets/Pasted text.txt`: raw challenge text/notes

These files document the investigation context but are not a replayable exploit chain.

## Why the archive keeps this gate narrative-only

Unlike Gates 4–7, there is no static binary/log/image artifact that can independently reproduce the final flag offline. Preserving that boundary is intentional: a compelling narrative is not the same as executable proof.
