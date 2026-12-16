# 옥현중 1학년 영어 기말 분석 카드 (그래프·표). 사용: python3 blog/make_cards_analysis_okhyeon1.py <폰트폴더> <출력폴더>
# 숫자 출처: 문제 제작 세션 분석(2026-12-16, 26문항 전체, 학교 정답표 오기 전 직접 풀어 근거 확인). 기준은 중2·우신고와 같음. 시험지 원문·정답·사진은 넣지 않는다.
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "make_cards_2026-12.py")).read().split("POSTS = {")[0]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/nonexistent"]
exec(src)
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
BLUE = "#3B5B9A"; LIGHT = "#E9EEF7"
_b = base
def base(n, total=None): return _b(n, 8)

# (번호, 출처, 영역, 유형, 배점, 적중)  ◎ 직접 적중 / ○ 지문·포인트 적중
Q = [
 (1,"교과서 어휘","어휘","영영풀이",4,"◎"),(2,"교과서 어휘","어휘","숙어 뜻",3,"○"),
 (3,"교과서 어휘","어휘","관계 다른 것",4,"○"),(4,"대화문","대화문","알맞은 응답",4,"○"),
 (5,"교과서 어휘","어휘","빈칸 안 맞는 말",4,"○"),(6,"독립 문법","어법","When 쓰임",3,"◎"),
 (7,"대화문","대화문","ⓐⓑⓒ 어법",4,"○"),(8,"대화문","대화문","내용 일치",3,"○"),
 (9,"대화문","대화문","어색한 대화",3,"○"),(10,"독립 문법","어법","맞는 문장만",5,"○"),
 (11,"교과서 어휘","어휘","post 다의어",4,"◎"),(12,"새 글","독해","글의 목적",4,"×"),
 (13,"독립 문법","어법","4형식 동사",3,"○"),(14,"독립 문법","어법","4형식 어순",4,"◎"),
 (15,"독립 문법","어법","비인칭 It",3,"◎"),(16,"L7 본문","어법","to부정사 용법",4,"◎"),
 (17,"L7 본문","어휘","order 의미",5,"○"),(18,"L7 본문","독해","불일치",3,"○"),
 (19,"L7 본문","어법","to부정사 같은 것",5,"◎"),(20,"L7 본문","독해","빈칸",3,"○"),
 (21,"독립 문법","어법","3형식 전치사",4,"○"),(22,"L8 본문","독해","교훈",4,"○"),
 (23,"L8 본문","어법","어법 어색",5,"◎"),(24,"L8 본문","독해","질문과 답",4,"○"),
 (25,"L8 본문","독해","요약 (A)(B)",4,"○"),(26,"More Reading","독해","빈칸",4,"○"),
]
assert sum(q[4] for q in Q) == 100 and len(Q) == 26, sum(q[4] for q in Q)
assert sum(q[4] for q in Q if q[5] == "◎") == 32
GROUP = {"L7 본문": "교과서 본문", "L8 본문": "교과서 본문"}

def agg(fn):
    r = {}
    for q in Q:
        k = fn(q); n, p = r.get(k, (0, 0)); r[k] = (n+1, p+q[4])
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
        d.text((W-80, y+38), f"{p}점", font=F(32, "ExtraBold"), fill=color, anchor="rm")

cards = []
im, d = base(1); cover(d, "2026 2학기 기말 · 중1", [("옥현중 영어", 0), ("기말고사", 0), ("분석", 1)], ["출처 · 영역 · 문항별 · 적중까지"]); cards.append(im)

im, d = base(2); title(d, "시험 개요 · 어디서 나왔나", "객관식 26문항 100점 · 서술형 없음")
for i, (big, small) in enumerate([("26문항", "객관식"), ("100점", "총점"), ("L7·L8", "동아 윤정미")]):
    x = 80 + i*320; d.rounded_rectangle([x, 205, x+280, 330], radius=22, fill=WHITE, outline=SOFT, width=3)
    d.text((x+140, 252), big, font=F(46, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((x+140, 302), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
a = agg(lambda q: GROUP.get(q[1], q[1]))
bars(d, 360, [(k, *a[k]) for k in ["교과서 본문", "독립 문법", "교과서 어휘", "대화문", "More Reading", "새 글"]], BLUE, rowh=92)
C(d, 945, "교과서 밖 새 글은 1문항(4점)뿐", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(3); title(d, "영역별 비중", "100점 기준")
a = agg(lambda q: q[2])
bars(d, 215, [(k, *a[k]) for k in ["어법", "독해", "어휘", "대화문"]], CORAL, rowh=105)
d.rounded_rectangle([80, 680, W-80, 890], radius=22, fill=WHITE, outline=SOFT, width=3)
d.text((110, 722), "따로 나온 문법 6문항", font=F(30, "ExtraBold"), fill=CORAL, anchor="lm")
d.text((110, 775), "When 쓰임 · 맞는 문장 고르기 · 비인칭 It", font=F(28, "Bold"), fill=NAVY, anchor="lm")
d.text((110, 820), "4형식 동사·어순 · 3형식 전치사(to/for)", font=F(28, "Bold"), fill=NAVY, anchor="lm")
d.text((110, 862), "본문 to부정사·어법까지 합치면 어법 9문항", font=F(26, "Regular"), fill=GRAY, anchor="lm")
C(d, 950, "어법이 제일 큰 영역이었어요", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(4); title(d, "문항별 분석표", "◎ 직접 적중 · ○ 지문·포인트 적중 · × 미적중")
MC = {"◎": CORAL, "○": BLUE, "×": GRAY}
def table(x0, rows_, y0=205, rh=46, w=470):
    d.rectangle([x0, y0, x0+w, y0+rh], fill=NAVY)
    for t, xx in [("번호", 30), ("출처", 125), ("유형", 270), ("배점", 395), ("적중", 445)]:
        d.text((x0+xx, y0+rh//2), t, font=F(21, "ExtraBold"), fill=WHITE, anchor="mm")
    for i, (n, s, _, t, p, m) in enumerate(rows_):
        y = y0 + rh*(i+1)
        if i % 2: d.rectangle([x0, y, x0+w, y+rh], fill=SOFT)
        d.text((x0+30, y+rh//2), str(n), font=F(21, "ExtraBold"), fill=NAVY, anchor="mm")
        d.text((x0+125, y+rh//2), s, font=fitf(d, s, F(20, "Bold"), 135), fill=NAVY, anchor="mm")
        d.text((x0+270, y+rh//2), t, font=fitf(d, t, F(20, "Regular"), 145), fill=NAVY, anchor="mm")
        d.text((x0+395, y+rh//2), str(p), font=F(20, "Bold"), fill=NAVY, anchor="mm")
        d.text((x0+445, y+rh//2), m, font=F(26, "ExtraBold"), fill=MC[m], anchor="mm")
table(55, Q[:13]); table(555, Q[13:])
C(d, 920, "놓친 1문항: 교과서 밖 새 글(스마트폰 설문)", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(5); title(d, "우리 자료와 맞대어 보니", "객관식 26문항 기준")
nd = sum(1 for q in Q if q[5] == "◎"); nx = sum(1 for q in Q if q[5] == "×"); x = 80; bw = W-160
for m, n in [("◎", nd), ("○", 26-nd-nx), ("×", nx)]:
    L = int(bw*n/26); d.rectangle([x, 215, x+L, 295], fill=MC[m])
    if n >= 2: d.text((x+L//2, 255), str(n), font=F(36, "ExtraBold"), fill=WHITE, anchor="mm")
    x += L
for i, (m, t) in enumerate([("◎", f"직접 적중 {nd}"), ("○", f"지문·포인트 적중 {26-nd-nx}"), ("×", f"미적중 {nx}")]):
    xx = 80 + i*320; d.rectangle([xx, 320, xx+30, 350], fill=MC[m])
    d.text((xx+42, 335), t, font=F(26, "Bold"), fill=NAVY, anchor="lm")
for i, (big, small) in enumerate([(f"{nd}문항", "직접 적중 · 32점"), ("25 / 26", "지문·포인트 적중까지")]):
    xx = 80 + i*470; d.rounded_rectangle([xx, 390, xx+450, 560], radius=26, fill=WHITE, outline=CORAL if i == 0 else NAVY, width=5)
    d.text((xx+225, 450), big, font=F(64, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((xx+225, 520), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
y = 600
for t in ["어휘 — 영영풀이 · post 다의어", "문법 — When 쓰임 · 4형식 어순 · 비인칭 It", "to부정사 — 용법 · 쓰임 같은 것끼리", "Goldilocks 어법 — 같은 문장 그대로"]:
    d.ellipse([98, y-10, 118, y+10], fill=CORAL)
    d.text((145, y), t, font=F(30, "Bold"), fill=NAVY, anchor="lm"); y += 72
C(d, 945, "같은 지문 · 같은 유형 · 같은 정답 근거", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(6); rows(d, "점수가 갈린 곳", "5점 문항 5개 중 4개가 문법·용법 구별", [
    ("맞는 문장만 고르기", "5점 · 문법 여러 개를 한 번에"),
    ("to부정사 쓰임 · order 의미", "5점 · 같은 모양, 다른 쓰임"),
    ("4형식 ↔ 3형식 전치사", "3문항 · give to / make for"),
    ("교과서 밖 새 글", "1문항 · 처음 보는 글 읽기")]); cards.append(im)

im, d = base(7); rows(d, "다음 시험은 이렇게", "이번 시험에서 보인 것 + 저희가 더할 것", [
    ("문법은 개념부터", "4형식·3형식 · to부정사 3용법 · It"),
    ("같은 단어, 다른 쓰임", "order · post · When 구별"),
    ("처음 보는 글 읽기", "교과서 밖 짧은 글 꾸준히"),
    ("틀린 이유부터 찾기", "해석인지 개념인지 같이 확인")]); cards.append(im)

im, d = base(8); contact(d, "학교마다 시험지를 따로 뜯어봅니다"); cards.append(im)
for i, im in enumerate(cards, 1): im.save(f"{OUT}/14-{i}.png")
print("ok", agg(lambda q: GROUP.get(q[1], q[1])), agg(lambda q: q[2]))
