# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 8, faces of one's own | `\loadfont{name}{file}` registers one face and no style, so a family from files has no italic or bold of its own: `\italic` in it is upright and nothing warns; `\bold` is the regular thickened. Wanted: a way to name the files of one family by their styles | open, a gap |
| 2026-12-25 | Ch. 8, leading | `\set baselineskip {15} {\itshape \calc{baselineskip}}` gives 12. `\itshape`, `\bfseries`, `\scshape` and `\ttfamily` put the leading back to 1.2 times the size though the size does not change, so an italic paragraph in a text on 14pt is set closer than its neighbors. The earlier engine does it too | open |
| 2026-12-25 | Ch. 8, running heads | The baseline of the running head and folio depends on whether the words have a descender: `\def headline {Head}` stands 1.94pt lower than `\def headline {Type}`, so it jumps from page to page (page 9 of the chapter against page 8). The earlier engine does it too | open |
| 2026-12-25 | Ch. 8, specimen | `{\font charm 20 regular office}`, and the same in `nosifer` and `rubik-wet-paint`: the ffi, ffl or ff is taken from New Computer Modern, as the catalogue says these faces have it and they do not | open |
| 2026-12-25 | Ch. 8, examples | In `\scantokens`, `\loadfont` looks for its file from the main document and not from the file that has the `\scantokens`, so an `example` in an included chapter cannot name a file beside it. `\includegraphics` never looks beside an included file, though `\codefile` does: three rules for one thing | open |
| 2026-12-25 | Ch. 8, examples | `\noindent\parbox{2in}{Harbor}\parbox{2in}{Harbor}`: the second box begins with an indent and the first does not. The earlier engine does it too | open |
| 2026-12-25 | Ch. 8, small capitals and figures | Nothing chooses between lining and old-style figures: only a face that has the kind one wants gives it. A gap for a book in EB Garamond, whose font has both | open, a gap |
| 2026-12-25 | Ch. 8, kerning | `L\kern-1ptY` is an error, "\kern expects a dimension"; `L\kern{-1pt}Y` works. Friction | open |
| 2026-12-25 | Ch. 8, `example` | `\section` in an example would be numbered and listed in the book, so pages with headings are set apart and shown as PNG. A page of a PDF, or a document set in a box, would be better in print | open, a wish |
