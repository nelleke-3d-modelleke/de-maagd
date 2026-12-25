#!/bin/bash
# alle vaste beelden naar renders/, drie tegelijk
cd "$(dirname "$0")"; printf '%s\n' "grote_markt 95,42 .2 1300x1650" "steeg 78,55 .5 1250x1500" "voorgevel 95,42 0 1300x1650" "toren 95,38 -.1 1200x1500" "ingang 78,56 .7 1500x1200" "spits 95,38 -.15 1200x1300" "lucht_markt 120,42 -.1 1600x1200" "zijgevel 150,40 0 1600x1150" "lucht_achter 215,48 .1 1600x1200" "koor 235,50 .35 1300x1300" "boven 150,45 -.1 1200x1500" "grote_markt 0,0 1.3 1300x1650 --nacht --uit ../renders/grote_markt_avond.png" "steeg 0,0 1.2 1250x1500 --nacht --uit ../renders/steeg_avond.png" |
xargs -P 3 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} $4 $5 $6 >/dev/null 2>&1 && echo $0 $6'
