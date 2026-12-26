#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures of their pages that the chapter shows.
# Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/the-page/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $here

# made <name>: the file as a PDF. A warning stops the script.
made() {
  local said=$($engine -o $work/$1.pdf $1.texish 2>&1)
  print -r -- "$1: $said"
  [[ -f $work/$1.pdf && "$said" != *Warning:* ]]
}
# whole <name>: its only sheet.
whole() {
  made $1
  pdftoppm -gray -png -r 300 -singlefile $work/$1.pdf $1
}
# tops <name> <width> <height>: the upper parts of its first two pages, in hundredths of an inch, as <name>-1 and -2.
tops() {
  made $1
  for page in 1 2; do
    pdftoppm -gray -png -r 300 -singlefile -f $page -l $page -x 0 -y 0 -W $(($2 * 3)) -H $(($3 * 3)) $work/$1.pdf $1-$page
  done
}
tops measure 850 330
whole spread
tops heads 550 182
whole newsletter
whole runt
whole mended
made parts
pdftoppm -png -r 600 -singlefile $work/parts.pdf parts
whole sideways
# The sheet of a page with a bleed, the page as it is cut, and one without a bleed, cut 4.5 points off to the right and
# down. The sheet of the last has 24 points of paper around the page. In colors.
made edge
pdftoppm -png -r 300 -singlefile $work/edge.pdf edge-sheet
$engine -t png -r 300 -o edge-cut.png edge.texish
sed 's/bleed:0.125in //' edge.texish > edge-none.texish
trap 'rm -rf $work $here/edge-none.texish' EXIT
made edge-none
pdftoppm -png -r 300 -singlefile -x 119 -y 119 -W 1650 -H 2550 $work/edge-none.pdf edge-off
