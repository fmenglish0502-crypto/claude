# 12 '12월 에프엠 풍경' 글: 표지 · 카톡 소식 카드(이름 지움) · 학원 사진(민감 부분 흐림) · 상담
# 사용: python3 blog/make_cards_12.py <폰트폴더> <출력폴더> <사진폴더>
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "make_cards_2026-12.py")).read().split("POSTS = {")[0]
PH = sys.argv[3]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/nonexistent"]
exec(src)
from PIL import ImageOps
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
KAKAO_BG = "#BACEE0"; YEL = "#FEE500"

def chat(n, title, sub, msgs, foot):
    im, d = base(n, 4)
    C(d, 100, title, F(56, "ExtraBold"), NAVY); C(d, 165, sub, F(30, "Regular"), GRAY)
    d.rounded_rectangle([70, 220, W-70, 900], radius=30, fill=KAKAO_BG)
    y = 260
    for who, t in msgs:
        f = F(34, "Bold"); lines = t.split("\n")
        tw = max(d.textlength(l, font=f) for l in lines); th = 48*len(lines)
        if who == "me":
            x1 = W-110; x0 = x1-tw-50; fill = YEL
        else:
            d.ellipse([100, y, 160, y+60], fill="#E5E7EB"); d.text((130, y+30), "학생", font=F(18, "Bold"), fill=GRAY, anchor="mm")
            x0 = 180; x1 = x0+tw+50; fill = WHITE
        d.rounded_rectangle([x0, y, x1, y+th+30], radius=22, fill=fill)
        for i, l in enumerate(lines): d.text((x0+25, y+15+48*i), l, font=f, fill=NAVY)
        y += th + 60
    C(d, 955, foot, F(30, "Bold"), NAVY)
    return im

im, d = base(1, 4); cover(d, "2026년 12월", [("기말 끝!", 0), ("에프엠", 0), ("12월 풍경", 1)], ["결과 소식 · 방학 준비 · 학원 모습"]); im.save(f"{OUT}/12-1.png")
chat(2, "기말 결과 소식", "시험 끝나고 온 카톡 (이름은 지웠어요)",
     [("s", "쌤"), ("s", "저 백점"), ("me", "굿걸"), ("s", "OO이 100이래요\n친구는 2개 틀렸대요"), ("s", "잘하면 1등급!")],
     "결과는 아이들이 만든 거예요 ^^").save(f"{OUT}/12-2.png")
im = chat(3, "아쉬운 소식도 있어요", "제일 아까운 실수",
     [("s", "답을 바꿨는데\n틀렸어요!! ㅠㅠ"), ("me", "답 바꿔서 다 틀린거?")],
     "다음엔 '왜 이게 답인지' 근거로 고르기")
d = ImageDraw.Draw(im)
d.rounded_rectangle([110, 540, W-110, 860], radius=24, fill=WHITE)
d.text((150, 590), "쌤 메모", font=F(30, "ExtraBold"), fill=CORAL, anchor="lm")
for j, t in enumerate(["답을 바꾸는 순간 = 근거가 흔들린 순간", "지문에 근거 밑줄 → 그 근거로 답 고르기", "바꿀 땐 '새 근거'가 있을 때만"]):
    d.text((150, 660+j*62), t, font=F(30, "Bold"), fill=NAVY, anchor="lm")
im.save(f"{OUT}/12-3.png")
im, d = base(4, 4); contact(d, "겨울방학, 지금부터 준비해요"); im.save(f"{OUT}/12-4.png")

# 사진: (출력이름, 원본, 흐리게 할 칸들[3000x4000 기준])
P = [("12-p1", "f9126f75", []), ("12-p2", "6270ee57", []), ("12-p3", "691bf6af", []),
     ("12-p4", "208d5460", []), ("12-p5", "4582a8d3", []), ("12-p6", "7e159bc4", []),
     ("12-p7", "a458a4b8", []), ("12-p8", "7e3dd5fc", [(1150, 1080, 1680, 1480)]),
     ("12-p9", "e357aa58", [(260, 1260, 980, 1820), (1660, 1520, 2200, 1760)]),
     ("12-p10", "d765628e", [])]
for name, key, boxes in P:
    im = ImageOps.exif_transpose(Image.open(os.path.join(PH, key + "-image.jpg"))).convert("RGB")
    for b in boxes:
        im.paste(im.crop(b).filter(ImageFilter.GaussianBlur(40)), b[:2])
    im = im.resize((1080, int(im.height*1080/im.width)), Image.LANCZOS)
    im.save(f"{OUT}/{name}.jpg", quality=85)
print("ok")
