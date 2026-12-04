"""정보 영상 해설 목소리 만들기.

사용법: HF_HUB_DISABLE_XET=1 python3 tts_lines.py <lines.json> <출력폴더> [목소리 M3] [속도 1.12]
"say"(읽는 글, 숫자는 한글로)가 있으면 그걸 읽음. 결과: <출력폴더>/<id>.wav (44.1kHz 모노) + timing.json([{id,text,dur}])
"""
import json
import os
import subprocess
import sys
import wave

import numpy as np

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from supertonic import TTS  # noqa: E402

src, out = sys.argv[1], sys.argv[2]
voice = sys.argv[3] if len(sys.argv) > 3 else "M3"
speed = float(sys.argv[4]) if len(sys.argv) > 4 else 1.12
os.makedirs(out, exist_ok=True)
lines = json.load(open(src, encoding="utf-8"))
tts = TTS(auto_download=True)
style = tts.get_voice_style(voice)
res = []
for ln in lines:
    w, _ = tts.synthesize(ln.get("say", ln["text"]), voice_style=style, lang="ko", speed=speed, total_steps=10)
    w = np.asarray(w, dtype=np.float32).reshape(-1)
    raw = f"{out}/{ln['id']}_raw.wav"
    with wave.open(raw, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(tts.sample_rate)
        f.writeframes((np.clip(w, -1, 1) * 32767).astype(np.int16).tobytes())
    dst = f"{out}/{ln['id']}.wav"
    # 앞뒤 무음 잘라 내고 살짝 밝게
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
                    "highpass=f=70,acompressor=threshold=-18dB:ratio=2.5,aresample=44100",
                    "-ac", "1", dst], check=True)
    os.remove(raw)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                         "-of", "csv=p=0", dst]).decode())
    res.append({"id": ln["id"], "text": ln["text"], "dur": round(dur, 3)})
    print(f"{ln['id']} {dur:5.2f}s {ln['text']}")
json.dump(res, open(f"{out}/timing.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total", round(sum(r["dur"] for r in res), 1))
