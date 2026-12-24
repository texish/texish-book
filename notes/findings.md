# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-24 | `box`, `framed` | `\addpenalty{10000}` before a `framed` that moves to the next page does not hold it to what stands before it, so an `example` can be parted from its result (Chapter 1, the quadratic) | for the texish session |
