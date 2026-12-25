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
| 2026-12-25 | listings | The faces that stand in for a missing character have no Arabic, no Indian script and no Ethiopic, so a listing in the usual face prints boxes for them: `\font jetbrains 10 regular سلام`. Chapter 19 sets `codefont` to the face of the script | to report |
| 2026-12-25 | fallback | Hebrew, Chinese, Japanese and Korean typed in a Latin face come from another face without a warning, the Hebrew from New Computer Modern, which looks unlike `hebrew`: `\font ebgaramond 12 regular שלום` | to report |
| 2026-12-25 | `tabular` | Under `\rtl` the columns still run from left to right: `\rtl \begin{tabular}{l r}א & ב \\ \end{tabular}` has א at the left | to report |
| 2026-12-25 | `\footnote` | Under `\rtl` the rule above the notes stays at the left | to report |
| 2026-12-25 | `\section` | A heading of Latin words under `\rtl` stands at the left, though a paragraph of them stands at the right: `\rtl \section*{Contents}` | to report |
| 2026-12-25 | `book` | Under `\rtl` page 1 still has its inner margin at the left, as a book bound at the left; a Hebrew or Arabic book is bound at the right | to report |
| 2026-12-25 | line breaking, Ethiopic | No line ends after the wordspace ፡ (Unicode has a break there), so a text with it is one long line: `\hsize=100pt \font ethiopic 14 regular የሰው፡ልጅ፡ሁሉ፡ሲወለድ፡ነጻና`. With `\usehyphenation{mul-ethi}` lines break inside the words, with a hyphen, which the script does not use | to report |
| 2026-12-25 | line breaking, Chinese | Where no way of breaking is within the tolerance, the whole paragraph is set in one line, 307 points in 100: `\font cjksc 14 regular \parbox{100pt}{人人生而自由，在尊严和texish权利上一律平等。}`. In English the lines are filled one after another. `\set tolerance {9999}` breaks it | to report |
| 2026-12-25 | line breaking, Chinese and Japanese | A line may begin with `…`, `—`, `・`, `ヵ`, `ヶ`, `ゝ`, `ゞ`, `〜`, `％`, `℃`, `゛`, `゜` and with an ASCII `)` `]` `,` `.` `?` `:` `;` `%`, and may end with `(`, `[`, `￥`, `¥`, `＃`, `№` | to report |
| 2026-12-25 | justification, Korean | A line is made full by parting the syllables within the words as well as the words, so words fall apart: Article 1 in `\font cjkkr 13 regular` on 288 points | to report |
| 2026-12-25 | Chinese and Japanese | A line end in the source is a space between two ideographs; `//` at the end of the line avoids it | to report |
| 2026-12-25 | Chinese and Japanese | No space is put between ideographs and Latin letters or figures, marks that follow each other (`」、「`) are not closed up, and there are no ruby, no emphasis dots and no vertical lines | to report |
| 2026-12-25 | marks, Ezra SIL | A vowel with a second mark under the same letter stands about an eighth of an em further left than HarfBuzz puts the pair: `\font ezra 40 regular \rtl אָֽ`, the same with אֵ֥. A vowel alone is right | to report |
| 2026-12-25 | `\italic` | In a face without an italic (Hebrew, Indian scripts, Chinese, Japanese) the letters stay upright, without a warning, while small capitals that a face lacks are warned of | to report |
| 2026-12-25 | Cyrillic | The language does not reach the font, so its Serbian and Macedonian forms (`locl`) are not used: `\usehyphenation{sh-cyrl}\typeface{gentium}\italic{бгдпт}` is as in Russian. EB Garamond has none | to report |
| 2026-12-25 | numbers | There is no form beside `\arabic` and `\roman` for Arabic-Indic, Devanagari or other native figures, for the numbers of pages, lists and notes | to report |
