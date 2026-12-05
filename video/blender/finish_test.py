"""블렌더 시험판 마무리: 프레임 PNG → 영상 + 목소리 + 효과음 + 자막.

사용법: HF_HUB_DISABLE_XET=1 python3 finish_test.py <프레임폴더> <폰트파일> <출력.mp4> <작업폴더>
"""
import os
import subprocess
import sys
import wave

import numpy as np

FR, FONT, OUT, WORK = sys.argv[1:5]
os.makedirs(WORK, exist_ok=True)
SR = 44100
DUR = 10.0
# (시작초, 화자, 목소리, 대사, 자막 표시 끝초) — block_test.py의 입 움직임(talk) 구간에 맞춤
LINES = [
    (0.42, "민지", "F1", "너 내 숙제 베꼈지?", 2.0),
    (2.08, "준호", "M2", "에이, 무슨 소리야~", 4.0),
    (4.08, "민지", "F1", "글씨체까지 똑같거든!", 5.9),
    (5.95, "준호", "M2", "헉!", 8.2),
    (8.33, "민지", "F1", "선생님한테 말한다?", 10.0),
]
COLOR = {"민지": "0xFFD23F", "준호": "0x7EC8FF"}

os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from supertonic import TTS  # noqa: E402

tts = TTS(auto_download=True)
N = int(DUR * SR)
mix = np.zeros(N)
styles = {}
for start, who, v, text, _ in LINES:
    styles.setdefault(v, tts.get_voice_style(v))
    w, _ = tts.synthesize(text, voice_style=styles[v], lang="ko", speed=1.1, total_steps=10)
    w = np.asarray(w, dtype=np.float32).reshape(-1)
    raw, fx = f"{WORK}/v.wav", f"{WORK}/v.f32"
    with wave.open(raw, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(tts.sample_rate)
        f.writeframes((np.clip(w, -1, 1) * 32767).astype(np.int16).tobytes())
    # 아이 목소리 느낌: 음높이 올리고(빨라짐) 길이는 유지
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    f"asetrate={tts.sample_rate}*1.18,aresample={SR},atempo=1/1.18*1.12",
                    "-f", "f32le", "-ac", "1", "-ar", str(SR), fx], check=True)
    a = np.fromfile(fx, dtype=np.float32)
    s = int(start * SR)
    e = min(N, s + len(a))
    mix[s:e] += a[: e - s]
    print(f"{start:5.2f}s {len(a) / SR:.2f}s {who}: {text}")

# 효과음: 컷마다 '휙', 놀람에 '띠용'
t = np.arange(N) / SR
rng = np.random.default_rng(3)
for cut in (44 / 24, 92 / 24, 140 / 24, 186 / 24):
    s, n = int(cut * SR), int(0.18 * SR)
    noise = rng.standard_normal(n) * np.linspace(0, 1, n) ** 2 * np.linspace(1, 0, n)
    mix[s:s + n] += noise * 0.08
s, n = int(5.92 * SR), int(0.45 * SR)
tt = np.arange(n) / SR
mix[s:s + n] += np.sin(2 * np.pi * (300 + 900 * tt / 0.45) * tt) * np.exp(-tt * 5) * 0.25
mix *= 0.95 / (np.abs(mix).max() + 1e-6)
mix.astype(np.float32).tofile(f"{WORK}/mix.f32")


def esc(s):
    return s.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


draw = []
for start, who, _, text, end in LINES:
    en = f"between(t,{start:.2f},{end:.2f})"
    draw.append(f"drawtext=fontfile={FONT}:text='{esc(who)}':fontcolor={COLOR[who]}:fontsize=42:"
                f"x=(w-text_w)/2:y=h*0.70-60:borderw=5:bordercolor=black:enable='{en}'")
    draw.append(f"drawtext=fontfile={FONT}:text='{esc(text)}':fontcolor=white:fontsize=64:"
                f"x=(w-text_w)/2:y=h*0.70:borderw=7:bordercolor=black:enable='{en}'")
# 끝: 시청자에게 질문(댓글 유도)
q = "between(t,8.3,10)"
draw.append(f"drawbox=x=0:y=ih*0.12:w=iw:h=150:color=black@0.55:t=fill:enable='{q}'")
draw.append(f"drawtext=fontfile={FONT}:text='여러분이라면?':fontcolor=white:fontsize=52:"
            f"x=(w-text_w)/2:y=h*0.12+18:enable='{q}'")
draw.append(f"drawtext=fontfile={FONT}:text='봐준다 vs 이른다':fontcolor=0xFFD23F:fontsize=56:"
            f"x=(w-text_w)/2:y=h*0.12+80:enable='{q}'")
vf = "scale=1080:1920:flags=lanczos," + ",".join(draw)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "24", "-i", f"{FR}/f_%04d.png",
                "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", f"{WORK}/mix.f32",
                "-vf", vf, "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "24",
                "-c:a", "aac", "-b:a", "160k", "-ac", "2", "-shortest", "-movflags", "+faststart", OUT], check=True)
print("done", OUT)
