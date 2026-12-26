#!/bin/zsh
# run.zsh: set the two files of this chapter that have a line gone wrong, and keep what texish says of them.
# Run it again when one of the files or the engine changes. A message too long for the page is folded at a space.
#
#     chapters/paragraphs/run.zsh
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cp $here/*.texish $work
cd $work
for file in storm logbook; do
  { print -r -- "\$ texish $file.texish"; $engine $file.texish 2>&1 } | fold -s -w 62 | sed 's/ *$//' > $here/$file.out
done
