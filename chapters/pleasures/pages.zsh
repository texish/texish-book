#!/bin/zsh
# pages.zsh: set the yearbook, take the pictures of its two sheets, and keep what texish prints for a mistyped number,
# for a move that cannot be and for a bar that is too long. Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/pleasures/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $here

said=$($engine -o $work/yearbook.pdf yearbook.texish 2>&1)
print -r -- "$said"
[[ "$said" != *Warning:* ]] || exit 1
pdftoppm -png -r 300 $work/yearbook.pdf $work/sheet
mv $work/sheet-1.png outside.png
mv $work/sheet-2.png inside.png

# kept <name>: what texish says of a file with a mistake in it, folded as a terminal would fold it, without its last line
# where that tells of the PDF.
kept() {
  $engine -o $work/$1.pdf $1.texish 2>&1 | grep -v '^wrote ' | fold -s -w 62 > $1.out || true
}
kept number
kept move
kept bar
