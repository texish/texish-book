# Findings

Faults and gaps in texish met while writing the book. They are reported to the texish session and fixed there, never worked around here. A row goes when its fix is on the engine's `dev`.

| Date | Where | Finding | State |
|---|---|---|---|
| 2026-12-25 | Ch. 5 | A formula in the line is never divided, not even after a relation or a plus: `\begin{minipage}{2in}Compute $1+2+3+4+5+6+7+8+9+10+11+12+13+14 = 105$ now.\end{minipage}` runs over the measure, and in a paragraph the line before is pulled wide apart. Section 5.1 says so and must change with it | open, a gap |
| 2026-12-25 | Ch. 5 | `\autoref` to a formula prints the word and number of something else, without a warning: `\section{A} \begin{equation}\label{x}a=b\end{equation} \autoref{x}` prints "Section 1", in a book "Chapter 1". `equation`, `align` and `gather` do not set `currentlabeltype` | open |
| 2026-12-25 | Ch. 5 | `\underbrace`, `\overbrace` and `\widehat` stop growing: `$$\underbrace{1+2+3+4+5+6}_{x}$$` has a brace under the middle only (one as wide as `1+2` is right), `$\widehat{ABCDEFG}$` a hat over the middle. The chapter leaves them out | open |
| 2026-12-25 | Ch. 5 | In `align`, `split` and the like, a plus or minus straight after `&` is taken for a sign and has no space: `\begin{align*} a &= b \\ & + c \end{align*}`. amsmath spaces it. The chapter teaches `{} + c` | open |
| 2026-12-25 | Ch. 5 | Equations are numbered through a whole book, and `\counterwithin{equation}{chapter}` does not make them print 5.1; it takes `\def theequation {…}` | open |
| 2026-12-25 | Ch. 5 | A proof that ends in a display has its box on an empty line below, unless one writes `\tag*{\qed}`: hard to explain. The box could go beside the display by itself, or have a command such as `\qedhere` | open, a wish |
| 2026-12-25 | Ch. 5 | A Greek letter typed as a character is upright and by name italic: `$α$` against `$\alpha$`. A Latin letter typed is italic. Then `\mathbf{\alpha}` is not bold | open |
| 2026-12-25 | Ch. 5 | Rows of a matrix with subscripts nearly touch, and stick out of the brackets: `$$\begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}$$` | open |
| 2026-12-25 | Ch. 5 | A blank line in a formula is no error, so a forgotten dollar sign can take in whole paragraphs, up to the next one: `Costs $5 and` (blank line) `more, or $6.` | open |
| 2026-12-25 | Ch. 5 | Unknown: `\middle`, `\not`, `\stackrel`, `\intertext`. `\begin{aligned}[t]` prints `[t]` | open, gaps |
| 2026-12-25 | Ch. 5 | `\verb` in a `tabular` is an error, so a table of commands needs `\mono{\chr{92}…}`; and `@{…}` in the list of columns is unknown | open |
