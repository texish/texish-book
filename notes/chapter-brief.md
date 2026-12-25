# Writing a Chapter

What whoever writes a chapter works by. Chapter 1, `chapters/first-document.texish`, is the model for voice and pace: read it whole before you begin, and the outline for what comes before and after your chapter.

## The reader

Someone who writes and wants good pages. They know how to use an editor and a terminal, and have read the chapters before this one, and nothing else. No TeX or LaTeX is assumed or mentioned (Appendix D is for that), and no programming before Part III.

## The writing

- Teach from examples. Say what a thing is for, show it, then say what to notice. A chapter is read from start to end and is no list of commands; those are in Appendix B.
- Give the reader the judgment as well as the command: when to use it, when not, what a typographer would do.
- Plain sentences, American spelling, "you" for the reader. No jokes that need explaining, no praise of texish, no "simply", "just" or "powerful", no comparison with other programs. Dashes and "not this but that" sparingly.
- The examples are about something: letters, tides, gardens, recipes, history. No "foo", no lorem ipsum, no example about typesetting where another would do. Any fact stated in one is true.
- Explain a word of the trade (leading, kern, measure) where it first appears, in italics, in the same sentence.
- About 3,000 to 5,000 words, in five to nine sections. Open with what the chapter is for; end where the next one begins, as Chapter 1 does. Do not summarize for the sake of it.

## The facts

- Everything said about texish is checked by running it. The old guide (`../../texish-old/docs/content`) is raw material that describes another engine: take its subjects, not its sentences. What is so now is in `../texish/docs/{design,decisions,styling}.md`, the packages, and what the engine does.
- An example is an `example` environment, so that its source and its result cannot differ. What cannot be shown so (a whole file, an error, a page) is run, and its file is kept in `chapters/<chapter>/`. No output is typed by hand.
- Prefer the way that will stay: `\set name {value}`, `\def …style {…}`. Avoid `\calc`, `\if` with prefix conditions and anything of Part III; their forms are changing.
- What texish gets wrong, or makes awkward, is written in the report and in `notes/findings.md` with the shortest input, and never worked around in the text. Friction counts: if a thing is hard to explain, say so.

## The page

- The text is EB Garamond, 11.5 on 14.5 points, in lines 5.2 inches wide. A line of a listing or of output has room for about 62 characters: break the source where a person would, and fold what a program prints.
- The outer margin is wide. A margin note may stand there where it helps, seldom.
- Two or three examples to a page are enough. An example is kept whole, so a long one leaves a gap at the foot of the page before it: prefer short ones.

## The work

1. A worktree `~/dev/texish/texish-book-<slug>` on a branch `<slug>`; link `.engine` in it to the one in `~/dev/texish/texish-book`. Add the chapter's `\include` to `main.texish` in its place.
2. Draft; `tools/render.zsh <slug>` until there is no error and no warning; then look at every page as an image and mend what is ugly or unclear.
3. Decisions about the text go in `notes/decisions.md`, one row each.
4. Commit and push the branch. The director has it proofread cold by someone else, and lands it.

The report, at most 20 lines: the sections, words and pages; findings; what you were unsure of; what the chapters after it may now take as known.
