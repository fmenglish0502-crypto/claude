# 네이버 플레이스 대표 이미지 6장 + 구글 비즈니스 내부 사진 14장.
# 사용: python3 blog/make_place_images.py <폰트폴더> <사진폴더(업로드)> <출력폴더>
# 7e159bc4 책장: 다른 학원 원장 이름 적힌 HMC/HME 상장·후원증서 회원번호는 흐림.
# 학원 실제 사진만 씀(시험지 찍힌 사진 제외). 학생 이름·학생증 흐림. 할인·사은품·순위('1등','NO.1','보장') 표현 금지.
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance
FD, PH, OUT = sys.argv[1:4]
os.makedirs(f"{OUT}/place", exist_ok=True); os.makedirs(f"{OUT}/google", exist_ok=True)
def F(sz, w="Bold"): return ImageFont.truetype(f"{FD}/NanumGothic{'' if w=='Regular' else w}.ttf", sz)
NAVY = "#1F2A44"; CORAL = "#E8664A"; CREAM = "#FBF7F0"; WHITE = "#FFFFFF"; GOLD = "#F4C26B"
BLUR = {"7e159bc4": [(2250, 480, 3000, 1010), (1790, 590, 2000, 670)], "e357aa58": [(260, 1260, 980, 1820), (1660, 1520, 2200, 1760)], "7e3dd5fc": [(1150, 1080, 1680, 1480)],
        "d3064911": [(1325, 805, 1659, 965)], "b3def55a": [(960, 755, 1090, 1055)]}
def photo(key):
    im = ImageOps.exif_transpose(Image.open(os.path.join(PH, key + "-image.jpg"))).convert("RGB")
    for b in BLUR.get(key, []): im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(40)), b[:2])
    return im
def cover_crop(im, w, h, fx=0.5, fy=0.5):
    s = max(w/im.width, h/im.height); im = im.resize((int(im.width*s)+1, int(im.height*s)+1), Image.LANCZOS)
    x = int((im.width-w)*fx); y = int((im.height-h)*fy); return im.crop((x, y, x+w, y+h))
def fit(d, t, f, maxw):
    while d.textlength(t, font=f) > maxw and f.size > 20: f = ImageFont.truetype(f.path, f.size-2)
    return f

# ── 네이버 플레이스 대표 이미지 (1080x1080) ──
def place(n, key, tag, lines, sub, fy=0.5, chips=None):
    S = 1080; im = cover_crop(photo(key), S, S, 0.5, fy)
    im = ImageEnhance.Brightness(im).enhance(0.55)
    ov = Image.new("RGBA", (S, S), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
    for y in range(S):  # 아래쪽 진하게
        a = int(40 + 170*max(0, (y-300)/780)); od.line([(0, y), (S, y)], fill=(20, 28, 48, min(a, 215)))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
    f = F(36, "ExtraBold"); tw = d.textlength(tag, font=f)
    d.rounded_rectangle([70, 90, 70+tw+56, 160], radius=35, fill=CORAL); d.text((98, 125), tag, font=f, fill=WHITE, anchor="lm")
    y = 560 - 60*(len(lines)-2)
    for t, col in lines:
        ff = fit(d, t, F(96, "ExtraBold"), 940); d.text((70, y), t, font=ff, fill=col, anchor="lm"); y += 118
    d.line([70, y-20, 230, y-20], fill=GOLD, width=6); y += 30
    for t in sub:
        d.text((70, y), t, font=fit(d, t, F(38, "Bold"), 940), fill=WHITE, anchor="lm"); y += 56
    if chips:
        x = 70; yy = 230
        for c in chips:
            cw = d.textlength(c, font=F(30, "Bold"))
            d.rounded_rectangle([x, yy-28, x+cw+40, yy+28], radius=28, outline=WHITE, width=3); d.text((x+20, yy), c, font=F(30, "Bold"), fill=WHITE, anchor="lm"); x += cw+60
    d.text((S-60, 1035), "무거동영어학원 에프엠영어", font=F(28, "Bold"), fill=(230, 230, 230), anchor="rm")
    im.save(f"{OUT}/place/place-{n}.jpg", quality=92)
place(1, "f9126f75", "무거동 영어학원", [("학교마다", WHITE), ("시험지를 따로", WHITE), ("뜯어봅니다", GOLD)],
      ["무엇이 나왔고, 무엇이 갈렸는지", "다음 시험 준비에 바로 반영해요"], fy=0.6, chips=["우신고", "무거고", "문수고", "옥현중"])
place(2, "6270ee57", "2026 2학기 기말 분석", [("맞힌 것도,", WHITE), ("놓친 것도", WHITE), ("그대로 공개", GOLD)],
      ["직접 적중 · 포인트 적중 — 기준까지 함께", "블로그에서 학교별 분석을 보실 수 있어요"], fy=0.55)
place(3, "e357aa58", "에프엠 수업", [("자료만 주고", WHITE), ("끝내지 않아요", GOLD)],
      ["틀린 이유가 해석인지, 개념인지", "선생님이 같이 찾아서 채워요"], fy=0.45)
place(4, "7e159bc4", "자체 제작 교재", [("기출적중", WHITE), ("영문법 1.5", GOLD)],
      ["초등 → 중등을 잇는 브릿지 교재", "6권 18챕터 · 학원에서 직접 만들었어요"], fy=0.15)
place(5, "4582a8d3", "겨울방학 준비", [("개념부터", WHITE), ("다시 세우는", WHITE), ("겨울방학", GOLD)],
      ["완료 시제 · to부정사 · 변형 어법", "학년별 · 학교별로 따로 준비해요"], fy=0.6)
place(6, "208d5460", "상담 안내", [("네이버 예약 후", WHITE), ("방문 상담", GOLD)],
      ["울산 남구 옥현로46번길 5-3, 2층", "자연드림 건물 2층 · 주차 가능 · 052-277-0502"], fy=0.5)

# ── 구글 비즈니스 내부 사진 (글자 없는 실제 사진, 1600x1200) ──
G = [("01-교실-전체", "f9126f75", 0.5, 0.6, 1), ("02-교실-책상", "6270ee57", 0.5, 0.55, 1), ("03-개별-학습실", "691bf6af", 0.5, 0.5, 1),
     ("04-자습-코너", "208d5460", 0.5, 0.5, 1), ("05-상패-책장", "7e159bc4", 0.5, 0.35, 1), ("06-크리스마스-트리", "4582a8d3", 0.5, 0.45, 1),
     ("07-수업-문제풀이", "736cbb42", 0.5, 0.5, 1), ("08-수업-필기", "e357aa58", 0.5, 0.5, 1), ("09-수업-책상", "d765628e", 0.5, 0.55, 1),
     ]
# 12-17 추가 사진(세로 1200x1600 그대로). 에이드영어 간판·포스터 사진, HME 포스터 붙은 방 2장은 제외.
G2 = [("10-로비-트리", "d3064911", 1.0), ("11-로비-복도", "71917c3e", 1.0), ("12-복도-원장실", "32e0f05a", 1.0), ("13-창가-쉼터", "d7bd08c7", 1.0),
      ("14-복도-벤치", "37078faa", 1.05), ("15-교실-창가", "83a099df", 1.0), ("16-교실-전자칠판", "9d7feb7e", 1.0), ("17-교실-책장", "bcff4d71", 1.0),
      ("18-교실-문밖에서", "ffe3b5c0", 1.2), ("19-원장실-상담", "b3def55a", 1.15), ("20-개별학습실", "d65646bd", 1.05), ("21-소규모-교실", "f7d110e0", 1.15),
      ("22-대학-로고-벽", "97c29185", 1.0), ("23-시계-벽장식", "83cd8f8e", 1.0)]
for name, key, br in G2:
    im = ImageEnhance.Brightness(cover_crop(photo(key), 1200, 1600)).enhance(br)
    im.save(f"{OUT}/google/{name}.jpg", quality=90)
for name, key, fx, fy, zoom in G:
    im = photo(key)
    if isinstance(fx, tuple): im = cover_crop(im.crop(fx), 1600, 1200)
    elif zoom > 1:
        w, h = int(im.width/zoom), int(im.height/zoom); x = int((im.width-w)*fx); y = int((im.height-h)*fy); im = im.crop((x, y, x+w, y+h))
        im = cover_crop(im, 1600, 1200)
    else:
        im = cover_crop(im, 1600, 1200, fx, fy)
    im = ImageEnhance.Brightness(im).enhance(1.05)
    im.save(f"{OUT}/google/{name}.jpg", quality=90)
print("ok")
