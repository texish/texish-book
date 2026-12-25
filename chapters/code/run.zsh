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
cc -Wall -Wextra -o $scratch/leap leap.c
cp large.sh leap.c moons.sql moon.py sizes.awk moons.txt $scratch
here=$PWD
cd $scratch
session $here/moon "python3 moon.py 1912-04-14 1944-06-06"
session $here/calendar "cal 9 1752"
session $here/leap "cc -o leap leap.c" "./leap 1900 1996 2000 2100"
session $here/moons "sqlite3 -box < moons.sql"
sqlite3 moons.db < moons.sql > /dev/null
session $here/large "sh large.sh"
awk -f sizes.awk moons.txt > $here/sizes.out
session $here/fault "python3 moon.py 1912-04-31 2>&1 | tail -n 1"
# What texish says of a line that is too long, folded as the page needs it.
cp $here/long.texish .
$here/../../.engine/bin/texish long.texish 2>&1 | grep Warning | fold -s -w 62 | sed 's/ *$//' > $here/long.out
