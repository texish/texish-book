#!/bin/zsh
# take.zsh: make the USFM files of this chapter from those of the publisher, eBible.org.
#
#     chapters/scripture/take.zsh
#
# They are the World English Bible, letter for letter: the whole of the Psalms, of Luke and of Mark. What is changed is
# the marking: the word lists' \w markers with their Strong's numbers are taken out, for they print nothing, and a verse
# is folded at 62 characters, since the end of a line is a space in USFM. Chapter 15 of luke.usfm has three headings that
# the translation does not have. The script compares the words of each file with the publisher's before it is content.
set -e
here=${0:A:h}
work=$(mktemp -d)
trap 'rm -rf $work' EXIT
cd $work
curl -sSfO https://ebible.org/Scriptures/engwebp_usfm.zip
unzip -q engwebp_usfm.zip

# taken <file>: the publisher's file without \w and without spaces at the ends of its lines.
taken() { tr -d '\r' < $1 | perl -CSD -0pe 's/\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*/$1/g; s/ +$//mg' }
folded() { perl -CSD -MText::Wrap -ne 'BEGIN { $Text::Wrap::columns = 63; $Text::Wrap::huge = "overflow"; $Text::Wrap::unexpand = 0 } chomp; print length($_) ? wrap("", "", $_) . "\n" : "\n"' }
# words: the text alone, for the comparison.
words() { perl -CSD -0pe 's/\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*/$1/g; s/\\s1 [^\n]*\n//g; s/\s+/ /g' }

taken 20-PSA*.usfm | folded > $here/psalms.usfm
taken 71-MRK*.usfm | folded > $here/mark.usfm
taken 72-LUK*.usfm | folded | perl -0pe '
  s/\n/\n\\rem The headings of chapter 15 are not in the translation.\n/;
  s/(\\c 15\n.*?)\\p\n(?=\\v 3 )/$1\\s1 The Lost Sheep\n\\p\n/s;
  s/(\\c 15\n.*?)\\p\n(?=\\v 8 )/$1\\s1 The Lost Coin\n\\p\n/s;
  s/(\\c 15\n.*?)\\p\n(?=\\v 11 )/$1\\s1 The Lost Son\n\\p\n/s' > $here/luke.usfm
# The first verse of Psalm 23 as the publisher has it, with the \w markers, folded too.
tr -d '\r' < 20-PSA*.usfm | sed 's/ *$//' | awk '$0 == "\\c 23" { on = 1 } on' | sed -n '4,5p' | folded > $here/raw.usfm

for pair in psalms:20-PSA mark:71-MRK luke:72-LUK; do
  cmp <(grep -v '^\\rem ' $here/${pair%:*}.usfm | words) <(tr -d '\r' < ${pair#*:}*.usfm | words)
done
echo "the words are the publisher's"
