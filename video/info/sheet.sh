#!/bin/bash
# 장면마다 80% 시점 찍어 한 장으로: sheet.sh <작업폴더> <tools폴더>
W=$1; T=$2; mkdir -p $W/snap; rm -f $W/snap/c_*.png
TS=$(python3 -c "import json;c=json.load(open('$W/cues.json'))['cue'];print(' '.join(str(round(v[0]+v[1]*0.85,1)) for v in c.values()))")
(cd $T && node /home/user/claude/video/info/snap.js $W/proj/index.html $W/snap/c $TS >/dev/null 2>&1)
cd $W/snap && ls c_*.png | sort -t_ -k2 -g > l.txt && n=$(wc -l < l.txt)
ffmpeg -v error -y $(for f in $(cat l.txt); do echo -i $f; done) -filter_complex "$(k=0; for f in $(cat l.txt); do echo -n "[$k]scale=270:480[v$k];"; k=$((k+1)); done; for i in $(seq 0 $((n-1))); do echo -n "[v$i]"; done; echo "xstack=inputs=$n:layout=$(python3 -c "print('|'.join(f'{(i%7)*270}_{(i//7)*480}' for i in range($n)))"):fill=black")" $W/sheet.png
