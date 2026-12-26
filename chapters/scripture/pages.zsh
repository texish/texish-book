#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures of their pages that the chapter shows,
# and what texish says of two of them.
# Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/scripture/pages.zsh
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
# page <name> <number> <picture>: one of its pages, in colors.
page() { pdftoppm -png -r 300 -singlefile -f $2 -l $2 $work/$1.pdf $3 }
# top <name> <number> <picture> <height>: the upper part of one, <height> in hundredths of an inch.
top() { pdftoppm -png -r 300 -singlefile -f $2 -l $2 -x 0 -y 0 -W 1275 -H $(($4 * 3)) $work/$1.pdf $3 }

made psalm
top psalm 1 psalm 420
made plain
page plain 1 plain
made look
page look 1 look-luke
page look 5 look-psalm
made columns
page columns 1 columns
made dummy
page dummy 1 dummy-front
page dummy 2 dummy-back
made luke
page luke 1 luke-front
page luke 2 luke-back
made mark
# An opening of Mark, cut from the sheets: page n of a booklet is on side n of the sheets, the even ones at the left.
half() { pdftoppm -png -r 300 -singlefile -f $2 -l $2 -x $(($2 % 2 * 1650)) -y 0 -W 1650 -H 2550 $work/$1.pdf $3 }
for n in 4 5; do half mark $n mark-$n; done
echo "sides of mark: $(pdfinfo $work/mark.pdf | grep Pages)"

# said <name>: what texish says of a file in the current directory, folded as a terminal would fold it.
said() {
  { print -r -- "$ texish $1.texish"; $engine $1.texish 2>&1 } | fold -s -w 62 | sed 's/ *$//' > $here/$1.out
  rm -f $1.pdf
}
# A file with two faults, and Mark with a leading that makes it a page too long.
said jonah
sed 's/13[.]25pt/13.5pt/' mark.texish > $work/mark.texish
cp mark.usfm $work
cd $work
said mark
