#!/bin/zsh
# pages.zsh: set the small pages that a chapter shows as pictures, each from its own source.
#
#     tools/pages.zsh type styled layout     chapters/type/styled.png and chapters/type/layout.png
#
# Run it again when the source of one changes, or what the engine makes of it.
here=${0:A:h:h}
engine=$here/.engine/bin/texish
[[ -x $engine ]] || { echo "no engine: run tools/engine.zsh first"; exit 1 }
[[ -n $2 ]] || { echo "usage: tools/pages.zsh <chapter> <page>…"; exit 1 }
cd $here/chapters/$1 || exit 1
shift
for page in $@; do
  said=$($engine $page.texish -t png -r 600 -o $page.png 2>&1)
  result=$?
  print -r -- "$said"
  [[ $result == 0 && "$said" != *Warning:* ]] || exit 1
  [[ -f $page.png ]] || { echo "$page.texish makes more than one page"; exit 1 }
done
