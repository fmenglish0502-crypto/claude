"""드리미나로 만든 무음 호러 영상에 목소리 + 효과음을 입힌다.

사용법: HF_HUB_DISABLE_XET=1 python3 horror_audio.py <영상.mp4> <출력.mp4> [작업폴더]
대사·시간은 아래 LINES, 효과음 시간은 NOTI/STATIC_START/CUT 에서 바꾼다.
"""
import os
import subprocess
import sys

import numpy as np

SR = 44100
SRC, OUT = sys.argv[1], sys.argv[2]
WORK = sys.argv[3] if len(sys.argv) > 3 else os.path.dirname(os.path.abspath(OUT))
os.makedirs(WORK, exist_ok=True)

# (시작 초, 대사) — 자막이 뜨는 시간에 맞춤
LINES = [
    (0.6, "중고마켓에서 산 택배. 아직 열어보지도 않았다."),
    (5.2, "새벽 두 시 십삼 분. 판매자한테서 메시지가 왔다."),
    (10.7, "택배 잘 받으셨죠? 카메라 화면 보내드려요."),
    (15.2, "화면 속 방은, 내 방이었다."),
    (20.0, "그리고 내 침대 옆에, 누군가 서 있었다."),
    (23.15, "절대, 고개를 돌리지 마."),
]
VOICE, SPEED = "F1", 0.92
NOTI = 5.0          # 휴대폰 알림음
STATIC_START = 15.0  # CCTV 지직 + 심장 박동 시작
CUT = 23.0          # 모든 효과음 뚝 끊김 (마지막 속삭임만 정적 속에)
HOLD = 1.5          # 마지막 화면을 이만큼 더 붙잡기(마지막 속삭임 자리)

dur = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", SRC]).decode()) + HOLD
N = int(dur * SR)
t = np.arange(N) / SR
rng = np.random.default_rng(7)


def lowpass(x, a):
    y = np.empty_like(x)
    acc = 0.0
    for i, v in enumerate(x):
        acc += a * (v - acc)
        y[i] = acc
    return y


def fade(x, fi, fo):
    x = x.copy()
    a, b = int(fi * SR), int(fo * SR)
    if a:
        x[:a] *= np.linspace(0, 1, a)
    if b:
        x[-b:] *= np.linspace(1, 0, b)
    return x


# 1) 낮게 깔리는 불길한 드론 (점점 커짐)
drone = (np.sin(2 * np.pi * 55 * t) * 0.5 + np.sin(2 * np.pi * 58.3 * t) * 0.4
         + np.sin(2 * np.pi * 82.4 * t) * 0.25)
drone *= 0.75 + 0.25 * np.sin(2 * np.pi * 0.13 * t)
rumble = lowpass(rng.standard_normal(N).astype(np.float32), 0.004) * 6
drone = (drone + rumble) * np.linspace(0.10, 0.22, N)
drone = fade(drone, 1.5, 0)

# 2) 휴대폰 알림음 (띠링)
noti = np.zeros(N)
for k, (f, d) in enumerate([(1318.5, 0.11), (1760, 0.22)]):
    s = int((NOTI + k * 0.12) * SR)
    n = int(d * SR)
    tt = np.arange(n) / SR
    tone = np.sin(2 * np.pi * f * tt) * np.exp(-tt * 14) * 0.35
    noti[s:s + n] += tone[: max(0, min(n, N - s))]

# 3) CCTV 지직 노이즈 (끊겼다 이어졌다)
static = np.zeros(N)
s0 = int(STATIC_START * SR)
wn = rng.standard_normal(N - s0)
wn = wn - lowpass(wn, 0.25)  # 고음 위주
gate = np.repeat(rng.uniform(0.3, 1.0, (N - s0) // 2205 + 1), 2205)[: N - s0]
burst = (rng.uniform(size=N - s0) < 0.0006).astype(float)
burst = np.convolve(burst, np.ones(900), "same")
static[s0:] = (wn * gate * 0.035 + wn * np.clip(burst, 0, 1) * 0.09)
static[s0:] = fade(static[s0:], 0.4, 0)

# 4) 느린 심장 박동 (쿵-쿵)
heart = np.zeros(N)
beat_t = STATIC_START + 0.3
gap = 1.05
while beat_t < CUT:
    for off, amp in [(0, 1.0), (0.24, 0.7)]:
        s = int((beat_t + off) * SR)
        n = int(0.16 * SR)
        tt = np.arange(n) / SR
        th = np.sin(2 * np.pi * (48 + 30 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 22) * 0.55 * amp
        heart[s:s + n] += th[: max(0, min(n, N - s))]
    beat_t += gap
    gap = max(0.78, gap - 0.04)  # 점점 빨라짐

sfx = drone + noti + static + heart
c = int(CUT * SR)
sfx[c:] = 0  # 소리가 뚝 끊기며 정적
sfx[c - 400:c] *= np.linspace(1, 0, 400)

# 5) 목소리 (낮고 떨리는 속삭임 느낌: 느리게 + 떨림 + 고음 깎기 + 살짝 울림)
os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
from supertonic import TTS  # noqa: E402

tts = TTS(auto_download=True)
style = tts.get_voice_style(VOICE)
voice = np.zeros(N)
for i, (start, text) in enumerate(LINES):
    room = (LINES[i + 1][0] - 0.15 if i + 1 < len(LINES) else dur - 0.35) - start
    sp = SPEED
    for _ in range(4):  # 다음 대사와 겹치지 않게 속도를 맞춤
        w, _ = tts.synthesize(text, voice_style=style, lang="ko", speed=sp, total_steps=10)
        w = np.asarray(w, dtype=np.float32).reshape(-1)
        need = len(w) / tts.sample_rate / 0.96
        if need <= room or sp >= 1.5:
            break
        sp = min(1.5, sp * need / room * 1.02)
    raw = f"{WORK}/v.wav"
    fx = f"{WORK}/v_fx.raw"
    import wave
    with wave.open(raw, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(tts.sample_rate)
        f.writeframes((np.clip(w, -1, 1) * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", raw, "-af",
                    "asetrate=%d*0.96,aresample=%d,highpass=f=120,lowpass=f=5200,"
                    "vibrato=f=5.5:d=0.18,tremolo=f=7:d=0.22,aecho=0.8:0.6:45:0.18,"
                    "acompressor=threshold=-20dB:ratio=3" % (tts.sample_rate, SR),
                    "-f", "f32le", "-ac", "1", "-ar", str(SR), fx], check=True)
    v = np.fromfile(fx, dtype=np.float32)
    s = int(start * SR)
    end = min(N, s + len(v))
    voice[s:end] += v[: end - s]
    print(f"{start:5.1f}s  {len(v) / SR:.2f}s / {room:.2f}s  speed {sp:.2f}  {text}")

voice *= 0.9 / (np.abs(voice).max() + 1e-6)
sfx *= 0.55 / (np.abs(sfx).max() + 1e-6)
# 대사 나올 때 효과음 살짝 줄이기
env = lowpass(np.abs(voice), 0.0005)
env = env / (env.max() + 1e-6)
mix = voice + sfx * (1 - 0.45 * env)
mix *= 0.95 / (np.abs(mix).max() + 1e-6)
mix_path = f"{WORK}/mix.f32"
mix.astype(np.float32).tofile(mix_path)

subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", SRC, "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", mix_path,
                "-map", "0:v", "-map", "1:a", "-vf", f"tpad=stop_mode=clone:stop_duration={HOLD}",
                "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ac", "2",
                "-shortest", "-movflags", "+faststart", OUT], check=True)
print("done", OUT)
