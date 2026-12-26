#!/bin/zsh
# render.zsh: set the book, or one chapter of it, and fail on any warning.
#
#     tools/render.zsh                    main.pdf
#     tools/render.zsh first-document     that chapter alone, as chapter-first-document.pdf
#
# A chapter alone lacks the labels of the others, so a warning that there is no such label does not count there.
here=${0:A:h:h}
engine=$here/.engine/bin/texish
[[ -x $engine ]] || { echo "no engine: run tools/engine.zsh first"; exit 1 }
cd $here
if [[ -n $1 ]]; then
  [[ -f chapters/$1.texish ]] || { echo "no chapter $1"; exit 1 }
  text="\\include{preamble.texish}
\\mainmatter
\\include{chapters/$1.texish}"
  said=$(print -r -- "$text" | $engine -o chapter-$1.pdf 2>&1)
else
  said=$($engine main.texish -o main.pdf 2>&1)
fi
result=$?
print -r -- "$said"
[[ $result == 0 ]] || exit $result
[[ -z $1 ]] || said=$(print -r -- "$said" | grep -v 'Warning: .*: there is no label ')
[[ "$said" != *Warning:* ]] || exit 1
