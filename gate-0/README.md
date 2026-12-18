# Gate 0 — Tutorial

> **Canonical flag:** `iFound{b3110g414}`  
> **Evidence status:** narrative writeup; original live page response is not archived replayably  
> **Category:** introduction / basic web inspection

## Evidence boundary

This writeup preserves the historical solution method, but it is not executable proof. The repository does not contain the exact original HTML response or a replayable local copy of the tutorial page. Treat precise interface details as recollection unless corroborated by the raw screenshots/transcripts.

## Corrected solution summary

Gate 0 introduced the flag format and basic CTF workflow. The intended skill was simple inspection rather than exploitation:

1. Open the challenge page.
2. Inspect visible text and page source before attempting complex tooling.
3. Recognize the `iFound{...}` flag format.
4. Submit the tutorial flag.

Canonical value:

```text
iFound{b3110g414}
```

## Why this gate matters

The tutorial establishes a habit that matters in every later gate: inspect what is actually present before trusting assumptions. That same principle is why this repository correction pass now favors executable artifact evidence over polished but false narratives.

## Defensive-learning takeaway

Basic web inspection is a normal defensive review skill. This post-event archive does not provide or authorize live testing against the original service.
