# Gate 1 — The Presentation Layer

> **Canonical flag:** `iFound{1_4m_54n3}`  
> **Evidence status:** narrative writeup; original live linked-site response is not archived replayably  
> **Category:** web reconnaissance / browser presentation-layer analysis

## Evidence boundary

This is a post-event reconstruction. The repository preserves historical notes and transcripts, but not a complete replayable copy of the live web pages, JavaScript execution environment, and console output. Do not treat every exact click or request in older prose as independently verified.

## Corrected solution summary

The challenge title points toward browser-visible or browser-produced evidence rather than a server-side exploit. The historical solution path was:

1. Inspect the primary challenge page and linked front-end resources.
2. Follow the trail toward the linked GDG-on-campus GitHub Pages resource described in the raw notes.
3. Examine browser console output rather than only rendered text.
4. Recover hexadecimal byte values.
5. Convert those bytes to ASCII.
6. Validate the resulting `iFound{...}` shape.

The historically preserved byte sequence decodes to:

```python
bytes_ = [
    0x69, 0x46, 0x6F, 0x75, 0x6E, 0x64, 0x7B,
    0x31, 0x5F, 0x34, 0x6D, 0x5F, 0x35, 0x34,
    0x6E, 0x33, 0x7D,
]
print(bytes(bytes_).decode())
# iFound{1_4m_54n3}
```

Canonical value:

```text
iFound{1_4m_54n3}
```

## Defensive-learning takeaway

The presentation layer includes more than visible text: source, linked assets, client-side state, console messages, and network responses can all affect what a user or reviewer can observe. In a defensive review, distinguish data intentionally exposed to the client from data that merely appears hidden in the rendered interface.
