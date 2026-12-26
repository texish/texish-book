#!/bin/zsh
# pages.zsh: set the files of this chapter and take the pictures that the chapter shows, which are in images/.
# Run it again when one of the files or the engine changes.
#
#     chapters/tables-and-figures/pages.zsh
set -e
here=${0:A:h}
root=${here:h:h}
engine=$root/.engine/bin/texish

# picture <name> <dots to the inch>: every page of the file as a PNG. A warning stops the script.
picture() {
  local said=$($engine $here/$1.texish -t png -r $2 -o $root/images/$1.png 2>&1)
  print -r -- "$1: $said"
  [[ "$said" == *wrote* && "$said" != *Warning:* ]]
}
# The curve comes first, since the pages show it.
picture tide-curve 600
picture floats 300
picture moons 300
