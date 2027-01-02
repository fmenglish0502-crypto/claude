#!/bin/bash
# 롱폼 장면마다 한 장씩 찍어 모아 보기: sheet16.sh <작업폴더> <tools폴더>
W=$1; T=$2; mkdir -p $W/snap; rm -f $W/snap/c_*.png
TS=$(python3 -c "import json;print(' '.join(str(v) for v in json.load(open('$W/cues.json'))['snaps']))")
(cd $T && node /home/user/claude/video/info/long/snap16.js $W/proj/index.html $W/snap/c $TS > $W/snap/log.txt 2>&1)
cd $W/snap && ls c_*.png | sort -t_ -k2 -g > l.txt && n=$(wc -l < l.txt)
python3 - "$W" <<'PY'
import sys,subprocess
W=sys.argv[1]; fs=open(f"{W}/snap/l.txt").read().split()
for p in range(0,len(fs),12):
    g=fs[p:p+12]; ins=sum((["-i",f"{W}/snap/{f}"] for f in g),[])
    filt="".join(f"[{k}]scale=640:360[v{k}];" for k in range(len(g)))+"".join(f"[v{k}]" for k in range(len(g)))+f"xstack=inputs={len(g)}:layout="+"|".join(f"{(k%3)*640}_{(k//3)*360}" for k in range(len(g)))+":fill=black"
    subprocess.run(["ffmpeg","-v","error","-y",*ins,"-filter_complex",filt,f"{W}/sheet{p//12}.png"],check=True)
PY
