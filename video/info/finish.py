"""[정보] 영상 마무리: 프레임 + 해설 + 장면 전환 '휙' 소리 → mp4.

사용법: python3 finish.py <작업폴더> <출력.mp4>
  <작업폴더>/frames/f_00000.jpg…, narration.wav, sfx.json({total, whoosh:[초…]})
배경음악 없음. 휙 소리는 핑크 노이즈 0.35초(볼륨 0.35), 마지막에 -14.5 LUFS로 맞춤.
"""
import json
import os
import subprocess
import sys

WORK, OUT = sys.argv[1], sys.argv[2]
sfx = json.load(open(os.path.join(WORK, "sfx.json")))
total = sfx["total"]
wh = os.path.join(WORK, "whoosh.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anoisesrc=color=pink:duration=0.35:amplitude=0.6:sample_rate=44100",
                "-af", "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.15,afade=t=out:st=0.15:d=0.2", "-ac", "1", wh], check=True)
times = [t for t in sfx["whoosh"] if t > 0.3]
inputs = ["-i", os.path.join(WORK, "narration.wav")]
filt = []
for k, t in enumerate(times):
    inputs += ["-i", wh]
    filt.append(f"[{k + 1}]adelay={int(t * 1000)}|{int(t * 1000)},volume=0.35[w{k}]")
mix = "[0]" + "".join(f"[w{k}]" for k in range(len(times)))
filt.append(f"{mix}amix=inputs={len(times) + 1}:normalize=0,atrim=0:{total},loudnorm=I=-14.5:TP=-1.5:LRA=7[a]")
mixwav = os.path.join(WORK, "mix.wav")
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[a]", "-ar", "44100", mixwav], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "30", "-i", os.path.join(WORK, "frames", "f_%05d.jpg"), "-i", mixwav,
                "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest",
                "-movflags", "+faststart", OUT], check=True)
print("ok", OUT)
