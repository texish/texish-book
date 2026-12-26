# Outline

A proposal, to be changed freely. For someone who writes and wants good pages: no TeX is assumed, and no programming before Part III. Each chapter teaches from examples that are set in the book, and ends where the next begins. Raw material: the guide and reference pages in the earlier engine's `docs/content` (`edadma/texish`), which are checked against the engine and rewritten, not copied.

## Part I. Writing

1. **A First Document**: from an empty file to a page, what an error looks like, and the window of `texish --view`. *Drafted.*
2. **Paragraphs and Words**: spaces, dashes, quotations, emphasis, ties, hyphenation, languages, how a paragraph is broken.
3. **The Parts of a Paper**: titles, sections, lists, quotations, footnotes, cross-references, contents.
4. **Tables and Figures**: tables, images, captions, floats, text beside a picture. *Proofread.*
5. **Mathematics**: from a fraction to numbered, aligned displays; theorems.
6. **Code**: listings, files and parts of files, themes, output.

## Part II. Making a Book

7. **The Page**: paper, margins, two sides, running heads, columns, page breaks and how to argue with them.
8. **Type**: choosing faces, sizes and leading, `\docfont` and `\headingfont`, small capitals, color.
9. **Front to Back**: parts, front and back matter, covers, exercises with solutions at the back.
10. **Finding Things**: bibliography, index, glossary, links and the outline of the PDF. *Proofread.*

## Part III. Programming the Page

11. **Macros**: definitions, arguments, groups, where a space is set.
12. **Values and Decisions**: variables, arithmetic, conditions, loops, sequences, maps, strings.
13. **Boxes and Glue**: the model underneath, horizontal and vertical lists, rules, leaders.
14. **Pictures**: drawing with coordinates, paths, text in a picture, computed drawings. Built around the noon-mark diagram of the sundial book (`chapters/front-to-back/sundials/drawings/circle.texish`).
15. **Writing a Package**: from a macro that is used twice to a package that others use.

## Part IV. The Packages

16. **Diagrams**: node diagrams, flowcharts, automata, entities, railroad, timing. *Drafted; it stands after Chapter 10 until Part III is written.*
17. **Science**: plots, chemistry, circuits, logic.
18. **Music, Chess and Other Pleasures**: music, chords, chess, calendars, maps, bar codes.
19. **Many Scripts**: right to left, Indian scripts, Ethiopic, Chinese, Japanese and Korean. *After text shaping is in the engine.*
20. **Scripture**: USFM, from one booklet to a folded sheet.

## Appendices

- A. Installing texish, and its command line. *After its release.*
- B. The commands, in brief.
- C. The parameters, with their defaults.
- D. For those who know LaTeX.
- E. The covers: the source of the front and the back, all of it texish, with a word on how each works.

## What waits

Final line and page breaks, the cover, the index's page numbers and proofs wait for text shaping.
