#!/bin/zsh
# pages.zsh: set the invented book in sundials/ and take the pictures of its pages that the chapter shows, and
# what texish says of its labels. The covers
# are pages of one sheet, and come from tools/pages.zsh:
#
#     chapters/front-to-back/pages.zsh
#     tools/pages.zsh front-to-back cover-1 cover-2 cover-3
#
# Run both again when a source changes, or what the engine makes of it.
set -e
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT

# pages <source> <picture> <page>=<name>…: the pages numbered so from the first of the file, blank ones counted.
pages() {
  local source=$1 page
  shift
  said=$($engine $source.texish -t png -r 400 -o $work/page.png 2>&1)
  [[ "$said" != *Warning:* ]] || { print -r -- "$said"; exit 1 }
  # A file of one page has no number in its name.
  [[ ! -f $work/page.png ]] || mv $work/page.png $work/page_1.png
  for page in $@; do mv $work/page_${page%%=*}.png $here/${page#*=}.png; done
  rm -f $work/*.png(N)
}
cd $here
pages styled 1=styled
cd sundials
{ print -r -- '$ texish sundials.texish --write-labels labels.texish'
  $engine sundials.texish --write-labels labels.texish 2>&1 } > $here/labels.out
rm sundials.pdf
pages sundials 1=half-title 3=title 4=copyright 7=contents 9=preface 11=part 13=chapter 15=epigraph 19=lines 25=solutions
pages cover 1=cover
