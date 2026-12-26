#!/bin/zsh
# pages.zsh: set the files of this chapter, take the picture of the page that the chapter shows, and keep what texish
# prints. Run it again when one of the files or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/first-document/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT

# The top of the page of tides.texish: left, top, width and height in hundredths of an inch.
part=(90 105 420 340)
$engine -p 6x9 -o $work/tides.pdf $here/tides.texish
pdftoppm -gray -png -r 300 -singlefile -x $(($part[1] * 3)) -y $(($part[2] * 3)) -W $(($part[3] * 3)) -H $(($part[4] * 3)) $work/tides.pdf $here/tides

# said <file> <folder> <command>…: what a command prints in a folder, under the command itself. It is run in a copy of
# this folder, so that the PDF is not left here. An empty line at the end is left out.
cp -R $here/ $work/copy
said() {
  local file=$1 folder=$2
  shift 2
  local text=$(cd $work/copy/$folder && $engine ${@:2} 2>&1 || true)
  print -r -- "\$ $*"$'\n'"$text" > $here/$file.out
}
said letter . texish letter.texish
said misspelled misspelled texish letter.texish
