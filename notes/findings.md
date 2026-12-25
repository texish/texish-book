# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 6: `\verb`, the environment `code` | Not usable in an argument or a table cell: `\footnote{\verb!x_y!}`, `\begin{tabular}{l}\verb!a_b!\end{tabular}`, `\figure{\begin{code}…\end{code}}`. The error is clear, but the reader has to learn where each works; in cells and floats people expect both | to report |
| 2026-12-25 | Ch. 6: `\code[c]{…}` in `\figure{…}` | With `//` in it, `\figure[h]{\code[c]{int x; /* // hi */ ⏎ int y; }}` stops: "expected a verbatim {…} argument" | to report |
| 2026-12-25 | Ch. 6: Listing in a list or a quotation | It ignores the indent: in `itemize` or `quote` a `code` or `verbatim` block starts at the page's left margin, further left than the text of the item | to report |
| 2026-12-25 | Ch. 6: `\begin{code}[python]` | Sets `[python]` as the first line of the code, without a warning. `\code[python]{…}` takes the language, so everyone will try it | to report |
| 2026-12-25 | Ch. 6: `codetheme` | `\set codetheme {onelite}` silently gives `onelight`. A wrong `codelang` is an error | to report |
| 2026-12-25 | Ch. 6: Line numbers | None, and no way to set one line apart (a tint, bold) in a listing. The chapter says so and advises comments in the program; a gap | to report |
| 2026-12-25 | Ch. 6: Captions of listings | No listing of its own kind: in `\figure` it is a Figure. `\newcounter{listing}\set captionkind {Listing}\set captioncounter {listing}` works with a bare `\caption`, but `book` resets only figures and tables at a chapter, and a listing that may break over pages cannot have one kept with it | to report |
| 2026-12-25 | Ch. 6: Region marks | Only after `//`, `#`, `--`, `;`: no `/* tag::x[] */` or `<!-- tag::x[] -->`, so HTML, CSS and older C have to go by line numbers. A `%` is missing too (TeX, Erlang, Prolog, the last two of which have grammars) | to report |
| 2026-12-25 | Ch. 6: Grammar beside the document | `awk.tmLanguage.json` is looked for beside the main file, though `\codefile{code/sizes.awk}` in an included chapter is found from the chapter: a third user of the two rules of paths being mended. If it is missing, `\codefile` sets the file without colors and says nothing | to report |
| 2026-12-25 | Ch. 6: `codefont` | The typewriter face that goes with the text (Latin Modern Mono) has no name that `codefont` takes, so a listing cannot be in the face of `\mono`. The reverse works, `\set monofont {jetbrains}` | to report |
| 2026-12-25 | Ch. 6: Kept box after a float | After a `\table[h]` that had to go to the top of a page, a `framed` with `boxkeep` 1 further down that page misjudges the room: it parts from the lines before it in spite of `\addpenalty{10000}`, or is cut in two. Twenty short paragraphs, `\table[h]{\vskip 280pt\caption{T}}`, a heading, then an `example` with 24 lines of listing | to report |
| 2026-12-25 | Ch. 6: `print` theme, `bash` | `for m in 8 9 10; do cal $m 1752; done`: the numbers of the list are gray like strings, 1752 is black | to report |
