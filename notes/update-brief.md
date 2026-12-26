# Updating a chapter after an engine landing (12-26, dev e29c796)

- Work only in your worktree and its branch. First `git merge main` into it (never the other way), so that you have the chapters landed since. Do not land. Never spawn agents.
- Read notes/chapter-brief.md and ../AGENT-BRIEF.md's section on running jobs. `tools/render.zsh <chapter>` sets one chapter, `tools/render.zsh` the book; both are quick and use `.engine`, which already has what landed. Do not build an engine.
- Go through the whole chapter with the new engine: every workaround that is no longer needed goes, every new thing a reader needs is said and shown, and every statement still has to be true. Check each by running it. Grep notes/findings.md for what the chapter was waiting for, and take out what is mended.
- Expressions landed: numbers and lengths are written `{n + 1}`, conditions `{n > 2 and n < 5}`, `\the{n * 2}`; see ../texish/docs/expressions-guide.md ("Now | Becomes"). Use the new forms in everything the reader sees; no `\calc` and no prefix comparison.
- A chain of equals signs that breaks over a line goes in display. Table rows stand at even distances. American usage. No other program is compared. Listings at most 62 characters wide. No spacing workarounds: a fault in the look is a fault of the engine or a package; note it in notes/findings.md with the shortest input, and report it.
- Read every page of the chapter as an image at a size where you can read the text, and say so. Set the whole book: no warning.
- Commit and push at good points, no attribution lines. If your context passes about 150k tokens, stop at a clean point and hand over.
- Report in at most 12 lines: READY or not, sha, pages, what changed, faults found (shortest input each), what is open.
