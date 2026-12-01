# 휴대폰 화면 컷을 그림 AI 없이 직접 그린다(크레딧 0).
# 편 파일(epNN.py)에 PHONE = {컷번호: (종류, 내용)} 을 적는다.
#   ("chat", {"name": "소희♡", "msgs": [("L", "토요일 영화 콜?"), ("R", "콜ㅋㅋ")], "typing": "콜ㅋㅋ"})
#   ("calendar", {"month": 11, "day": 28, "start_wday": 6, "days": 30, "label": "토"})   start_wday: 1일의 요일(0=일)
#   ("lock", {"time": "11:42", "date": "11월 27일 금요일", "notes": [("윤서준", "야, 토요일이 며칠인지 알고 이러냐?")], "dim": True})
#   python3 phone_panels.py 03
import os, sys, importlib.util
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
FD = os.path.join(ROOT, "scripts/webtoon/fonts")
W, H = 1080, 1920
PX, PY, PW, PH = 170, 230, 740, 1430  # 휴대폰 위치(안전 구역 안)


def F(size, bold=False):
    return ImageFont.truetype(os.path.join(FD, "NanumGothicBold.ttf" if bold else "NanumGothic.ttf"), size)


def backdrop(seed):
    rng = np.random.default_rng(seed)
    img = Image.new("RGB", (W, H), (28, 22, 44))
    d = ImageDraw.Draw(img)
    for _ in range(26):  # 흐릿한 불빛
        x, y, r = rng.integers(0, W), rng.integers(0, H), rng.integers(40, 160)
        c = tuple(int(v) for v in rng.choice([(120, 90, 170), (200, 150, 210), (90, 80, 140), (230, 200, 230)]))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c)
    img = img.filter(ImageFilter.GaussianBlur(70))
    return Image.blend(img, Image.new("RGB", (W, H), (20, 16, 32)), 0.35)


def phone(img):
    d = ImageDraw.Draw(img)
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([PX + 10, PY + 20, PX + PW + 10, PY + PH + 20], 90, fill=(0, 0, 0, 150))
    img.paste(Image.alpha_composite(img.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(25))).convert("RGB"))
    d.rounded_rectangle([PX, PY, PX + PW, PY + PH], 90, fill=(18, 18, 22))
    sx, sy, sw, shh = PX + 24, PY + 24, PW - 48, PH - 48
    return (sx, sy, sw, shh)


def mask_screen(img, scr, content):
    sx, sy, sw, sh = scr
    m = Image.new("L", (sw, sh), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, sw, sh], 68, fill=255)
    img.paste(content, (sx, sy), m)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([PX + PW // 2 - 90, sy + 18, PX + PW // 2 + 90, sy + 58], 20, fill=(10, 10, 12))  # 카메라 구멍


def status_bar(d, sw, dark=False, t="9:41"):
    c = (255, 255, 255) if dark else (20, 20, 20)
    d.text((60, 38), t, font=F(30, True), fill=c, anchor="lm")
    for i in range(4):  # 신호 막대
        d.rectangle([sw - 200 + i * 14, 48 - (i + 1) * 6, sw - 192 + i * 14, 48], fill=c)
    d.rounded_rectangle([sw - 130, 28, sw - 72, 50], 5, outline=c, width=2)
    d.rectangle([sw - 126, 32, sw - 76, 46], fill=c)


def chat(spec, size):
    sw, sh = size
    s = Image.new("RGB", (sw, sh), (178, 199, 217))  # 카톡 하늘색
    d = ImageDraw.Draw(s)
    d.rectangle([0, 0, sw, 170], fill=(167, 189, 209))
    status_bar(d, sw)
    d.text((70, 120), "‹", font=F(56, True), fill=(30, 30, 30), anchor="lm")
    d.text((sw // 2, 120), spec["name"], font=F(36, True), fill=(20, 20, 20), anchor="mm")
    y = 230
    f = F(34)
    maxw = sw - 300
    for side, text in spec["msgs"]:
        lines, cur = [], ""
        for word in text.split(" "):  # 말풍선 폭을 넘으면 띄어쓰기에서 줄 바꿈
            t = (cur + " " + word).strip()
            if cur and d.textlength(t, font=f) > maxw:
                lines.append(cur); cur = word
            else:
                cur = t
        lines.append(cur)
        text = "\n".join(lines)
        tw = max(d.textlength(l, font=f) for l in lines)
        bw, bh = int(tw) + 56, 40 + 46 * len(lines)
        if side == "L":
            d.ellipse([30, y - 6, 100, y + 64], fill=(230, 200, 220))
            d.text((120, y), spec["name"], font=F(24), fill=(60, 60, 70))
            x = 120; yy = y + 36
            d.rounded_rectangle([x, yy, x + bw, yy + bh], 26, fill="white")
        else:
            x = sw - 40 - bw; yy = y
            d.rounded_rectangle([x, yy, x + bw, yy + bh], 26, fill=(254, 229, 0))
        d.multiline_text((x + 28, yy + 20), text, font=f, fill=(20, 20, 20), spacing=12)
        y = yy + bh + 40
    # 입력창
    d.rectangle([0, sh - 150, sw, sh], fill="white")
    typing = spec.get("typing", "")
    d.rounded_rectangle([30, sh - 125, sw - 150, sh - 45], 40, fill=(244, 244, 244))
    d.text((70, sh - 85), typing or "메시지 입력", font=F(32), fill=(20, 20, 20) if typing else (160, 160, 160), anchor="lm")
    d.ellipse([sw - 130, sh - 125, sw - 50, sh - 45], fill=(254, 229, 0) if typing else (220, 220, 220))
    d.text((sw - 90, sh - 85), "↑", font=F(40, True), fill=(40, 40, 40), anchor="mm")
    return s


def calendar(spec, size):
    sw, sh = size
    s = Image.new("RGB", (sw, sh), (250, 247, 252))
    d = ImageDraw.Draw(s)
    status_bar(d, sw)
    d.text((60, 150), f"{spec['month']}월", font=F(64, True), fill=(40, 30, 60), anchor="lm")
    names = "일월화수목금토"
    cw = (sw - 60) // 7
    for i, n in enumerate(names):
        d.text((30 + cw * i + cw // 2, 260), n, font=F(28, True),
               fill=(220, 80, 110) if i == 0 else (80, 110, 200) if i == 6 else (90, 90, 100), anchor="mm")
    wd, row = spec["start_wday"], 0
    for day in range(1, spec["days"] + 1):
        cx = 30 + cw * wd + cw // 2; cy = 350 + row * 130
        if day == spec["day"]:
            d.ellipse([cx - 46, cy - 46, cx + 46, cy + 46], fill=(255, 170, 200))
            d.text((cx, cy - 6), str(day), font=F(36, True), fill="white", anchor="mm")
            d.text((cx, cy + 70), "♥", font=F(34, True), fill=(240, 90, 140), anchor="mm")
        else:
            d.text((cx, cy - 6), str(day), font=F(34), fill=(60, 60, 70), anchor="mm")
        wd += 1
        if wd == 7:
            wd, row = 0, row + 1
    d.rounded_rectangle([40, sh - 280, sw - 40, sh - 140], 30, fill=(255, 225, 236))
    d.text((80, sh - 210), f"{spec['month']}/{spec['day']} ({spec['label']})  ♥", font=F(36, True), fill=(200, 60, 110), anchor="lm")
    return s


def lock(spec, size):
    sw, sh = size
    s = Image.new("RGB", (sw, sh), (36, 30, 58))
    g = np.linspace(0, 1, sh)[:, None]
    arr = (np.array([60, 45, 95]) * (1 - g)[..., None] + np.array([15, 12, 25]) * g[..., None]).astype(np.uint8)
    s = Image.fromarray(np.repeat(arr, sw, axis=1))
    d = ImageDraw.Draw(s)
    d.text((sw // 2, 330), spec["time"], font=F(150, True), fill=(245, 240, 255), anchor="mm")
    d.text((sw // 2, 450), spec["date"], font=F(34), fill=(220, 210, 235), anchor="mm")
    y = 600
    for who, text in spec["notes"]:
        ov = Image.new("RGBA", (sw, sh), (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([30, y, sw - 30, y + 170], 34, fill=(255, 255, 255, 60))
        s = Image.alpha_composite(s.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(s)
        d.rounded_rectangle([60, y + 40, 130, y + 110], 18, fill=(254, 229, 0))
        d.text((95, y + 75), "톡", font=F(26, True), fill=(40, 30, 20), anchor="mm")
        d.text((160, y + 55), who, font=F(32, True), fill="white", anchor="lm")
        d.text((160, y + 115), text, font=F(30), fill=(235, 230, 245), anchor="lm")
        y += 200
    if spec.get("dim"):
        s = Image.blend(s, Image.new("RGB", (sw, sh), (0, 0, 0)), 0.25)
    return s


KINDS = {"chat": chat, "calendar": calendar, "lock": lock}


def render(ep, n, kind, spec):
    img = backdrop(int(ep) * 100 + n)
    scr = phone(img)
    content = KINDS[kind](spec, (scr[2], scr[3]))
    mask_screen(img, scr, content)
    return img


def phone_cuts(ep):
    p = os.path.join(os.path.dirname(__file__), f"ep{ep}.py")
    s = importlib.util.spec_from_file_location("ep", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return getattr(m, "PHONE", {})


if __name__ == "__main__":
    ep = sys.argv[1]
    out = os.path.join(ROOT, "output/webtoon/hf", f"ep{ep}"); os.makedirs(out, exist_ok=True)
    for n, (kind, spec) in phone_cuts(ep).items():
        render(ep, n, kind, spec).save(os.path.join(out, f"{n:02d}.png"))
        print("휴대폰 컷", n, kind)
