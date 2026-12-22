# 학부모 설명회 안내 이미지 (1080x1350). 사용: python3 blog/make_seminar_poster.py <폰트폴더> <출력png>
# 교육청 기준: 무료 혜택·기념품·선착순·조기마감 표현 쓰지 않음.
import sys, os
from PIL import Image, ImageDraw, ImageFont
FD, OUT = sys.argv[1], sys.argv[2]
def F(sz, w="Bold"): return ImageFont.truetype(os.path.join(FD, f"NanumGothic{'' if w == 'Regular' else w}.ttf"), sz)
BG = "#FBF7F0"; NAVY = "#1F2A44"; CORAL = "#E8664A"; SOFT = "#F1E6D6"; GRAY = "#6B7280"; WHITE = "#FFFFFF"; LINE = "#E6DCCB"
W, H = 1080, 1350
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
def C(y, t, f, c): d.text((W//2, y), t, font=f, fill=c, anchor="mm")
def card(x0, y0, x1, y1, fill=WHITE): d.rounded_rectangle([x0, y0, x1, y1], 24, fill=fill, outline=LINE, width=2)

# 머리
t = "에프엠영어독한수학학원 · 학부모 설명회"; tw = d.textlength(t, font=F(28))
d.rounded_rectangle([W//2-tw//2-30, 50, W//2+tw//2+30, 104], 27, fill=NAVY); C(77, t, F(28), WHITE)
C(175, "2028 바뀐 입시 &", F(70, "ExtraBold"), NAVY)
C(260, "퍼펙트 학습관 설명회", F(70, "ExtraBold"), CORAL)
C(335, "내신 5등급 · 통합형 수능, 우리 아이는 지금 무엇을 준비해야 할까요?", F(29, "Regular"), GRAY)

# 일정 (두 번, 같은 내용)
card(60, 380, W-60, 610)
d.text((90, 400), "일정", font=F(32, "ExtraBold"), fill=NAVY)
d.text((W-90, 408), "두 번 모두 같은 내용 · 편한 날 한 번 오세요", font=F(23, "Regular"), fill=GRAY, anchor="ra")
bw = (W - 180 - 30) // 2
for i, (n, day, tm) in enumerate([("1차", "12월 26일 (토)", "오전 11시"), ("2차", "1월 3일 (일)", "오전 11시")]):
    x0 = 90 + i*(bw+30)
    d.rounded_rectangle([x0, 455, x0+bw, 585], 20, fill=NAVY if i == 0 else CORAL)
    d.text((x0+30, 475), n, font=F(26), fill=WHITE)
    d.text((x0+30, 510), day, font=F(44, "ExtraBold"), fill=WHITE)
    d.text((x0+bw-30, 478), tm, font=F(30, "ExtraBold"), fill=WHITE, anchor="ra")

# 내용
card(60, 635, W-60, 1030)
d.text((90, 655), "이런 내용을 나눠요", font=F(32, "ExtraBold"), fill=NAVY)
items = [("바뀐 입시 · 수능 핵심 정리", "고교학점제 · 내신 9등급 → 5등급 · 국어·수학 선택과목 폐지 · 통합사회·통합과학"),
         ("퍼펙트 학습관 운영 계획", "학원 안 자습실을 관리형 학습관으로 · 학원 수업과 자습을 한곳에서"),
         ("학습 플래너 앱 시연", "주간 계획 · 일일 체크리스트 · 목표별 공부량 · 진행 상황 확인")]
y = 720
for i, (h, s) in enumerate(items):
    cy = y + 45
    d.ellipse([95, cy-34, 163, cy+34], fill=NAVY if i % 2 == 0 else CORAL)
    d.text((129, cy), str(i+1), font=F(34, "ExtraBold"), fill=WHITE, anchor="mm")
    d.text((190, cy-20), h, font=F(36, "ExtraBold"), fill=NAVY, anchor="lm")
    d.text((190, cy+24), s, font=F(23, "Regular"), fill=GRAY, anchor="lm")
    y += 100

# 안내
card(60, 1055, W-60, 1255, fill=SOFT)
rows = [("장소", "에프엠영어독한수학학원 (울산 남구 옥현로46번길 5-3, 2층)"),
        ("대상", "초·중·고 학부모님 누구나 (영어·수학 수강생 학부모님도 환영)"),
        ("예약", "좌석 준비를 위해 미리 연락 부탁드려요  010-3815-2224")]
y = 1090
for k, v in rows:
    d.rounded_rectangle([90, y-4, 170, y+38], 12, fill=NAVY); d.text((130, y+17), k, font=F(24), fill=WHITE, anchor="mm")
    d.text((190, y+17), v, font=F(26, "Bold" if k == "예약" else "Regular"), fill=NAVY, anchor="lm"); y += 56

d.rectangle([0, H-70, W, H], fill=NAVY)
C(H-35, "에프엠영어독한수학학원 · 퍼펙트 학습관 무거동", F(28), WHITE)
im.save(OUT); print(OUT)
