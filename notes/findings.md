# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | `\ref` and its kin | A reference to a label that nothing declares prints `??` and no warning is given: `\use{document} \ref{nope}` | to report |
| 2026-12-25 | `\item`, `\label` | A label in an entry of an `enumerate` is silently that of the section around it, so `\ref` prints the section's number (or nothing, before the first section) and never the entry's | to report |
| 2026-12-25 | `\section` | No short title for the contents and the running head. `\section[Short]{A long title}` takes `[Short]` for the title and sets the rest as text, without a word | to report |
| 2026-12-25 | text | No command ends a line within a paragraph, and there is no environment for verse. Each line must be a paragraph, with `\set parindent {0}`, and a line that runs over cannot be told from a new one. `\\` prints a backslash | to report |
| 2026-12-25 | `\appendix` | `\autoref` to an appendix prints "Section A" | to report |
| 2026-12-25 | `\marginpar` | Two notes in neighboring lines are printed over each other, without a warning | to report |
| 2026-12-25 | `\includegraphics` | In an included file a picture is looked for from the main file's folder only: `\includegraphics{i.png}` in `sub/z.texish` does not find `sub/i.png`. `\include` does the same, but `\codefile` and `\verbatimfile` there look beside the included file and nowhere else, so one chapter needs two kinds of path | to report |
| 2026-12-25 | warnings | A warning is one long line that ends "…uses the last at line 6 of twice.texish", with the place run into the sentence and no line shown; an error names the place first and shows it | to report |
| 2026-12-25 | `\set` | `\set boxparindent {15pt}`, a setting that `box` no longer has, was taken without a word, and the book's examples had no indents | to report |
| 2026-12-25 | `\ref`, `\autoref` | A reference to the label of a heading with a star prints nothing, not even `??`, and no warning is given: `\section*{A}\label{a} See \ref{a}.` | to report |
| 2026-12-25 | line breaking | A line whose words are pulled far apart (before a long `\verb`, which cannot be divided) is set without a warning; only a line too long gets one | to report |
| 2026-12-25 | running head | Heads without a descender ("Lists", "Sections") sit about 1.7 pt lower than the others | to report |
| 2026-12-25 | text | A web address in the text loses its end, and the rest of its line, without a warning, since `//` begins a comment: `See https://tides.org/a for more` prints "See https:" | to report |
| 2026-12-25 | Chapter 7 | No command makes one page a line longer or shorter. `{\set vsize {4.63in} … }` around the paragraph at the foot does it, but the height must be worked out by hand, a chapter's last page needs `\eject` inside the group, and the folio moves down with the text, where it should stay put | gap |
| 2026-12-25 | Chapter 7 | A float nearly as high as the text gets no page of its own: with `\geometry paper:digest top:0.9in bottom:1in`, a page of paragraphs, `\table{\vbox to:6.3in{\vfil}}` and more paragraphs, two lines of text are set under the table, over the foot (overfull). Only `\eject` after it helps, which leaves a gap | fault |
| 2026-12-25 | Chapter 7 | In a one-sided `book` the running head stands over the opening of a chapter and repeats its title: `\use{book}\geometry twoside:off \mainmatter\chapter{Water}Text.` | fault |
| 2026-12-25 | Chapter 7 | `\columns{2}{A.\eject B.}` ignores the `\eject`, without a warning, and there is no way to end a column by hand | gap |
| 2026-12-25 | Chapter 7 | A `\figure` written in `\columns` is set at the width of a column and at the left of the page, neither in its column nor in the middle; with `[h]` it comes after the whole block | fault |
| 2026-12-25 | Chapter 7 | `document` has no `\folio`, and its `\footline` prints `\the\pageno`, not `\thepage`: roman numbers take two definitions, and with one only, `\pageref` and the foot disagree. It has no `\headlinestyle` either | friction |
| 2026-12-25 | Chapter 7 | No crop marks, and no bleed but for covers: the paper and all four margins have to be enlarged by hand | gap |
| 2026-12-25 | Chapter 7 | The page cannot be turned: a landscape page in an upright book is a `\rotatebox` whose size is worked out by hand | gap |
| 2026-12-25 | Chapter 7 | `\the\vsize` prints `475.20000000000005` for `\geometry paper:digest top:0.9in bottom:1in` | fault, small |
