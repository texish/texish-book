# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Chapter 7 | No command makes one page a line longer or shorter. `{\set vsize {4.63in} … }` around the paragraph at the foot does it, but the height must be worked out by hand, a chapter's last page needs `\eject` inside the group, and the folio moves down with the text, where it should stay put | gap |
| 2026-12-25 | Chapter 7 | A float nearly as high as the text gets no page of its own: with `\geometry paper:digest top:0.9in bottom:1in`, a page of paragraphs, `\table{\vbox to:6.3in{\vfil}}` and more paragraphs, two lines of text are set under the table, over the foot (overfull). Only `\eject` after it helps, which leaves a gap | fault |
| 2026-12-25 | Chapter 7 | In a one-sided `book` the running head stands over the opening of a chapter and repeats its title: `\use{book}\geometry twoside:off \mainmatter\chapter{Water}Text.` | fault |
| 2026-12-25 | Chapter 7 | `\columns{2}{A.\eject B.}` ignores the `\eject`, without a warning, and there is no way to end a column by hand | gap |
| 2026-12-25 | Chapter 7 | A `\figure` written in `\columns` is set at the width of a column and at the left of the page, neither in its column nor in the middle; with `[h]` it comes after the whole block | fault |
| 2026-12-25 | Chapter 7 | `document` has no `\folio`, and its `\footline` prints `\the\pageno`, not `\thepage`: roman numbers take two definitions, and with one only, `\pageref` and the foot disagree. It has no `\headlinestyle` either | friction |
| 2026-12-25 | Chapter 7 | No crop marks, and no bleed but for covers: the paper and all four margins have to be enlarged by hand | gap |
| 2026-12-25 | Chapter 7 | The page cannot be turned: a landscape page in an upright book is a `\rotatebox` whose size is worked out by hand | gap |
| 2026-12-25 | Chapter 7 | `\the\vsize` prints `475.20000000000005` for `\geometry paper:digest top:0.9in bottom:1in` | fault, small |
