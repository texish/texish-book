#!/bin/zsh
# take.zsh: make the USFM files of this chapter from those of the publisher, eBible.org.
#
#     chapters/scripture/take.zsh
#
# They are the World English Bible, letter for letter. What is changed is the marking: the word lists' \w markers with
# their Strong's numbers are taken out, for they print nothing, and a verse is folded at 62 characters, since the end of
# a line is a space in USFM. luke15.usfm has three headings that the translation does not have. The script compares the
# words of each file with the publisher's before it is content.
set -e
here=${0:A:h}
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $work
curl -sSfO https://ebible.org/Scriptures/engwebp_usfm.zip
unzip -q engwebp_usfm.zip

# taken <file>: the publisher's file without \w and without spaces at the ends of its lines.
taken() { tr -d '\r' < $1 | perl -CSD -0pe 's/\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*/$1/g; s/ +$//mg' }
# chapter <number>: that chapter of what is read.
chapter() { awk -v "from=\\\\c $1" -v "to=\\\\c $(($1 + 1))" '$0 == from { on = 1 } $0 == to { on = 0 } on' }
folded() { perl -CSD -MText::Wrap -ne 'BEGIN { $Text::Wrap::columns = 63; $Text::Wrap::huge = "overflow"; $Text::Wrap::unexpand = 0 } chomp; print length($_) ? wrap("", "", $_) . "\n" : "\n"' }
# words: the text alone, for the comparison.
words() { perl -CSD -0pe 's/\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*/$1/g; s/\\s1 [^\n]*\n//g; s/\s+/ /g' }

{
  print -r -- '\id PSA World English Bible, Psalm 23'
  print -r -- '\h Psalm 23'
  taken 20-PSA*.usfm | chapter 23 | folded
} > $here/psalm23.usfm
{
  print -r -- '\id LUK World English Bible, chapter 15, with headings added'
  print -r -- '\h Luke 15'
  taken 72-LUK*.usfm | chapter 15 | folded | perl -0pe '
    s/\\p\n(?=\\v 3 )/\\s1 The Lost Sheep\n\\p\n/;
    s/\\p\n(?=\\v 8 )/\\s1 The Lost Coin\n\\p\n/;
    s/\\p\n(?=\\v 11 )/\\s1 The Lost Son\n\\p\n/'
} > $here/luke15.usfm
taken 71-MRK*.usfm | folded > $here/mark.usfm
# The first verse of the psalm as the publisher has it, with the \w markers, folded too.
tr -d '\r' < 20-PSA*.usfm | sed 's/ *$//' | chapter 23 | sed -n '4,5p' | folded > $here/raw.usfm

cmp <(tail -n +3 $here/psalm23.usfm | words) <(tr -d '\r' < 20-PSA*.usfm | sed 's/ *$//' | chapter 23 | words)
cmp <(tail -n +3 $here/luke15.usfm | words) <(tr -d '\r' < 72-LUK*.usfm | sed 's/ *$//' | chapter 15 | words)
cmp <(words < $here/mark.usfm) <(tr -d '\r' < 71-MRK*.usfm | words)
echo "the words are the publisher's"
