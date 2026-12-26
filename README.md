# The Texish Book

A book on writing and typesetting with [texish](https://github.com/texish/texish), a typesetting engine in the tradition of TeX with a macro language of its own. It starts with a first page and ends with packages you write yourself. It is set with texish.

**This is a draft**: twelve chapters of the plan are written. The engine it needs has not been released yet, so the book is set with one built from its `dev` branch, and some of what the book describes may still change.

| | |
|---|---|
| `main.texish` | the whole book |
| `preamble.texish` | its design, and the environment `example`, which lists a piece of texish and sets it |
| `chapters/` | a file for each chapter; what a chapter shows from outside is in a directory of its name |
| `notes/outline.md` | the plan |
| `notes/decisions.md` | what has been decided, and why |
| `notes/findings.md` | faults and gaps in texish met while writing |

## Setting it

With checkouts of `texish` beside this one, and [avin](https://github.com/avin-lang/avin) installed:

```sh
tools/engine.zsh                   # builds the engine; see its head for where the fonts come from
tools/render.zsh                   # main.pdf
tools/render.zsh first-document    # one chapter
tools/cover.zsh                    # cover.pdf, one sheet for the printer, after main.pdf
```

A warning from the engine makes `render.zsh` fail.

Copyright © 2026 Edward A. Maxedon, Sr. No licence has been chosen yet, so all rights are reserved.
