# Decisions

| Date | Decision | Whose |
|---|---|---|
| 2026-12-21 | The book is a user's guide to texish, not a book on how it works inside; working title *The Texish Book* | the author |
| 2026-12-24 | It has a public repository in the texish organization, `texish-book`, which leaves the name `book` to the package | the author asked for the repository; the name was Claude's |
| 2026-12-24 | It is set with the new engine only (`texish/texish`), from its `dev` branch | Claude's, open |
| 2026-12-24 | Every example is an `example` environment: one text, listed and set, so the two cannot differ. What cannot be shown that way (a whole file, an error) is captured from a real run into a file and included | Claude's, open |
| 2026-12-24 | Outline of four parts and twenty chapters | Claude's, a proposal |
| 2026-12-24 | Trim 7.5 × 9.25 in, Latin Modern, listings on a grey tint, results in a thin frame | Claude's, a first design |
| 2026-12-24 | American spelling | Claude's, open |
| 2026-12-24 | Front cover: an italic ampersand of EB Garamond, solid at the left and its bare construction at the right, in cream on dark blue with orange lines. Chosen from three sketches: "the first one, but with the blueish background of the second" | the author |
| 2026-12-24 | Back cover: a paragraph on boxes and glue that begins as plain text and turns, line by line, into its boxes, glue, baselines and badness, with the text still faintly there at the end. Its measures and breaks are computed from the font | the author's idea; the paragraph and details are Claude's |
| 2026-12-24 | The front cover shows more of how its letter is made: the font's grid, the curvature of the outline, the width and the coordinates of its points, all read from the font | the author asked for more detail; which is Claude's choice |
| 2026-12-24 | An appendix prints the source of both covers, and it is texish alone: `covers/sketches.py` goes, and the covers are rewritten with two commands being added to the engine, one that reads back a set paragraph and one that makes text a path. The back then shows the breaks and glue texish itself chose, and the glue between the lines | the author |
| 2026-12-24 | Packages will have repositories of their own, and texish will fetch them by a manifest; Chapters 1 and 15 and Appendix A must follow | the author |
| 2026-12-24 | The back cover is texish alone: the paragraph is set as any text is, and drawn from what `\boxparts` reads back. It is two paragraphs now, so that the space between them and the indent show; the letters fade to about a quarter as boxes, springs, sizes and badness come in | the author asked for the vertical glue and other details; the second paragraph is Claude's choice |
| 2026-12-24 | The front cover is texish alone too, with the look it had: `\textpath` draws the letter's outline and `\textoutline` gives the points, the curvature and the measures. The script, the sketches and all generated files are gone (the git log has them). Which points get their coordinates is a list in the source, chosen by eye | the author's wish for both covers |
| 2026-12-24 | Each cover's file is read in a group, so that the names it defines cannot reach the chapters | Claude |
| 2026-12-25 | Pictures are in `images/` at the root of the book, so that the paths in the examples of Chapter 4 are short and like a reader's own. What texish draws for them has its source in the chapter's directory | Claude |
| 2026-12-25 | A second kind of example, `placed`, in the preamble: the source is listed, and the result is set in the page without a frame. It is for figures and tables with captions, which are then real ones of the book. In the frame of an `example` a float is lost, though its caption is counted | Claude |
| 2026-12-25 | Chapter 4 teaches tables with the three rules and no upright ones, captions over tables and under figures, and says nothing of shapes other than a rectangle for text to flow around | Claude |
| 2026-12-25 | The photographs in Chapter 4 are NASA's, taken at Cape Canaveral on October 13, 2020 (NASA/Ben Smegelsky): `images/lighthouse.jpg` is KSC-20201013-PH-JBS02_0006 and `images/station.jpg` KSC-20201013-PH-JBS02_0020, both in the 1280-pixel size of images.nasa.gov, unchanged. NASA's images are in general not under copyright in the United States (its media usage guidelines) | Claude |
| 2026-12-25 | `images/tide-curve.png` and the two pages `images/floats_1.png` and `floats_2.png` are made by texish from `chapters/tables-and-figures/`; `.gitignore` lets the PNG files of `images/` through | Claude |

**Open for the author:** a licence for the text and one for the examples; whether the book is also to be sold in print.
