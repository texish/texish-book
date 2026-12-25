# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 9, chapters | A float on the page where a chapter opens is set above the chapter's heading: `\use{book} \chapter{Tides} \table{x \caption{Heights}} Some words.` The sundial book writes `\table[h]` | open |
| 2026-12-25 | Ch. 9, covers | Whatever a cover draws beyond the edge gives the warning "a picture's drawing spills outside its declared width", though a cover is cut there: `\frontcover[navy]{\nostroke\fill{red}\rect{-9 100 342 50}}` on 4.5x7. `book.texish` says that one drawing serves with a bleed and without; it does, but never without a warning. The chapter's cover has no art that reaches the edge, only the background | open |
| 2026-12-25 | Ch. 9, covers | The PDF of a cover with a bleed does not say where it is to be cut: its TrimBox and BleedBox are the whole sheet. `\frontcover[…][0.125in]` knows the trim. There are no crop marks either, and no colors but RGB | open, a gap |
| 2026-12-25 | Ch. 9, covers | There is nothing for a whole wrap (back, spine, front): the sheet's width and the places of the spine and the front are worked out by hand in `sundials/cover.texish` | open, a wish |
| 2026-12-25 | Ch. 9, settings | `\geometry` ends with its line, in silence: with `\geometry paper:a5` and `margin:1in` on the next line, "margin:1in" is printed as text. In a book that puts a page before the half-title and moves every number. The sundial book has two `\geometry` lines | open |
| 2026-12-25 | Ch. 9, `\verb` | `\verb` in the argument of a command is an error, and so in a cell of a `tabular`, a `\multicolumn`, a `\centerline` or a footnote: `\begin{tabular}{l}\verb\|\x\| \\\end{tabular}`. The chapter's table of commands has a macro of its own for it, `\cs` | open |
| 2026-12-25 | Ch. 9, chapters | No setting lets chapters open on the next page, left or right, in a two-sided book, as most novels do. `\def openpage {\eject}` does it for parts and divisions as well, and a chapter that opens on a left page then has its own title in the running head above it | open, a gap |
| 2026-12-25 | Ch. 9, contents | In a book with parts the appendices are listed under the last part, with nothing between: "A The Dial through the Year" follows "4 Setting It Up", and so does "Solutions". A line for the back matter, or some space, would show where the part ends; nor does "A" say "Appendix" | open |
| 2026-12-25 | Ch. 9, chapters | A numbered `\section` in a preface is "0.1", or goes by the last chapter's number in the back matter. The chapter advises `\section*` | open |
| 2026-12-25 | Ch. 9, references | `\autoref` to a chapter without a number prints nothing, with no warning: `\frontmatter\chapter{Preface}\label{p} See \autoref{p}.` gives "See ." The title would be the thing to print | open |
| 2026-12-25 | Ch. 9, chapters | An introduction in the main matter that has no number but is in the contents takes `\chapter*{Introduction}\tocentry{0}{}{Introduction}`. The star does two things, and there is no way to say only the first. The chapter advises a numbered introduction | open |
| 2026-12-25 | Ch. 9, exercises | An exercise stands 3pt under the text before it (`theoremabove`), hardly to be told from the next line of the paragraph | open |
| 2026-12-25 | Ch. 9, drafts | To set one chapter of a book as it is in the book takes a second file, the labels, `\setcounter{chapter}{3}` and `\set pageno`. An option such as `--only chapters/setting-up.texish`, which sets the whole and writes a part, would do it | open, a wish |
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
