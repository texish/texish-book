#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures of their pages that the chapter shows.
# Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/finding-things/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $here

# part <name> <paper> <page> <left> <top> <width> <height>: a part of a page, in hundredths of an inch. The paper is -
# where the file names its own. The colors are kept, since the text speaks of links.
part() {
  local paper=()
  [[ $2 == - ]] || paper=(-p $2)
  local said=$($engine $paper -o $work/$1.pdf $1.texish 2>&1)
  print -r -- "$said"
  [[ "$said" != *Warning:* ]] || exit 1
  pdftoppm -png -r 300 -singlefile -f $3 -l $3 -x $(($4 * 3)) -y $(($5 * 3)) -W $(($6 * 3)) -H $(($7 * 3)) $work/$1.pdf ${8:-$1}
}
part numbers 6x9 1 90 90 420 303
part notes 6x4 1 90 90 420 225
part words 6x9 1 90 90 420 178
part ploughmen - 5 90 72 420 370 index
