#!/bin/zsh
# pages.zsh: set the files of this chapter, take the pictures of their pages that the chapter shows, and keep what texish
# prints. Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/type/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $here

# part <name> <left> <top> <width> <height>: a part of the first page, in hundredths of an inch. The colors are kept,
# since the text speaks of them.
part() {
  local said=$($engine -p 6x9 -o $work/$1.pdf $1.texish 2>&1)
  print -r -- "$said"
  [[ "$said" != *Warning:* ]] || exit 1
  pdftoppm -png -r 300 -singlefile -x $(($2 * 3)) -y $(($3 * 3)) -W $(($4 * 3)) -H $(($5 * 3)) $work/$1.pdf $1
}
part own 90 88 420 78
part plain 90 108 420 166
part styled 90 108 420 166
part layout 90 108 420 176
part themed 90 108 420 178

# What the misnamed face gives, under the command itself, folded to the width of a listing.
said=$($engine -o $work/notice.pdf notice.texish 2>&1 || true)
print -r -- "\$ texish notice.texish"$'\n'"$said" | fold -s -w 62 > notice.out
