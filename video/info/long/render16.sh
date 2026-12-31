#!/bin/bash
# 롱폼 렌더: render16.sh <작업폴더> <tools폴더> <출력.mp4(절대 경로)>
W=$1; T=$2; O=$3
TOT=$(python3 -c "import json;print(json.load(open('$W/cues.json'))['total'])")
N=$(python3 -c "import math;print(math.ceil($TOT*30))"); Q=$(( (N+3)/4 ))
rm -rf $W/frames; mkdir -p $W/frames
cd $T && for i in 0 1 2 3; do a=$((i*Q)); b=$(( (i+1)*Q )); [ $b -gt $N ] && b=$N; node /home/user/claude/video/info/long/render16.js $W/proj/index.html $W/frames 30 $a $b > $W/r$i.log 2>&1 & done; wait
cd /home/user/claude && python3 video/info/finish.py $W $O
