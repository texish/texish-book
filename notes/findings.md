# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Chapter 2 | no line may end after an em dash with no space around it: `harbor---crowded` in a narrow column goes whole to the next line, or over the margin. Lines may end after a hyphen. The earlier engine does the same | to be reported |
| 2026-12-25 | Chapter 2 | `{\usehyphenation{fr}…\par}`: the language, and with it the French spacing, goes on after the group; every other setting ends with it | to be reported |
| 2026-12-25 | Chapter 2 | a paragraph has one language, the one in force where it ends, so a foreign phrase inside it cannot be hyphenated or spaced by its own rules | to be reported |
| 2026-12-25 | Chapter 2 | a loose line has no warning, however wide its spaces: `\begin{minipage}{1.6in}\noindent The keeper's daily responsibilities included trimming the wicks, winding the clockwork and recording extraordinary meteorological circumstances.\end{minipage}` | to be reported |
| 2026-12-25 | Chapter 2 | no italic correction in text: in `(\italic{half})`, `\italic{off}!` and `\italic{half}f` the slanted f runs into what follows | to be reported |
| 2026-12-25 | Chapter 2 | no `\emph`. `\italic` inside `\italic` stays italic, and `{\emshape …}` is the only way to have the one that stands out | to be reported |
| 2026-12-25 | Chapter 2 | no way to say once for a document how a word is divided or that it never is (LaTeX's `\hyphenation{boat-swain}`); only `\softhyphen{}` or `\mbox` at every place. In running text `boat\softhyphen{}swain` is clumsy too, and `\-` is subtraction | to be reported |
| 2026-12-25 | Chapter 2 | no command ends a line within a paragraph: `\\` is a backslash, and there is no `\newline`. An address needs a blank line between its lines | to be reported |
| 2026-12-25 | Chapter 2 | `\={a}` and `\~{n}` look like accents and print `false` and `~n`, without a warning; there is no command for ç, ñ, ø, ß and the like but `\accent` for a few | to be reported |
| 2026-12-25 | Chapter 2 | a long warning is one line, wider than a page or a terminal: `overfull line: …` is about 145 characters | to be reported |
| 2026-12-25 | Chapter 2 | `\ref{nowhere}` prints ?? with no warning | to be reported |
