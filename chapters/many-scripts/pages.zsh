#!/bin/zsh
# pages.zsh: set the file of this chapter that is shown as a page, and take the picture of it.
# Run it again when the file or the engine changes. It needs pdftoppm, of poppler.
#
#     chapters/many-scripts/pages.zsh
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT

$engine -p 6x9 -o $work/declaration.pdf $here/declaration.texish
pdftoppm -gray -png -r 300 -singlefile $work/declaration.pdf $here/declaration
