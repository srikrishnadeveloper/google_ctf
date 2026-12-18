# Gate 2 — The Quantum Scroll

> **Canonical flag:** `iFound{5cr0ll_15_3mpty}`  
> **Evidence status:** image artifact + manual visual decoding; no automated glyph segmentation yet  
> **Artifact:** `assets/Quantum_Scroll.png`  
> **SHA-256:** `5ac3ca65d918eec67dd82d0b51c4f3a5676c825c85641a38a25e655ea8fc7cf1`

## Evidence boundary

The image artifact is preserved and hash-verified. The symbol-by-symbol decode is currently **manual visual evidence**, not an executable validator. Historical transcripts include multiple rejected interpretations and mapping corrections; only the final canonical mapping should be treated as the writeup result.

## Corrected solution summary

The scroll contains geometric pigpen-like symbols in a reversed presentation. The solution path was:

1. Rotate/mentally reverse the image so the glyphs read in the intended order.
2. Recognize the cage/line/dot construction as a pigpen-family substitution alphabet.
3. Map the glyphs to letters rather than treating the visible shapes as ordinary text.
4. Reconstruct the plaintext phrase:

   ```text
   SCROLLISEMPTY
   ```

5. Apply the challenge's leet-style representation:

   ```text
   5cr0ll_15_3mpty
   ```

6. Wrap it in the event flag format.

Canonical value:

```text
iFound{5cr0ll_15_3mpty}
```

## Rejected interpretations

The raw conversation records near-misses such as `scroll_is_empty` and other mixed letter/number spellings. They are semantically similar but not exact canonical submissions. In CTF work, exact bytes matter: capitalization, digits, underscores, and braces are part of the answer.

## Validation status

- Artifact hash: executable-verified by `scripts/verify_repo.py`
- Plaintext reconstruction: manual visual transcription
- Automation gap: future work could add glyph crops, a symbol table, and image-segmentation evidence for a fully reproducible decode

## Defensive-learning takeaway

Classical cipher challenges reward disciplined evidence handling: preserve the original image, document orientation assumptions, record rejected mappings, and separate semantic similarity from exact canonical output.
