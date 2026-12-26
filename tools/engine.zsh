#!/bin/zsh
# engine.zsh: build the typesetting engine that sets this book, from the checkout beside it.
#
#     tools/engine.zsh [<texish checkout>] [<font tree>]
#
# The checkout is ../texish unless one is named. The fonts are not in that repository yet; they are taken from
# ../../texish-old/fonts unless another tree is named. The program goes to .engine/bin, with links to what it reads
# beside it in .engine/share/texish, so a change to a package is seen without building again.
set -e
here=${0:A:h:h}
source=$here/../texish
fonts=$here/../../texish-old/fonts
[[ -z $1 ]] || source=$1
[[ -z $2 ]] || fonts=$2
source=${source:A}
fonts=${fonts:A}
[[ -f $source/avin.hocon ]] || { echo "no texish checkout at $source"; exit 1 }
[[ -d $fonts ]] || { echo "no fonts at $fonts"; exit 1 }
mkdir -p $here/.engine/bin $here/.engine/share/texish
for part in packages hyphenation grammars words; do ln -sfn $source/$part $here/.engine/share/texish/$part; done
ln -sfn $fonts $here/.engine/share/texish/fonts
cd $source
avin build . -o $here/.engine/bin/texish -O2
echo "built from $(git -C $source rev-parse --short HEAD)"
