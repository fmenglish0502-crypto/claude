# 그림(output/webtoon/hf/epNN/NN.png)에 말풍선을 얹고 쇼츠 영상으로 이어 붙인다.
#   python3 make_episode.py 01                      → 말풍선 그림 + 영상 (글꼴은 scripts/webtoon/fonts)
#   python3 make_episode.py 01 <폰트폴더> --only-png → 말풍선 그림만
# 결과: output/webtoon/hf/ep01/bubbled/NN.png, output/webtoon/ep01.mp4
# 말풍선 자리를 직접 정하려면 POS에 {컷번호: "top"/"mid"/"bottom"} 을 적는다(편마다 아래 POS 사전).
import re, os, sys, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
W, H = 1080, 1920
POS = {"01": {}}
GOTHIC_EPS = {"01"}  # 1화만 고딕, 2화부터 명조


def font_set(ep, fontdir):
    if ep in GOTHIC_EPS:
        return (ImageFont.truetype(os.path.join(fontdir, "NanumGothic.ttf"), 44),
                ImageFont.truetype(os.path.join(fontdir, "NanumGothicExtraBold.ttf"), 46),
                ImageFont.truetype(os.path.join(fontdir, "NanumGothicBold.ttf"), 36))
    return (ImageFont.truetype(os.path.join(fontdir, "NanumMyeongjo-700.ttf"), 46),
            ImageFont.truetype(os.path.join(fontdir, "NanumMyeongjo-800.ttf"), 48),
            ImageFont.truetype(os.path.join(fontdir, "NanumMyeongjo-800.ttf"), 36))
FPS = 30
# 쇼츠·릴스·틱톡 화면에서 글·버튼이 덮는 곳을 피한다
SAFE_TOP = 260      # 위쪽 탭 메뉴
SAFE_BOTTOM = 520   # 아래쪽 캡션·계정 이름
CX = W // 2 - 60    # 말풍선 가운데(오른쪽 버튼 줄 피해서 조금 왼쪽)


def load_lines(ep):
    s = open(os.path.join(ROOT, "scripts/webtoon", f"ep{ep}-storyboard.md")).read()
    out = {}
    for blk in re.split(r"\n### 컷 ", s)[1:]:
        n = int(blk.split(" ", 1)[0])
        out[n] = re.findall(r"^- 대사: (.*)$", blk, re.M)
    return out


def kind(line):
    """(종류, 화자, 내용). 종류: say / think / text / cap / next"""
    m = re.match(r"자막: (.*)", line)
    if m:
        t = m.group(1)
        return ("next" if re.match(r"\d+화", t) else "cap", "", t)
    m = re.match(r"([^:：]+?)\((속마음|문자|쪽지|편지|어린 글씨)\)\s*:\s*(.*)", line)
    if m:
        return ("think" if m.group(2) == "속마음" else "text", m.group(1), m.group(3))
    m = re.match(r"([^:：]{1,12})\s*:\s*(.*)", line)
    if m:
        return ("say", m.group(1), m.group(2))
    return ("cap", "", line)


def wrap(draw, text, font, maxw):
    lines, cur = [], ""
    for word in text.split(" "):
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
            continue
        if cur:
            lines.append(cur)
        cur = word
        while draw.textlength(cur, font=font) > maxw:  # 아주 긴 낱말은 글자 단위로
            k = len(cur)
            while k > 1 and draw.textlength(cur[:k], font=font) > maxw:
                k -= 1
            lines.append(cur[:k]); cur = cur[k:]
    if cur:
        lines.append(cur)
    return lines


def calm_spot(img, box_h, taken, bottom_gap=SAFE_BOTTOM):
    """그림에서 가장 덜 복잡한 가로 띠(위/가운데/아래)를 고른다."""
    g = np.asarray(img.convert("L").filter(ImageFilter.FIND_EDGES), dtype=np.float32)
    best, by = None, None
    for y in range(SAFE_TOP, H - box_h - bottom_gap, 40):
        if any(abs(y - t) < box_h + 30 for t in taken):
            continue
        score = g[y:y + box_h, 80:W - 80].mean()
        if best is None or score < best:
            best, by = score, y
    return by if by is not None else SAFE_TOP


def bubble(img, d, fonts, k, who, text, y, ep):
    F, FB, FS = fonts
    maxw = 680
    lines = wrap(d, text, F if k != "say" else FB, maxw)
    lh = 60
    tw = max(d.textlength(l, font=FB if k == "say" else F) for l in lines)
    bw, bh = int(tw) + 110, lh * len(lines) + 70
    x = CX - bw // 2
    if k == "say":
        d.ellipse([x - 30, y, x + bw + 30, y + bh + 20], fill="white", outline=(30, 30, 40), width=4)
        tx = CX
        d.polygon([(tx - 30, y + bh + 8), (tx + 30, y + bh + 8), (tx + 10, y + bh + 70)], fill="white")
        d.line([(tx - 30, y + bh + 10), (tx + 10, y + bh + 70), (tx + 30, y + bh + 10)], fill=(30, 30, 40), width=4)
        d.rectangle([tx - 26, y + bh, tx + 26, y + bh + 12], fill="white")
        d.text((x + bw - 10, y - 6), who, font=FS, fill=(255, 255, 255), stroke_width=4, stroke_fill=(40, 30, 60), anchor="rs")
        for i, l in enumerate(lines):
            d.text((CX, y + 45 + i * lh), l, font=FB, fill=(20, 20, 28), anchor="mt")
        return bh + 80
    if k == "think":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle([x, y, x + bw, y + bh], 26, fill=(232, 222, 250, 215), outline=(150, 130, 200, 255), width=3)
        img.alpha_composite(ov)
        for i, l in enumerate(lines):
            d.text((CX, y + 35 + i * lh), l, font=F, fill=(60, 40, 100), anchor="mt")
        return bh + 30
    if k == "text":
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        od.rounded_rectangle([x, y, x + bw, y + bh], 34, fill=(254, 229, 0, 240))
        img.alpha_composite(ov)
        d.text((x + 10, y - 10), who, font=FS, fill="white", stroke_width=4, stroke_fill=(30, 30, 30), anchor="ls")
        for i, l in enumerate(lines):
            d.text((CX, y + 35 + i * lh), l, font=F, fill=(30, 30, 30), anchor="mt")
        return bh + 40
    return 0


def caption(img, d, fonts, text, top=True):
    F, FB, FS = fonts
    tw = d.textlength(text, font=FB)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    if top:
        od.rectangle([40, SAFE_TOP, 40 + tw + 60, SAFE_TOP + 90], fill=(15, 10, 25, 190))
        img.alpha_composite(ov)
        d.text((70, SAFE_TOP + 45), text, font=FB, fill="white", anchor="lm")
    else:
        od.rectangle([0, H - SAFE_BOTTOM - 160, W, H - SAFE_BOTTOM - 20], fill=(15, 10, 25, 200))
        img.alpha_composite(ov)
        d.text((W // 2, H - SAFE_BOTTOM - 90), text, font=FB, fill=(255, 230, 240), anchor="mm")


def make_png(ep, n, lines, fonts, src, dst):
    img = Image.open(src).convert("RGB").resize((W, H), Image.LANCZOS).convert("RGBA")
    d = ImageDraw.Draw(img)
    taken = []
    forced = POS.get(ep, {}).get(n)
    from phone_panels import phone_cuts
    on_phone = n in phone_cuts(ep)  # 문자 내용이 이미 화면에 있음
    for line in lines:
        if ep not in GOTHIC_EPS:  # 명조 글꼴에 「」가 없어서 바꿔 씀
            line = line.replace("「", "“").replace("」", "”")
        k, who, text = kind(line)
        if k == "cap":
            caption(img, d, fonts, text, top=True); continue
        if k == "next":
            caption(img, d, fonts, text, top=False); continue
        if k == "text" and on_phone:
            continue
        est = 60 * max(1, math.ceil(d.textlength(text, font=fonts[0]) / 680)) + 110
        if forced:
            y = {"top": SAFE_TOP + 120, "mid": 760, "bottom": H - est - SAFE_BOTTOM - 200}[forced] + sum(taken and [est + 20] or [0])
        else:
            has_next = any(kind(l)[0] == "next" for l in lines)
            y = calm_spot(img, est, taken, SAFE_BOTTOM + 190 if has_next else SAFE_BOTTOM)
        taken.append(y)
        bubble(img, d, fonts, k, who, text, y, ep)
    img.convert("RGB").save(dst)


def seconds(lines):
    chars = sum(len(kind(l)[2]) for l in lines)
    return max(1.8, min(5.0, 1.1 + chars * 0.075))


def make_video(ep, frames, out, bgm=None):
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    if bgm:
        cmd += ["-i", bgm, "-shortest", "-c:a", "aac", "-b:a", "160k"]
    cmd += ["-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    prev = None
    for i, (path, sec) in enumerate(frames):
        im = Image.open(path).convert("RGB")
        nf = int(sec * FPS)
        for f in range(nf):
            t = f / max(1, nf - 1)
            z = 1.0 + 0.04 * (t if i % 2 == 0 else 1 - t)  # 천천히 확대/축소 번갈아
            cw, ch = int(W / z), int(H / z)
            x0, y0 = (W - cw) // 2, (H - ch) // 2
            fr = im.crop((x0, y0, x0 + cw, y0 + ch)).resize((W, H), Image.BILINEAR)
            if prev is not None and f < 8:  # 앞 컷에서 살짝 겹쳐 넘어가기
                fr = Image.blend(prev, fr, (f + 1) / 9)
            p.stdin.write(fr.tobytes())
        prev = fr
    p.stdin.close(); p.wait()


def soft_bgm(sec, out):
    """잔잔한 피아노풍 화음(가-바-다-사)을 만든다."""
    sr = 44100
    t = np.arange(int(sec * sr)) / sr
    chords = [[220.0, 261.63, 329.63], [174.61, 220.0, 261.63], [130.81, 196.0, 261.63], [196.0, 246.94, 293.66]]
    y = np.zeros_like(t)
    bar = 3.2
    for k in range(int(sec / bar) + 1):
        c = chords[k % 4]
        for j, f in enumerate(c):
            st = k * bar + j * 0.18
            idx = (t >= st) & (t < st + bar + 1.5)
            tt = t[idx] - st
            env = np.exp(-tt * 1.3) * np.minimum(1, tt * 40)
            y[idx] += 0.16 * env * (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt))
        pad_idx = (t >= k * bar) & (t < (k + 1) * bar)
        tt = t[pad_idx] - k * bar
        y[pad_idx] += 0.035 * sum(np.sin(2 * np.pi * f / 2 * tt) for f in c) * np.sin(np.pi * tt / bar)
    fade = np.minimum(1, np.minimum(t / 1.5, (sec - t) / 2.0))
    y = (y * fade / max(1e-6, np.abs(y).max()) * 0.6 * 32767).astype(np.int16)
    import wave
    with wave.open(out, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes(y.tobytes())


if __name__ == "__main__":
    ep = sys.argv[1]
    fontdir = sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith("--") else os.path.join(ROOT, "scripts/webtoon/fonts")
    fonts = font_set(ep, fontdir)
    src = os.path.join(ROOT, "output/webtoon/hf", f"ep{ep}")
    dst = os.path.join(src, "bubbled"); os.makedirs(dst, exist_ok=True)
    allines = load_lines(ep)
    frames = []
    for n in sorted(allines):
        s = os.path.join(src, f"{n:02d}.png")
        if not os.path.exists(s):
            print("그림 없음:", n); continue
        o = os.path.join(dst, f"{n:02d}.png")
        make_png(ep, n, allines[n], fonts, s, o)
        frames.append((o, seconds(allines[n])))
    print("말풍선 그림", len(frames), "장")
    if "--only-png" in sys.argv:
        sys.exit()
    total = sum(s for _, s in frames)
    bgm = os.path.join(dst, "bgm.wav"); soft_bgm(total + 1, bgm)
    out = os.path.join(ROOT, "output/webtoon", f"ep{ep}.mp4")
    make_video(ep, frames, out, bgm)
    print("영상", out, f"{total:.1f}초")
