#!/bin/zsh
# cover.zsh: set the cover of the book as one sheet for the printer, back, spine and front, as cover.pdf.
#
#     tools/render.zsh && tools/cover.zsh     without marks, as print services want it
#     tools/cover.zsh marks                   with marks where it is cut and folded
#
# The spine is as thick as the pages of main.pdf make it, without the two covers in that file, so the book is set first.
# It needs pdfinfo, of poppler.
here=${0:A:h:h}
marks=off
case $1 in
  "") ;;
  marks) marks=on ;;
  *) echo "usage: tools/cover.zsh [marks]"; exit 1 ;;
esac
engine=$here/.engine/bin/texish
[[ -x $engine ]] || { echo "no engine: run tools/engine.zsh first"; exit 1 }
[[ -f $here/main.pdf ]] || { echo "no main.pdf: run tools/render.zsh first"; exit 1 }
cd $here
pages=$(( $(pdfinfo main.pdf | awk '/^Pages:/ { print $2 }') - 2 ))
said=$(print -r -- "\\set bookpages {$pages}
\\def sheetmarks {$marks}
\\include{covers/sheet.texish}" | $engine -o cover.pdf 2>&1)
result=$?
print -r -- "$said"
[[ $result == 0 ]] || exit $result
[[ "$said" != *Warning:* ]] || exit 1
echo "a spine for $pages pages, marks $marks"
