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
