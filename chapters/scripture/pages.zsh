#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures of their pages that the chapter shows.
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
page columns 2 columns
made dummy
page dummy 1 dummy-front
page dummy 2 dummy-back
made luke
page luke 1 luke-front
page luke 2 luke-back
made mark
page mark 2 mark-cover
# An opening of Mark: two pages of the file without \arrange, side by side.
sed '/^\\arrange/d' mark.texish > mark-pages.texish
trap 'rm -rf $work $here/mark-pages.texish' EXIT
made mark-pages
for n in 6 7; do page mark-pages $n mark-$n; done
echo "sheets of mark: $(pdfinfo $work/mark.pdf | grep Pages), pages: $(pdfinfo $work/mark-pages.pdf | grep Pages)"
