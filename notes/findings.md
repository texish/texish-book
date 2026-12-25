# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 9, covers | Whatever a cover draws beyond the edge gives the warning "a picture's drawing spills outside its declared width", though a cover is cut there: `\frontcover[navy]{\nostroke\fill{red}\rect{-9 100 342 50}}` on 4.5x7. `book.texish` says that one drawing serves with a bleed and without; it does, but never without a warning. The chapter's cover has no art that reaches the edge, only the background | open |
| 2026-12-25 | Ch. 9, covers | The PDF of a cover with a bleed does not say where it is to be cut: its TrimBox and BleedBox are the whole sheet. `\frontcover[…][0.125in]` knows the trim. There are no crop marks either, and no colors but RGB | open, a gap |
| 2026-12-25 | Ch. 9, covers | There is nothing for a whole wrap (back, spine, front): the sheet's width and the places of the spine and the front must be worked out by hand | open, a wish |
| 2026-12-25 | Ch. 9, drafts | To set one chapter of a book as it is in the book takes a second file, the labels, `\setcounter{chapter}{3}` and `\set pageno`. An option such as `--only chapters/setting-up.texish`, which sets the whole and writes a part, would do it | open, a wish |
| 2026-12-25 | Ch. 9, contents | A numbered `\section` in a `\chapter*` without `toc:on` is listed in the contents, with its chapter not there, so it stands under the chapter before: `\use{book} \contents \mainmatter \chapter{One} x \chapter*{Two}\section{In two} y`. The chapter advises `\section*` | open |
| 2026-12-25 | Ch. 9, lists | The names of the lists are easy to mix up: `\listoffigs`, `\listoftabs` and `\listoflists` have a heading, while `\listoffigures`, `\listoftables` and `\listoflistings` have none; "listoflists" reads as a list of lists | open |
| 2026-12-25 | `\ref` and its kin | A reference to a label that nothing declares prints `??` and no warning is given: `\use{document} \ref{nope}` | to report |
| 2026-12-25 | `\item`, `\label` | A label in an entry of an `enumerate` is silently that of the section around it, so `\ref` prints the section's number (or nothing, before the first section) and never the entry's | to report |
| 2026-12-25 | `\section` | No short title for the contents and the running head. `\section[Short]{A long title}` takes `[Short]` for the title and sets the rest as text, without a word | to report |
| 2026-12-25 | text | No command ends a line within a paragraph, and there is no environment for verse. Each line must be a paragraph, with `\set parindent {0}`, and a line that runs over cannot be told from a new one. `\\` prints a backslash | to report |
| 2026-12-25 | `\appendix` | `\autoref` to an appendix prints "Section A" | to report |
| 2026-12-25 | `\marginpar` | Two notes in neighboring lines are printed over each other, without a warning | to report |
| 2026-12-25 | `\includegraphics` | In an included file a picture is looked for from the main file's folder only: `\includegraphics{i.png}` in `sub/z.texish` does not find `sub/i.png`. `\include` does the same, but `\codefile` and `\verbatimfile` there look beside the included file and nowhere else, so one chapter needs two kinds of path | to report |
| 2026-12-25 | warnings | A warning is one long line that ends "…uses the last at line 6 of twice.texish", with the place run into the sentence and no line shown; an error names the place first and shows it | to report |
| 2026-12-25 | `\set` | `\set boxparindent {15pt}`, a setting that `box` no longer has, was taken without a word, and the book's examples had no indents | to report |
| 2026-12-25 | `\ref` | `\ref` to the label of a heading with a star prints nothing, not even `??`, and no warning is given (`\autoref` prints the title): `\section*{A}\label{a} See \ref{a}.` | to report |
| 2026-12-25 | line breaking | A line whose words are pulled far apart (before a long `\verb`, which cannot be divided) is set without a warning; only a line too long gets one | to report |
| 2026-12-25 | text | A web address in the text loses its end, and the rest of its line, without a warning, since `//` begins a comment: `See https://tides.org/a for more` prints "See https:" | to report |
| 2026-12-25 | Ch. 6: marks in the comments of a program | A page that explains them cannot show them. `\verbatimfile` drops the lines `// tag::x[]` of a file without a word, though it is for text set as it is, and a `code` environment takes `// mark::[]` and `// label::a[]` off its lines, those of texish source too. Only `verbatim`, or a file whose lines begin with something else (`cat -n`), shows them | to report |
| 2026-12-25 | Ch. 6: region marks | Not after `!`, the comment of Fortran, whose grammar is bundled: `! tag::x[]` with `\codefile[region:x]{a.f90}` says "the file marks no regions" | to report |
| 2026-12-25 | Ch. 6: line numbers | They are copied with the code from the PDF, so a numbered listing cannot be pasted and run | to report |
| 2026-12-25 | Ch. 6: grammar beside the document | A grammar is looked for beside the main file only: with `awk.tmLanguage.json` in `sub/`, beside `sub/ch.texish`, the `\codefile{sizes.awk}` in that included file finds the program and not the grammar. The listing is then plain, and nothing is said | to report |
| 2026-12-25 | Chapter 7 | No crop marks, and no bleed but for covers: the paper and the margins have to be enlarged by hand | gap, being built |
| 2026-12-25 | Chapter 7 | The page cannot be turned: a landscape page in an upright book is a `\rotatebox` whose size is worked out by hand | gap, being built |
| 2026-12-25 | Chapter 7 | A heading that begins a page after `\eject` (or begins the document) keeps the space above it, and stands 14 pt lower than one that comes to the head of a page by itself, and so lower than the text of the page beside it: `\use{document} A\eject \section*{Forced}Two.` | to report |
| 2026-12-25 | `\loadfont` | In an included file a font is looked for from the main file's folder only, as `\include` and `\includegraphics` do: `\loadfont{pf}{Pf.ttf}` in `sub/k.texish` does not find `sub/Pf.ttf` | to report |
| 2026-12-25 | Ch. 8, `example` | `\section` in an example would be numbered and listed in the book, so pages with headings are set apart and shown as PNG. A page of a PDF, or a document set in a box, would be better in print | open, a wish |
| 2026-12-25 | `\font` | A style that does not exist is reported as a font that is not loaded, and the names of the styles are not given: `\font noto 11 semibld` | to report |
