# 무거고 1학년 공통영어2 기말(2026-12-10) 분석 카드.
# 사용: python3 blog/make_cards_analysis_mugeo.py <폰트폴더> <출력폴더> [<시험지사진폴더> <zip자료PDF폴더>]
# 뒤 두 폴더가 있으면 적중 비교 카드(시험 문항 | 우리 문항 일부만 잘라서)를 만든다. 사진·PDF는 저장소에 넣지 않는다.
# 1차 분석(이 세션): 시험지 사진 + 받은 zip 자료 본문 검색으로 출처·적중 확인. 시험지 원문·정답은 넣지 않는다.
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "make_cards_2026-12.py")).read().split("POSTS = {")[0]
EXDIR, MATDIR = (sys.argv[3], sys.argv[4]) if len(sys.argv) > 4 else (None, None)
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/nonexistent"]
exec(src)
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
BLUE = "#3B5B9A"; LIGHT = "#E9EEF7"; GOLD = "#F2B544"

# (번호, 출처, 영역, 유형, 배점, 표시)  ◎ 같은 포인트 확인 / ● 지문 다룸 / × 자료 밖
Q = [
 (1,"대화문","대화문","대화 내용",3.6,"×"),(2,"대화문","대화문","관용 표현",3.2,"×"),
 (3,"새 지문","독해","내용 파악",4.3,"×"),(4,"대화문","대화문","표현 쓰임",3.7,"×"),
 (5,"새 지문","독해","불일치",3.7,"×"),(6,"능률 3과","독해","일치",3.6,"●"),
 (7,"능률 3과","어법","어법",4.2,"◎"),(8,"능률 3과","독해","추론",4.0,"●"),
 (9,"능률 3과","어법","어법",3.8,"●"),(10,"능률 4과","독해","제목",3.7,"●"),
 (11,"능률 4과","독해","이어질 내용",3.4,"●"),(12,"능률 4과","독해","문장 삽입",3.7,"◎"),
 (13,"능률 4과","독해","밑줄 의미",3.5,"●"),(14,"능률 4과","독해","요지",3.5,"●"),
 (15,"능률 4과","어법","어법(모두)",4.3,"◎"),(16,"새 지문","독해","무관한 문장",3.7,"×"),
 (17,"능률 4과","어휘","문맥 낱말",3.9,"●"),(18,"새 지문","독해","제목",3.2,"×"),
 (19,"10월 모고","어휘","문맥 낱말",3.4,"●"),(20,"10월 모고","독해","빈칸",3.7,"●"),
 (21,"10월 모고","독해","밑줄 의미",3.3,"●"),(22,"10월 모고","독해","요약문",4.0,"●"),
 (23,"10월 모고","독해","순서",3.7,"●"),(24,"10월 모고","독해","주제",3.8,"●"),
 (25,"10월 모고","독해","빈칸",3.3,"●"),(26,"새 지문","어휘","문맥 낱말",4.0,"×"),
 (27,"모고+새 지문","독해","두 글 비교",3.8,"●"),
]
tot = round(sum(q[4] for q in Q), 1); assert abs(tot-100) < 0.05, tot

def agg(key):
    r = {}
    for q in Q:
        k = q[key]; n, p = r.get(k, (0, 0)); r[k] = (n+1, round(p+q[4], 1))
    return r
def title(d, t, s):
    C(d, 95, t, F(58, "ExtraBold"), NAVY); C(d, 160, s, F(30, "Regular"), GRAY)
def bars(d, y0, rows_, color, rowh=92):
    mx = max(p for _, _, p in rows_); bx = 350; bw = 420
    for i, (lab, n, p) in enumerate(rows_):
        y = y0 + i*rowh
        d.text((80, y+28), lab, font=fitf(d, lab, F(32, "ExtraBold"), 260), fill=NAVY, anchor="lm")
        d.text((80, y+64), f"{n}문항", font=F(24, "Regular"), fill=GRAY, anchor="lm")
        d.rounded_rectangle([bx, y+14, bx+bw, y+62], radius=12, fill=LIGHT)
        L = max(24, int(bw*p/mx)); d.rounded_rectangle([bx, y+14, bx+L, y+62], radius=12, fill=color)
        d.text((W-80, y+38), f"{p:g}점 · {round(p)}%", font=F(30, "ExtraBold"), fill=color, anchor="rm")

cov = [q for q in Q if q[5] != "×"]; miss = [q for q in Q if q[5] == "×"]
covp = round(sum(q[4] for q in cov), 1); missp = round(sum(q[4] for q in miss), 1)
cards = []
T = 12
_b = base
def base(n, total=None): return _b(n, T)
im, d = base(1); cover(d, "2026 2학기 기말 · 고1", [("무거고 영어", 0), ("기말고사", 0), ("분석", 1)], ["출처 · 영역 · 문항별 · 다음 준비까지"]); cards.append(im)

im, d = base(2); title(d, "시험 개요 · 어디서 나왔나", "선택형 27문항 · 100점 · 문항당 3.2~4.3점")
for i, (big, small) in enumerate([("27문항", "전부 선택형"), ("100점", "총점"), ("4.3점", "최고 배점")]):
    x = 80 + i*320; d.rounded_rectangle([x, 205, x+280, 330], radius=22, fill=WHITE, outline=SOFT, width=3)
    d.text((x+140, 252), big, font=F(46, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((x+140, 302), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
a = agg(1); order = ["10월 모고", "능률 4과", "능률 3과", "새 지문", "대화문", "모고+새 지문"]
bars(d, 360, [(k, a[k][0], a[k][1]) for k in order], BLUE, rowh=88)
C(d, 945, "대화문 · 새 지문이 8문항(29.4점) — 본문 · 모고만으론 부족", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(3); title(d, "영역별 비중", "100점 기준")
a = agg(2); order = ["독해", "어법", "어휘", "대화문"]
bars(d, 215, [(k, a[k][0], a[k][1]) for k in order], CORAL, rowh=100)
d.rounded_rectangle([80, 640, W-80, 900], radius=22, fill=WHITE, outline=SOFT, width=3)
d.text((110, 685), "이번 시험의 특징", font=F(30, "ExtraBold"), fill=CORAL, anchor="lm")
for j, t in enumerate(["어법 3문항 모두 3.8점 이상 · '틀린 것 모두' 고르기까지", "독해 유형이 고르게: 제목 · 요지 · 삽입 · 순서 · 요약 · 비교", "모고 지문에 새 지문을 붙여 두 글을 비교하는 문항"]):
    d.text((110, 740+j*52), t, font=fitf(d, t, F(27, "Bold"), 860), fill=NAVY, anchor="lm")
C(d, 950, "본문 · 모고 지문도 '새 유형'으로 묻는 시험", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(4); title(d, "문항별 분석표", "◎ 연습한 포인트 그대로 · ● 지문 다룸 · × 자료 밖")
MC = {"◎": CORAL, "●": BLUE, "×": GRAY}
def table(x0, rows_, y0=200, rh=44, w=470):
    d.rectangle([x0, y0, x0+w, y0+rh], fill=NAVY)
    for t, xx in [("번호", 30), ("출처", 125), ("유형", 265), ("배점", 395), ("자료", 445)]:
        d.text((x0+xx, y0+rh//2), t, font=F(20, "ExtraBold"), fill=WHITE, anchor="mm")
    for i, (n, s, _, t, p, m) in enumerate(rows_):
        y = y0 + rh*(i+1)
        if i % 2: d.rectangle([x0, y, x0+w, y+rh], fill=SOFT)
        d.text((x0+30, y+rh//2), str(n), font=F(21, "ExtraBold"), fill=NAVY, anchor="mm")
        d.text((x0+125, y+rh//2), s, font=fitf(d, s, F(20, "Bold"), 140), fill=NAVY, anchor="mm")
        d.text((x0+265, y+rh//2), t, font=fitf(d, t, F(20, "Regular"), 130), fill=NAVY, anchor="mm")
        d.text((x0+395, y+rh//2), f"{p:g}", font=F(20, "Bold"), fill=NAVY, anchor="mm")
        d.text((x0+445, y+rh//2), m, font=F(24, "ExtraBold"), fill=MC[m], anchor="mm")
table(55, Q[:14]); table(555, Q[14:])
C(d, 935, "자료 밖 8문항: 대화문 3 · 새 지문 5", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(5); title(d, "우리 자료와 맞대어 보니", "선택형 27문항 · 100점 기준")
x = 80; bw = W-160
for grp, col in [(cov, BLUE), (miss, GRAY)]:
    L = int(bw*len(grp)/27); d.rectangle([x, 215, x+L, 295], fill=col)
    d.text((x+L//2, 255), f"{len(grp)}문항", font=F(34, "ExtraBold"), fill=WHITE, anchor="mm"); x += L
for i, (big, small, col) in enumerate([(f"{len(cov)} / 27", f"지문을 다룬 문항 · {covp:g}점", NAVY), (f"{len(miss)}문항", f"자료 밖 · {missp:g}점", GRAY)]):
    xx = 80 + i*470; d.rounded_rectangle([xx, 330, xx+450, 500], radius=26, fill=WHITE, outline=col, width=5)
    d.text((xx+225, 390), big, font=F(64, "ExtraBold"), fill=col, anchor="mm")
    d.text((xx+225, 460), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
y = 560
for t in ["문장 삽입 — 같은 문장 · 같은 지문으로 연습", "어법 — 연습한 밑줄 문장이 그대로", "어법 — call + 목적어 + 보어 자리 그대로", "교과서 본문 · 10월 모고 지문은 전부 다뤘어요"]:
    d.ellipse([98, y-10, 118, y+10], fill=CORAL); d.text((145, y), t, font=F(30, "Bold"), fill=NAVY, anchor="lm"); y += 72
C(d, 945, "놓친 건 대화문과 새 지문 — 다음엔 여기를 채워요", F(30, "Bold"), NAVY); cards.append(im)

# ---- 적중 비교 카드: 시험 문항 일부 | 우리 자료 문항 일부 ----
import glob, subprocess, tempfile
from PIL import ImageOps
def photo(key, boxes):
    f = glob.glob(os.path.join(EXDIR, key + "*"))[0]
    im_ = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
    parts = [im_.crop(b) for b in boxes]
    return stack(parts)
def pdfpage(num, page, boxes):
    tmp = tempfile.mkdtemp(); o = os.path.join(tmp, "p")
    subprocess.run(["pdftoppm", "-r", "150", "-png", "-f", str(page), "-l", str(page), "-singlefile", os.path.join(MATDIR, f"{num}.pdf"), o], check=True)
    pg_ = Image.open(o + ".png").convert("RGB")
    return stack([pg_.crop(b) for b in boxes])
def stack(parts):
    w = max(p.width for p in parts); gap = 30 if len(parts) > 1 else 0
    out = Image.new("RGB", (w, sum(p.height for p in parts) + gap*(len(parts)-1)), "white"); y = 0
    for j, p in enumerate(parts):
        out.paste(p, (0, y)); y += p.height
        if j < len(parts)-1:
            dd = ImageDraw.Draw(out); dd.text((w//2, y+gap//2), "· · ·", fill="#999999", anchor="mm"); y += gap
    return out
def put(im, d, img, y0, h, label, col):
    d.rounded_rectangle([60, y0, W-60, y0+h], radius=20, fill=WHITE, outline=col, width=4)
    lf = F(26, "ExtraBold"); bb = d.textbbox((0, 0), label, font=lf)
    d.rounded_rectangle([80, y0-22, 80+bb[2]-bb[0]+36, y0+22], radius=20, fill=col)
    d.text((98, y0), label, font=lf, fill=WHITE, anchor="lm")
    mw, mh = W-160, h-60; s_ = min(mw/img.width, mh/img.height)
    img = img.resize((int(img.width*s_), int(img.height*s_)), Image.LANCZOS)
    im.paste(img, (W//2-img.width//2, y0+34+(mh-img.height)//2))
def hit(n, t, sub, school, ours, lab_s, lab_o, foot):
    im, d = base(n); title(d, t, sub)
    put(im, d, school, 225, 310, lab_s, NAVY)
    put(im, d, ours, 580, 330, lab_o, CORAL)
    C(d, 950, foot, F(29, "Bold"), NAVY); cards.append(im)
if EXDIR:
    hit(6, "적중 ① 문장 삽입", "주어진 문장까지 똑같이",
        photo("b6a84d8e", [(45, 2265, 1350, 2850)]), pdfpage(64, 6, [(636, 620, 1200, 780), (636, 930, 1200, 1138)]),
        "무거고 기말 12번", "에프엠 자료 · 능률 3~4과 초초초고난도 30번",
        "같은 지문 · 같은 문장 · 같은 유형으로 미리 풀어봤어요")
    hit(7, "적중 ② 어법 '모두' 고르기", "dug up · them · which trees ~ are",
        photo("b6a84d8e", [(1440, 1758, 2775, 2110), (1400, 3255, 2775, 3750)]), pdfpage(26, 6, [(55, 795, 612, 1062)]),
        "무거고 기말 15번 (일부)", "에프엠 자료 · 능률 3~4과 초고난도 51번",
        "밑줄 친 문장 3곳이 그대로 — 간접의문문 어순까지")
    hit(8, "적중 ③ call + 목적어 + 보어", "called the country (as/was) the \"Land of Tigers\"",
        photo("f3cc0017", [(1440, 1080, 2775, 1320), (1420, 3655, 2775, 3870)]), pdfpage(64, 2, [(636, 905, 1200, 975), (636, 1240, 1200, 1318)]),
        "무거고 기말 7번 (일부)", "에프엠 자료 · 능률 3~4과 초초초고난도 8번",
        "call A B: 보어 앞에 as도 was도 붙지 않아요 — 같은 포인트")
else:
    for n_ in (6, 7, 8):
        im, d = base(n_); title(d, "적중 비교", "시험지 사진 폴더가 필요해요"); cards.append(im)

im, d = base(9); rows(d, "점수가 갈린 곳", "시험지에서 보이는 '흔들리기 쉬운' 문항", [
    ("처음 보는 지문 5문항 · 18.9점", "외운 본문이 아니라 독해력 그대로"),
    ("대화문 3문항 · 10.5점", "교과서 대화 표현을 빼고 공부하면 비어요"),
    ("어법 '틀린 것 모두' · 4.3점", "하나 찾고 멈추면 틀려요"),
    ("두 글 비교 · 3.8점", "아는 모고 지문 + 낯선 글")]); cards.append(im)
im, d = base(10); rows(d, "다음 무거고 시험은", "이번 시험에서 보인 것 + 저희가 더할 것", [("교과서 대화문까지", "대화문 3문항 · 표현 쓰임까지"), ("처음 보는 지문 독해", "새 지문 5문항 · 모의고사식 훈련"), ("어법은 '모두' 고르기", "틀린 것 전부 찾는 연습"), ("두 글 비교하기", "모고 + 새 글 연결해서 읽기")]); cards.append(im)
im, d = base(11); rows(d, "겨울방학에 채울 것", "고2가 되기 전, 이 네 가지", [
    ("매주 모의고사 새 지문", "처음 보는 글을 시간 안에 읽는 힘"),
    ("어법 총정리 → '모두' 고르기", "문장마다 맞다 · 틀리다 이유까지"),
    ("어휘는 문맥으로", "문맥 낱말 문항 3개 · 11.3점"),
    ("고2 교과서 미리 보기", "대화문 · 본문을 방학에 한 번")]); cards.append(im)
im, d = base(12); contact(d, "학교마다 시험지를 따로 뜯어봅니다"); cards.append(im)
for i, im in enumerate(cards, 1): im.save(f"{OUT}/11-{i}.png")
print("ok", tot, len(cov), covp, len(miss), missp, agg(1), agg(2))
