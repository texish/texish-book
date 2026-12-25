# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 10, citing, numbers | The note goes to the wrong work: `\citationscheme{numeric} \cite[p.~159]{hensen1877 darwin1881}` prints `[3, 6, p. 159]`, where 6 is Hensen. The keys are sorted by number and the note is put after the last | open, a bug |
| 2026-12-25 | Ch. 10, citing, author and year | A citation is no link: `\cite{darwin1881}` has no link annotation in the PDF, while by number it leads to the entry. `\bibyearlabel` takes the `\ref` as a value | open, a bug |
| 2026-12-25 | Ch. 10, citing, author and year | Two authors of one last name are taken for one: books of 1887 by Charles and by Francis Darwin are `(Darwin 1887a, 1887b)`. Wanted: initials, C. Darwin and F. Darwin | open, a bug |
| 2026-12-25 | Ch. 10, list | The fields `translator`, `editor` of a book that has an author, `volumes`, `origyear`/`origdate`, `urldate`, `chapter`, and `series`, `volume` and `edition` of an `@incollection` are dropped in silence. The chapter sends translators and first years to `note` | open, a gap |
| 2026-12-25 | Ch. 10, list | `@inbook` with an author, title, chapter, pages and publisher prints the title as a part in quotation marks, and drops the chapter and the pages | open, a bug |
| 2026-12-25 | Ch. 10, list, index, glossary | Letters with accents sort after Z: `Ångström`, `Évans` after `Zuck`; in the index Å and É have groups of their own after Z | open, a bug |
| 2026-12-25 | Ch. 10, list | No way to say how an author sorts: `van Rhee` is always under V. A field such as `sortname` is wanted | open, a gap |
| 2026-12-25 | Ch. 10, citing | No page for each of several works in one citation, no words before a work (`see Darwin 1881`), no year alone (`Darwin showed (1881)`), no capital for a particle that begins a sentence (`\citet{vanrhee1977}` prints `van Rhee`), and no citations as full notes at the foot, with a short form after the first | open, a gap |
| 2026-12-25 | Ch. 10, list | No list for each chapter: two `\printbibliography` print the same works, those of the whole document | open, a gap |
| 2026-12-25 | Ch. 10, list | An error in a `.bib` file, or a missing one, is shown at a line of `bibliography.texish`, not at the document's `\bibliographydata` | open |
| 2026-12-25 | Ch. 10, index | A mistake in an entry, `\index{x\|nosuch}`, is reported at column 1752 of a line that is the whole index, not where the entry is | open |
| 2026-12-25 | Ch. 10, index | A column or a page may end between an entry and its first subentry (`worms` at the foot, `hearing of` at the top of the next), and an entry that goes on is not repeated as `worms (continued)` | open |
| 2026-12-25 | Ch. 10, index | No warning for a range never closed (`\index{a\|(}`) or never opened, or for a `see` to an entry that does not exist | open |
| 2026-12-25 | Ch. 10, index | Mentions on pages 1, 2, 3 and 4 are printed as `1–4`, as if one passage ran over them. There is no way to have them apart | open, a wish |
| 2026-12-25 | Ch. 10, glossary | No abbreviations: nothing that prints `digital object identifier (DOI)` at the first use and `DOI` afterward, with a new start in each chapter. The chapter says to do it by hand | open, a gap |
| 2026-12-25 | Ch. 10, glossary | A word used only in the glossary itself, in the definition of another, counts as used: with `pages:all` the page of the glossary is among its pages | open |
| 2026-12-25 | Ch. 10, links | `\url` and `\href` never break: `\use{document} Darwin's book can be read at \href{https://darwin-online.org.uk/}{the site of all his works, with pictures of the pages, which is long enough to need two lines}.` leaves a line with huge spaces and no warning, or overfull. An address should break after a slash as it does in the list of works, and at `?`, `&`, `=` and `-`; the words of a link at any space | open, a gap |
| 2026-12-25 | Ch. 10, PDF | No page labels: with front matter in roman numerals the page with 1 at its foot is the viewer's ninth or so. The chapter does not mention it, and owes a sentence when they are there | open, a gap |
| 2026-12-25 | Ch. 10, PDF | No language in the PDF (`/Lang`), which programs that read aloud need | open, a gap |
| 2026-12-25 | Ch. 10, listings | A `//` in the address of a `\url` or `\href` is colored as a comment, with all that follows it on the line | open |
| 2026-12-25 | Ch. 10, `\use` | A document finds itself in place of a package of its name: `glossary.texish` with `\use{glossary}` loads itself, and the error is `Unknown command: \glossaryentry`. Any file so named in the directory does it, too | open |
| 2026-12-25 | Ch. 10, `tools/pages.zsh` | It passes when a page that was one becomes two, if the PNG of an earlier run is still there | open, in this repository |
