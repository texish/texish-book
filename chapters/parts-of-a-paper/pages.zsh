#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures of their pages that the chapter shows.
# Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/parts-of-a-paper/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT

# part <name> <left> <top> <width> <height>: a part of the first page, in hundredths of an inch.
part() {
  $engine -o $work/$1.pdf $here/$1.texish
  pdftoppm -gray -png -r 300 -singlefile -x $(($2 * 3)) -y $(($3 * 3)) -W $(($4 * 3)) -H $(($5 * 3)) $work/$1.pdf $here/$1
}
part sections 90 95 670 325
part contents 90 95 670 350
part margin 90 88 740 72

cd $here
$engine -p 6x9 -o $work/late-tide.pdf late-tide.texish
for page in 1 2; do
  pdftoppm -gray -png -r 300 -singlefile -f $page -l $page $work/late-tide.pdf late-tide-$page
done

# said <file> <command>…: what a command prints, under the command itself. It is run in a copy of this folder, so that
# the PDF is not left here.
cp -R $here/ $work/copy
said() {
  local file=$1
  shift
  { print -r -- "\$ $*"; (cd $work/copy && $engine ${@:2} 2>&1) || true } > $here/$file.out
}
said part texish north-coast.texish
said late-tide texish -p 6x9 late-tide.texish
