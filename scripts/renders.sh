#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "grote_markt 80,52 .3 1300x1650" "steeg 78,55 .5 1250x1500" "voorgevel 82,48 0 1300x1650" "toren 85,42 -.1 1200x1500" "ingang 78,56 .7 1500x1200" "spits 95,38 -.15 1200x1300" "lucht_markt 120,42 -.1 1600x1200" "zijgevel 150,40 0 1600x1150" "lucht_achter 215,48 .1 1600x1200" "koor 235,50 .35 1300x1300" "boven 150,45 -.1 1200x1500" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
