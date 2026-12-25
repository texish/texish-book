# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 4 | A float in a box is lost in silence, while its caption is counted and is in the list of figures: `\begin{framed}a` (blank line) `\figure[h]{x\caption{y}}` (blank line) `b\end{framed}`. `[h]` has a place there; anything else should at least be a warning | open |
| 2026-12-25 | Ch. 4 | A `\parbox` or `minipage` takes the centering of what is around it, so words in a cell of a table in `center`, or under `\centering`, are set centered and ragged: `\begin{center}\begin{tabular}{l}\parbox[t]{1in}{some long words}\\\end{tabular}\end{center}` | open |
| 2026-12-25 | Ch. 4 | After a `\parbox[t]` of several lines the next row of a `tabular` stands about 4pt too close, as the last line has no strut under it. The table of the Eddystone uses `\noalign{\vskip 8pt}` for a gap that looks like 4pt | open |
| 2026-12-25 | Ch. 4 | `\tabular` has no column of a width that holds paragraphs (`p{2in}` is an unknown specifier), none that lines numbers up at the point, no width for the whole table, and no way over a page break with repeated headings (only `\halign`). The chapter teaches `\parbox`, `\phantom`, and dividing the table | open |
| 2026-12-25 | Ch. 4 | `\\[4pt]` in a `tabular` prints `[4pt]` in the next row, with no warning. Space between rows needs `\noalign{\vskip 4pt}`, which is hard to explain to a beginner | open |
| 2026-12-25 | Ch. 4 | The rule of `\cline` touches the row under it, unlike the three rules with space: there is no light rule over some of the columns with space around it | open |
| 2026-12-25 | Ch. 4 | `\begin{figure}` and `\begin{table}` are unknown environments; only `\figure{…}` is there. Chapter 1 has said that what is long enough to have an inside is an environment | open |
| 2026-12-25 | Ch. 4 | A caption over a table touches it, since `captionabove` and `captionbelow` are one pair for figures and tables; each table has to set both again. Tables want a pair of their own | open |
| 2026-12-25 | Ch. 4 | What stands beside a `\wrapfigure` but is no text runs across it: a `code` listing, a `framed` box, a centered `tabular`, a `\figure[h]`. No warning for the first two. Each could go down past the figure as a section does | open |
| 2026-12-25 | Ch. 4 | A caption in a narrow `\wrapfigure` is justified, and its words are pulled far apart: `\wrapfigure{r}{1.2in}{x\caption{Wrapped}}` spreads `Figure 2.1:` over the line | open |
| 2026-12-25 | Ch. 4 | `center` puts no space above and below itself, so a picture or a table in it touches the text around it; `quote` does put some | open |
| 2026-12-25 | Ch. 4 | `\figure[p]{x}` reports the error at a line of `document.texish`, not at the line of the document | open |
| 2026-12-25 | Ch. 4 | In an included file `\includegraphics` finds a path from the main document, `\codefile` only from the included file | open |
| 2026-12-25 | Ch. 4 | `texish x.texish -o x.png` writes a PDF named `x.png.pdf`; the ending of `-o` could choose the type | open |
| 2026-12-25 | Ch. 4 | `\label` before `\caption` gives an empty `\ref`, with no warning, where nothing has been numbered yet | open |
| 2026-12-25 | Ch. 4 | `plot` prints a hyphen for the minus of a tick label (`images/tide-curve.png`) | open |
| 2026-12-25 | Ch. 4 | An `\includegraphics` that is an SVG, GIF or TIFF is said to be unreadable "as a PNG or JPEG", which does not say that its kind is not supported (SVG is in the engine's `requests.md`) | open |
