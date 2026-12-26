#!/bin/zsh
# pages.zsh: take the picture of the file of this chapter that is shown as a page, and keep what texish says of the letter
# that names no face for its Hebrew. Run it again when a file or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/many-scripts/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT

$engine -p 6x9 -o $work/declaration.pdf $here/declaration.texish
pdftoppm -gray -png -r 300 -singlefile $work/declaration.pdf $here/declaration

# The warning, under the command itself, folded to the width of a listing.
cd $here
said=$($engine -o $work/friend.pdf friend.texish 2>&1 | sed '/^wrote /d;/^$/d')
print -r -- "\$ texish friend.texish"$'\n'"$said" | fold -s -w 62 | sed 's/ *$//' > friend.out
