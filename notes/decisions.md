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
| 2026-12-25 | Chapter 2 shows line ends in a `minipage` of a stated width, since the page's own column is too wide for them to go wrong | Claude |
| 2026-12-25 | Chapter 2 teaches `\usehyphenation` alone and leaves out `\language`, which does the same for a language already loaded | Claude |
| 2026-12-25 | A captured message that is too long for the page is folded at a space (`fold -s -w 62`), as a terminal would fold it, and is otherwise as it was printed | Claude, open |
| 2026-12-25 | Chapter 5 teaches the environments (`cases`, `pmatrix`, `smallmatrix`, `align`, `equation` with `split`), and `\cfrac`, `\middle` and `\xrightarrow`. It leaves out the older commands `\cases{…}`, `\pmatrix{…}`, `\eqno`, `\over` and `\fence`; `gather`, `\binom`, `\overbrace`, `\intertext` and `\substack` are left to Appendix B | Claude, open |
| 2026-12-25 | The examples of Chapter 5 are true statements from many fields (the horizon, tuning, the calendar, partitions, hats, birthdays, a medical test, tides, primes), each checked by calculation or proof. The numbers of Fibonacci come back in a proof, and the horizon where lines are aligned | Claude |
| 2026-12-25 | Chapter 5: the reader is told beforehand of three mistakes, where each arises: a missing brace (5.2), the name of a sign outside the dollars (5.4), an ampersand in a plain display (5.8) | Claude |
| 2026-12-25 | Chapter 5: the paragraphs on numbering, on what to call a theorem and on the box of a proof come after Euclid's theorem, and the advice on letters in a sentence before arrows, so that few pages end early | Claude |
| 2026-12-25 | Chapter 5 has ten sections, one more than the brief asks: "A Formula with a Name" teaches `\set` with a formula, and stays short | the director's wish |
| 2026-12-25 | In Chapter 5 the integral comes before the sum, and the continued fraction before fractions in the line, so that the long examples leave no large gaps at the foot of a page | Claude |
| 2026-12-25 | The chapter file of Chapter 5 loads `theorem` and declares `theorem`, `lemma` and `definition` for the whole book, numbered together within the chapter | Claude, open |
| 2026-12-25 | What would number or list itself in the book (a heading, a table of contents, a note in the margin) is shown as a file and a picture of its page. `chapters/<chapter>/pages.zsh` makes the pictures and the captured output again; they are kept in the repository | Claude |
| 2026-12-25 | Chapter 3 is built around one paper on the daily delay of the tide, by the Ann Shore of Chapter 1, and ends with the whole of it | Claude |
| 2026-12-25 | Later chapters are named in words ("a later chapter") until they have labels to refer to | Claude, open |
| 2026-12-25 | The text is EB Garamond, 12 on 15 points, as on the covers, with inner margins of 0.95 in and outer ones of 1.45 in: lines of about 80 characters in place of 95 | Claude's recommendation, shown to the author; easy to change in the preamble |
| 2026-12-25 | The paper of Chapter 3 is shown as pages: the source of a page on the left, a picture of the page on the right. All pictures of pages come from sheets of 6 by 9 inches, at or near their real size | Claude |
| 2026-12-25 | Chapter 1 has the reader break the letter on purpose and find its PDF gone, then ends with the window of `texish --view`, described without a picture. The closing list of what was learned is dropped | Claude |
<<<<<<< HEAD
| 2026-12-25 | Chapter 19 takes its longer texts from one source, Article 1 of the Universal Declaration, in the texts of the "UDHR in XML" project (efele.net/udhr), which carries on Unicode's collection; the others are the *Odyssey*, *Anna Karenina*, Genesis, al-Mutanabbi, the *Analects*, Bashō and the *Tirukkural*, from Wikisource. All were compared with the source by program. The Tamil translation has a misspelling in its second word, hence the *Tirukkural* there | Claude |
| 2026-12-25 | In Chapter 19 the listings are in the typeface of the script (`codefont`), because the typewriter face prints boxes for most of them; the chapter tells the reader so | Claude, open |
| 2026-12-25 | The Amharic example has spaces where the source has the wordspace ፡, as modern printing does, and says so; the space before the danda in the Hindi and Punjabi is a tie | Claude, open |
| 2026-12-25 | Chapter 19 teaches `\typeface`, which Chapter 8 does not name yet | Claude, open |
=======
| 2026-12-25 | Chapter 6 prints programs that are in `chapters/code/`, and `chapters/code/run.zsh` runs them and keeps what they print. `awk.tmLanguage.json` is at the top of the repository because a grammar is looked for beside the main file | Claude |
| 2026-12-25 | An example with a listing in it is a `codeexample`, which lists its source with `\code[texish]{…}`, since `example` would end at the inner `\end{code}`. `placed` (an example whose result is a real figure of the book) is the same as in Chapter 4 | Claude |
| 2026-12-25 | Chapter 6 teaches one form for the options of a listing, the brackets, and not `lines:` and `region:` before the file, which work too | Claude |
| 2026-12-25 | What stands in a program's comments for texish (region marks, names of lines) is shown as `cat` prints the file, since a listing of it leaves them out | Claude |
| 2026-12-25 | Chapter 7: pages are pictures, made from sources in `chapters/the-page/` by its `pages.zsh`. Facing pages are one sheet, set with `\arrange nup cols:2`, and one text on a kitchen garden serves for most of them, so that only the page changes from picture to picture. Where the lines or the heads matter, only the tops of two pages are shown, one over the other, large enough to read | Claude |
| 2026-12-25 | Chapter 7: its pictures are numbered figures, unlike the small pages of Chapter 8. They are large, and as floats they leave no gaps at the foot of a page | Claude |
| 2026-12-25 | Chapter 7: the measure recommended is 45 to 75 characters, 80 at most. Counted in the PDF, this book's own lines have about 84, not the 80 noted above, and the chapter says so | Claude; the measure of the book is open |
| 2026-12-25 | Chapter 7: turned tables and bleed by hand are out, until the engine has `\landscape` and bleed. Comments in the section "Sideways" and under "Paper and Trim" mark the places | Claude |
| 2026-12-25 | Chapter 8: the pictures of its pages keep their colors, since the text speaks of them | Claude |
| 2026-12-25 | Chapter 8: Playfair Display, regular, italic and bold (Open Font License, its text beside them), is in the repository as the example of a face that does not come with texish | Claude |
| 2026-12-25 | Chapter 8: `\whenused` is left to Chapter 15; the theme shown styles only what `document` has | Claude |
| 2026-12-25 | Chapter 9 carries one invented book through, *The Shadow and the Hour* by Ines Marlow, on sundials, whose facts are real. All of it is in `chapters/front-to-back/sundials/`, and the pages shown are its own pages | Claude |
| 2026-12-25 | Chapter 9: `chapters/front-to-back/pages.zsh` takes the pictures from the pages of that book; `tools/pages.zsh`, shared with Chapter 8, makes those that are a file of one page (the covers) | Claude |
| 2026-12-25 | Chapter 9: the covers of the sundial book are in its main file, and are shown from there. How a cover is made for a printer (bleed, trim, one sheet) waits for the engine; two comments in the source of the chapter mark where that and formatted titles go | Claude |
| 2026-12-25 | Chapter 9 teaches `\at` and one `\circle` for the cover, with places in points and no `\calc`; all other drawing is left to Chapter 14 | Claude |
| 2026-12-25 | Chapter 9 shows its own checklist and describes this book's `render.zsh` in words, since no knowledge of a shell is assumed | Claude |
| 2026-12-25 | The Gulf is called the Gulf of America, as United States federal maps have named it since 2025 | author |
| 2026-12-25 | The rows of a table stand at even distances: a few points more between groups of rows look like a fault. A group is shown by a rule or a heading, or not at all | author, who took it for one in Table 4.1 |
| 2026-12-25 | Chapter 2 teaches `\emph` for a word that must stand out in italic text too, and not `\emshape`; `\foreign` for a phrase; and `\hyphenation` before `\softhyphen`. A group is explained where the language changes for a passage | Claude |
| 2026-12-25 | Chapter 2: columns are as wide as they must be for the lines to set without a warning, but in two examples, whose loose lines are the point: the boatswain and the lighthouse. `tools/render.zsh` lists those four lines on every run | Claude |
| 2026-12-25 | Chapter 2: comments are explained with the characters that do not print, and web addresses beside them | the proofreader's suggestion |
| 2026-12-25 | A loose line in the text is mended by a change of words, never by spacing or a setting | the director's rule |
| 2026-12-25 | The sundial book has a diagram in picture mode: the stick, its circle and the tip of its shadow, computed for each quarter of an hour. Chapter 9 shows the page and how the file is called in; Chapter 14 is to build the drawing step by step | author's idea |
| 2026-12-26 | Chapter 4 teaches the columns `l r c S p X`, `\cmidrule`, `\\[5pt]` and `\multicolumn`, with `\rowcolors` and `>{\raggedright}` in a sentence each. `\multirow`, `m`, `b`, `@{…}` and `\noalign` are left to Appendix B | Claude |
| 2026-12-26 | Chapter 4: `textfraction`, `bottomfraction` and `\suppressfloats` are not named there; Chapter 7 has what a reader needs of them | Claude |
| 2026-12-26 | Chapter 4: the captions of its photographs name the month and the photographer, October 2020 and NASA/Ben Smegelsky, as the chapter tells the reader to do | the director |
| 2026-12-26 | Chapter 4: Ganymede is 5,262 km across (JPL's table of satellites), not the older 5,268 | the proofreader |
| 2026-12-26 | Chapter 4: the tide curve is drawn with type of 15 points on a sheet 4.6 inches wide, so that its labels come out at 10 points where it is used at 3 inches and at 6 in the small paper of Figure 4.2. Its axis is in meters, with the wave of the Moon taken as one meter | Claude |
| 2026-12-26 | Chapter 4: the small paper on tides finds its picture as `images/tide-curve.png`, as a reader's would, through a link `images` beside its source | the proofreader's suggestion |
| 2026-12-26 | Chapter 4: advice on captions, and on a picture beside text, stands before the examples, so that the pages fill and each figure stays by its source | the proofreader's suggestion |
| 2026-12-26 | Chapter 1 names `\\` in one sentence, beside the blank line, and its letter stays as it is: a signature under an indented paragraph would have its first line set in and its second at the margin | Claude |
| 2026-12-26 | Chapter 2 makes its address with `\\`; Chapter 3 teaches `verse` and uses it in its paper | Claude |
| 2026-12-26 | Chapter 3 shows a reference to a missing label as a file, `harbors.texish`, and the warning, so that the book itself sets without one. Of what texish printed, the last two lines are left out | Claude |
| 2026-12-26 | Chapter 3: Section 3.9 must begin on a right-hand page, so that the source of the paper is on the left and its page on the right. The passages before it are kept short for that; look at it after any change to the chapter | Claude |
| 2026-12-26 | The `\medskip`s around `center` are gone, as it has space of its own. Those around a `\centerline` stay, as it has none | Claude |
>>>>>>> third-group

**Open for the author:** a licence for the text and one for the examples; whether the book is also to be sold in print.
