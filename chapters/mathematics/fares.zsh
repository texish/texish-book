#!/bin/zsh
# fares.zsh: keep what texish says of a formula that a blank line cuts short, folded to the width of the page. Run it
# again when the engine changes.
here=${0:A:h}
engine=${here:h:h}/.engine/bin/texish
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cp $here/fares.texish $work
cd $work
said=$($engine fares.texish 2>&1 | fold -s -w 62 | sed 's/ *$//')
print -r -- $'$ texish fares.texish\n'"$said" > $here/fares.out
