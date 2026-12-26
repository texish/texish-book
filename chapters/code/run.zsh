#!/bin/zsh
# run.zsh: run the programs of the chapter and keep what they print, for \verbatimfile.
# A session is a file of commands: each is printed after a "$ ", and then what it prints.
cd ${0:A:h}
scratch=$(mktemp -d)
trap 'rm -r $scratch' EXIT
session() {
  local line
  for line in "${@:2}"; do
    print -r -- "\$ $line"
    PATH=$scratch:$PATH TMP=$scratch zsh -c "$line" 2>&1 | sed 's/ *$//'
  done > $1.out
}
cc -Wall -Wextra -o $scratch/leap leap.c rule.c || exit 1
cp all.sh large.sh leap.c rule.c moons.sql moon.py sizes.awk moons.txt $scratch
here=$PWD
cd $scratch
session $here/moon "python3 moon.py 1912-04-14 1944-06-06"
session $here/calendar "cal 9 1752"
session $here/leap "cc -o leap leap.c rule.c" "./leap 1900 1996 2000 2100"
# The chapter shows these two and not what they print, so they only have to work.
sqlite3 moons.db < moons.sql > /dev/null || exit 1
sh large.sh > /dev/null || exit 1
# The script that the chapter shows, run as it is. What it writes for the moons is the listing in the chapter.
sh -e all.sh || exit 1
cp sizes.out $here/sizes.out
session $here/rule "cat -n rule.c"
session $here/all "cat all.sh"
session $here/fault "python3 moon.py 1912-04-31 2>&1 | tail -n 1"
# What texish says of a line that is too long, cut to the width that the page has.
cp $here/long.texish .
ln -s $here/../../.engine/bin/texish texish
session $here/long "texish long.texish 2>&1 | grep Warning | fold -s -w 66"
