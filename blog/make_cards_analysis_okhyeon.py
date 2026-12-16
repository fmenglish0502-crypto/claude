# 옥현중 2학년 영어 기말 분석 카드 (그래프·표). 사용: python3 blog/make_cards_analysis_okhyeon.py <폰트폴더> <출력폴더>
# 숫자 출처: 문제 제작 세션 분석(2026-12-16, 26문항 전체, 학교 정답표와 대조). 직접 적중은 정정본 11문항(우신고와 같은 기준). 시험지 원문·정답·사진은 넣지 않는다.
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
 (1,"L8 어휘","어휘","어색한 낱말",3,"○"),(2,"L8 어휘","어휘","공통 빈칸",3,"○"),
 (3,"대화문","대화문","발화 의도",4,"○"),(4,"L8 본문","독해","답할 수 있는 것",4,"○"),
 (5,"L8 본문","독해","지칭·영영풀이",4,"○"),(6,"L8 본문","어법","수일치",4,"◎"),
 (7,"L8 본문","독해","불일치",3,"○"),(8,"L8 본문","어법","(a)(b)(c)",4,"◎"),
 (9,"독립 문법","어법","현재완료 모두",5,"◎"),(10,"L8 본문","독해","흐름 무관",4,"○"),
 (11,"L8 본문","독해","지칭",3,"◎"),(12,"대화문","대화문","불일치",4,"○"),
 (13,"독립 문법","어법","to부정사 주어",4,"○"),(14,"More Reading","독해","문장 삽입",4,"○"),
 (15,"More Reading","독해","일치 모두",5,"○"),(16,"독립 문법","어법","가주어 It",4,"◎"),
 (17,"L7 본문","어법","(A)(B)(C)",3,"◎"),(18,"독립 문법","어법","call A B",3,"○"),
 (19,"L7 본문","독해","답할 수 없는 것",5,"○"),(20,"L7 어휘","어휘","영영풀이",4,"◎"),
 (21,"More Reading","독해","순서",3,"○"),(22,"More Reading","독해","밑줄 의미",4,"◎"),
 (23,"L7 본문","어법","to부정사 용법",5,"◎"),(24,"L7 본문","어휘","hardly",3,"◎"),
 (25,"L7 본문","독해","불일치 개수",4,"◎"),(26,"독립 문법","어법","배열",4,"○"),
]
assert sum(q[4] for q in Q) == 100 and len(Q) == 26
assert sum(q[4] for q in Q if q[5] == "◎") == 43
GROUP = {"L7 본문": "교과서 본문", "L8 본문": "교과서 본문", "L7 어휘": "교과서 어휘", "L8 어휘": "교과서 어휘"}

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
im, d = base(1); cover(d, "2026 2학기 기말 · 중2", [("옥현중 영어", 0), ("기말고사", 0), ("분석", 1)], ["출처 · 영역 · 문항별 · 적중까지"]); cards.append(im)

im, d = base(2); title(d, "시험 개요 · 어디서 나왔나", "객관식 26문항 100점 · 서술형 없음")
for i, (big, small) in enumerate([("26문항", "객관식"), ("100점", "총점"), ("L7·L8", "동아 윤정미")]):
    x = 80 + i*320; d.rounded_rectangle([x, 205, x+280, 330], radius=22, fill=WHITE, outline=SOFT, width=3)
    d.text((x+140, 252), big, font=F(46, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((x+140, 302), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
a = agg(lambda q: GROUP.get(q[1], q[1]))
bars(d, 370, [(k, *a[k]) for k in ["교과서 본문", "독립 문법", "More Reading", "교과서 어휘", "대화문"]], BLUE, rowh=100)
C(d, 945, "본문 밖 More Reading 지문도 4문항(16점)", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(3); title(d, "영역별 비중", "100점 기준")
a = agg(lambda q: q[2])
bars(d, 215, [(k, *a[k]) for k in ["독해", "어법", "어휘", "대화문"]], CORAL, rowh=105)
d.rounded_rectangle([80, 680, W-80, 890], radius=22, fill=WHITE, outline=SOFT, width=3)
d.text((110, 722), "따로 나온 문법 5문항", font=F(30, "ExtraBold"), fill=CORAL, anchor="lm")
d.text((110, 775), "현재완료 · to부정사 주어 · 가주어 It", font=F(28, "Bold"), fill=NAVY, anchor="lm")
d.text((110, 820), "call A B · -thing + 형용사 + to부정사", font=F(28, "Bold"), fill=NAVY, anchor="lm")
d.text((110, 862), "본문 어법까지 합치면 어법만 9문항", font=F(26, "Regular"), fill=GRAY, anchor="lm")
C(d, 950, "어법이 독해만큼 큰 시험이었어요", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(4); title(d, "문항별 분석표", "◎ 직접 적중 · ○ 지문·포인트 적중")
MC = {"◎": CORAL, "○": BLUE}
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
C(d, 920, "범위 밖 지문 0 · 26문항 모두 다룬 지문·포인트", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(5); title(d, "우리 자료와 맞대어 보니", "객관식 26문항 기준")
nd = sum(1 for q in Q if q[5] == "◎"); x = 80; bw = W-160
for m, n in [("◎", nd), ("○", 26-nd)]:
    L = int(bw*n/26); d.rectangle([x, 215, x+L, 295], fill=MC[m])
    d.text((x+L//2, 255), str(n), font=F(36, "ExtraBold"), fill=WHITE, anchor="mm"); x += L
for i, (m, t) in enumerate([("◎", f"직접 적중 {nd}"), ("○", f"지문·포인트 적중 {26-nd}")]):
    xx = 80 + i*300; d.rectangle([xx, 320, xx+30, 350], fill=MC[m])
    d.text((xx+42, 335), t, font=F(26, "Bold"), fill=NAVY, anchor="lm")
for i, (big, small) in enumerate([(f"{nd}문항", "직접 적중 · 43점"), ("26 / 26", "지문·포인트 적중까지")]):
    xx = 80 + i*470; d.rounded_rectangle([xx, 390, xx+450, 560], radius=26, fill=WHITE, outline=CORAL if i == 0 else NAVY, width=5)
    d.text((xx+225, 450), big, font=F(64, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((xx+225, 520), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
y = 600
for t in ["어법 — 수일치 · calm/angrily · Fallas 3곳", "문법 — 현재완료 · 가주어 It · to부정사", "어휘 — take place 영영풀이 · hardly", "독해 — 지칭 · not only A but also B · 개수"]:
    d.ellipse([98, y-10, 118, y+10], fill=CORAL)
    d.text((145, y), t, font=F(30, "Bold"), fill=NAVY, anchor="lm"); y += 72
C(d, 945, "같은 지문 · 같은 유형 · 같은 정답 근거", F(30, "Bold"), NAVY); cards.append(im)

im, d = base(6); rows(d, "점수가 갈린 곳", "5점 문항과 처음 보기 어려운 곳", [
    ("More Reading 2지문", "4문항 16점 · 본문만 보면 비는 곳"),
    ("현재완료 '모두 고르기'", "5점 · 과거 표현과 구별"),
    ("to부정사 용법", "5점 · 명사·형용사·부사 구별"),
    ("'있는 대로 · 개수' 유형", "하나 찾고 멈추면 틀려요")]); cards.append(im)

im, d = base(7); rows(d, "다음 시험은 이렇게", "이번 시험에서 보인 것 + 저희가 더할 것", [
    ("More Reading도 본문처럼", "직전대비 회차에 넣어요"),
    ("문법은 개념부터", "현재완료 · to부정사 3용법 · It"),
    ("'모두 · 개수' 연습량 늘리기", "선지마다 맞다·틀리다 이유"),
    ("틀린 이유부터 찾기", "해석인지 개념인지 같이 확인")]); cards.append(im)

im, d = base(8); contact(d, "학교마다 시험지를 따로 뜯어봅니다"); cards.append(im)
for i, im in enumerate(cards, 1): im.save(f"{OUT}/13-{i}.png")
print("ok", agg(lambda q: GROUP.get(q[1], q[1])), agg(lambda q: q[2]))
