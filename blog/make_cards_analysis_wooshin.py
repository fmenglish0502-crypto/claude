# 우신고 1학년 영어 기말 분석 카드 (그래프·표). 사용: python3 blog/make_cards_analysis_wooshin.py <폰트폴더> <출력폴더>
# 숫자 출처: 문제 제작 세션 분석(2026-12-10, 30문항 전체). 시험지 원문·정답은 넣지 않는다.
import sys, os
src = open(os.path.join(os.path.dirname(__file__), "make_cards_2026-12.py")).read().split("POSTS = {")[0]
sys.argv = [sys.argv[0], sys.argv[1], sys.argv[2], "/nonexistent"]
exec(src)
OUT = sys.argv[2]; os.makedirs(OUT, exist_ok=True)
BLUE = "#3B5B9A"; LIGHT = "#E9EEF7"; GOLD = "#F2B544"

# (번호, 출처, 영역, 유형, 배점, 적중)  적중: ◎ 직접 / ○ 포인트 / △ 지문만 / × 미적중
Q = [
 (1,"교과서 대화문","대화문","대화 불일치",2.5,"×"),(2,"교과서 어휘","어휘","영영풀이",2.4,"◎"),
 (3,"교과서 대화문","대화문","대화 빈칸",2.5,"×"),(4,"교과서 어휘","어휘","영영풀이",2.4,"○"),
 (5,"교과서 본문","독해","빈칸",2.6,"◎"),(6,"교과서 본문","독해","주제",2.6,"○"),
 (7,"교과서 본문","어휘","문맥 낱말",2.9,"○"),(8,"교과서 본문","독해","불일치",2.8,"◎"),
 (9,"교과서 본문","독해","글의 목적",2.5,"△"),(10,"교과서 본문","어법","어법",2.7,"○"),
 (11,"교과서 본문","독해","빈칸",2.6,"◎"),(12,"교과서 본문","어휘","(A)(B)(C) 낱말",2.9,"○"),
 (13,"범위 밖","어법","어법",2.8,"×"),(14,"10월 모고","독해","요약문",2.7,"◎"),
 (15,"10월 모고","독해","밑줄 의미",2.8,"○"),(16,"10월 모고","독해","문장 삽입",2.9,"◎"),
 (17,"올림포스","독해","요약문",2.7,"◎"),(18,"올림포스","독해","제목",2.6,"○"),
 (19,"올림포스","독해","문장 삽입",2.8,"△"),(20,"올림포스","독해","불일치",2.5,"○"),
 (21,"올림포스","독해","밑줄 의미",2.9,"◎"),(22,"올림포스","어법","(A)(B)(C) 어법",2.9,"◎"),
 (23,"올림포스","독해","순서",2.4,"○"),(24,"올림포스","독해","요지",2.6,"○"),
 (25,"올림포스","독해","불일치",2.5,"◎"),(26,"올림포스","독해","요지",2.7,"○"),
 (27,"올림포스","독해","빈칸",2.4,"○"),(28,"올림포스","독해","주제",2.8,"○"),
 (29,"올림포스","어법","어법",2.7,"◎"),(30,"올림포스","독해","밑줄 의미",2.9,"◎"),
]
SQ = [("서1","교과서 본문","서술형","요약 영작",10,"○"),("서2-1","올림포스","서술형","배열(도치)",5,"△"),("서2-2","올림포스","서술형","해석",5,"○")]
obj = round(sum(q[4] for q in Q), 1); assert abs(obj-80) < 0.05, obj
ALL = Q + SQ

def agg(key, rows):
    r = {}
    for q in rows:
        k = q[key]; n, p = r.get(k, (0, 0)); r[k] = (n+1, round(p+q[4], 1))
    return r

def title(d, t, s):
    C(d, 95, t, F(58, "ExtraBold"), NAVY); C(d, 160, s, F(30, "Regular"), GRAY)

def bars(d, y0, rows, total, color, rowh=92):
    mx = max(p for _, _, p in rows); bx = 350; bw = 420
    for i, (lab, n, p) in enumerate(rows):
        y = y0 + i*rowh
        d.text((80, y+28), lab, font=fitf(d, lab, F(32, "ExtraBold"), 290), fill=NAVY, anchor="lm")
        d.text((80, y+64), f"{n}문항", font=F(24, "Regular"), fill=GRAY, anchor="lm")
        d.rounded_rectangle([bx, y+14, bx+bw, y+62], radius=12, fill=LIGHT)
        L = max(24, int(bw*p/mx)); d.rounded_rectangle([bx, y+14, bx+L, y+62], radius=12, fill=color)
        d.text((W-80, y+38), f"{p:g}점 · {round(100*p/total)}%", font=F(30, "ExtraBold"), fill=color, anchor="rm")

cards = []
# 1 표지
im, d = base(1); cover(d, "2026 2학기 기말 · 고1", [("우신고 영어", 0), ("기말고사", 0), ("분석", 1)], ["출처 · 영역 · 문항별 · 적중까지"]); cards.append(im)

# 2 시험 개요 + 출처별 배점
im, d = base(2); title(d, "시험 개요 · 어디서 나왔나", "객관식 30문항 80점 + 서술형 3문항 20점 = 100점")
for i, (big, small) in enumerate([("30문항", "객관식 80점"), ("3문항", "서술형 20점"), ("100점", "총점")]):
    x = 80 + i*320; d.rounded_rectangle([x, 205, x+280, 330], radius=22, fill=WHITE, outline=SOFT, width=3)
    d.text((x+140, 252), big, font=F(46, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((x+140, 302), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
order = ["올림포스", "교과서 본문", "10월 모고", "교과서 대화문", "교과서 어휘", "범위 밖"]
a = agg(1, ALL); rws = [(k, a[k][0], a[k][1]) for k in order]
bars(d, 360, rws, 100, BLUE, rowh=88)
C(d, 945, "부교재(올림포스)가 교과서 본문보다 많이 나왔어요", F(30, "Bold"), NAVY); cards.append(im)

# 3 영역별 비중
im, d = base(3); title(d, "영역별 비중", "100점 기준 · 서술형 포함")
order = ["독해", "서술형", "어휘", "어법", "대화문"]
a = agg(2, ALL); rws = [(k, a[k][0], a[k][1]) for k in order]
bars(d, 215, rws, 100, CORAL, rowh=100)
d.rounded_rectangle([80, 735, W-80, 900], radius=22, fill=WHITE, outline=SOFT, width=3)
d.text((110, 775), "어법 포인트", font=F(30, "ExtraBold"), fill=CORAL, anchor="lm")
d.text((110, 825), "분사구문 · 병렬 · 전치사+관계대명사 · 본동사 자리", font=F(28, "Bold"), fill=NAVY, anchor="lm")
d.text((110, 870), "서술형: 요약 영작 10 · 도치 배열 5 · 해석 5", font=F(26, "Regular"), fill=GRAY, anchor="lm")
C(d, 950, "독해가 중심 · 어법 4문항은 모두 2.7~2.9점", F(30, "Bold"), NAVY); cards.append(im)

# 4 문항별 분석표
im, d = base(4); title(d, "문항별 분석표", "◎ 직접 적중 · ○ 포인트 적중 · △ 지문만 · × 미적중")
MC = {"◎": CORAL, "○": BLUE, "△": GOLD, "×": GRAY}
def table(x0, rows, y0=200, rh=38, w=470):
    d.rectangle([x0, y0, x0+w, y0+rh], fill=NAVY)
    for t, xx in [("번호", 30), ("출처", 120), ("유형", 255), ("배점", 395), ("적중", 445)]:
        d.text((x0+xx, y0+rh//2), t, font=F(20, "ExtraBold"), fill=WHITE, anchor="mm")
    for i, (n, s, _, t, p, m) in enumerate(rows):
        y = y0 + rh*(i+1)
        if i % 2: d.rectangle([x0, y, x0+w, y+rh], fill=SOFT)
        d.text((x0+30, y+rh//2), str(n), font=F(20, "ExtraBold"), fill=NAVY, anchor="mm")
        d.text((x0+120, y+rh//2), s, font=fitf(d, s, F(19, "Bold"), 140), fill=NAVY, anchor="mm")
        d.text((x0+255, y+rh//2), t, font=fitf(d, t, F(19, "Regular"), 130), fill=NAVY, anchor="mm")
        d.text((x0+395, y+rh//2), f"{p:g}", font=F(19, "Bold"), fill=NAVY, anchor="mm")
        d.text((x0+445, y+rh//2), m, font=F(24, "ExtraBold"), fill=MC[m], anchor="mm")
table(55, Q[:15] + [SQ[0]]); table(555, Q[15:] + SQ[1:])
C(d, 935, "놓친 3문항: 교과서 대화문 2 · 범위 밖 편지글 1", F(30, "Bold"), NAVY); cards.append(im)

# 5 적중 분석
im, d = base(5); title(d, "우리 자료와 맞대어 보니", "객관식 30문항 기준")
cnt = {m: [q for q in Q if q[5] == m] for m in "◎○△×"}
lab = {"◎": "직접 적중", "○": "포인트 적중", "△": "지문만", "×": "미적중"}
x = 80; bw = W-160
for m in "◎○△×":
    n = len(cnt[m]); L = int(bw*n/30)
    d.rectangle([x, 215, x+L, 295], fill=MC[m])
    if n >= 2: d.text((x+L//2, 255), str(n), font=F(36, "ExtraBold"), fill=WHITE, anchor="mm")
    x += L
for i, m in enumerate("◎○△×"):
    xx = 80 + i*240; d.rectangle([xx, 320, xx+30, 350], fill=MC[m])
    d.text((xx+42, 335), f"{lab[m]} {len(cnt[m])}", font=F(26, "Bold"), fill=NAVY, anchor="lm")
for i, (big, small) in enumerate([("12문항", "직접 적중 · 같은 지문·유형·근거"), ("25 / 30", "포인트 적중까지")]):
    xx = 80 + i*470; d.rounded_rectangle([xx, 390, xx+450, 560], radius=26, fill=WHITE, outline=CORAL if i == 0 else NAVY, width=5)
    d.text((xx+225, 450), big, font=F(64, "ExtraBold"), fill=CORAL if i == 0 else NAVY, anchor="mm")
    d.text((xx+225, 520), small, font=F(26, "Bold"), fill=GRAY, anchor="mm")
y = 600
for t in ["영영풀이 — 단어 · 뜻풀이 · 오답 단어까지", "문장 삽입 — 주어진 문장 · 위치까지 같음", "어법 (A)(B)(C) — 두 자리가 연습한 그대로", "서술형 — 요약 영작 표현 · 해석 문장 그대로"]:
    d.ellipse([98, y-10, 118, y+10], fill=CORAL)
    d.text((145, y), t, font=F(30, "Bold"), fill=NAVY, anchor="lm"); y += 72
C(d, 945, "독해 지문은 범위 밖 1개 빼고 전부 다뤘어요", F(30, "Bold"), NAVY); cards.append(im)

# 6 다음 시험 준비
im, d = base(6); rows_ = [("부교재를 교과서만큼", "올림포스 14문항 · 18지문 중 15지문"), ("같은 지문, 다른 유형", "빈칸 · 요약 · 어법 다 대비"), ("어법은 '자리'로", "왜 이 형태인지 설명하기"), ("교과서 대화문까지", "이번에 놓친 부분, 다음엔 넣어요")]
rows(d, "다음 우신고 시험은", "이번 시험에서 보인 것 + 저희가 더할 것", rows_); cards.append(im)

# 7 상담
im, d = base(7); contact(d, "학교마다 시험지를 따로 뜯어봅니다"); cards.append(im)

for i, im in enumerate(cards, 1): im.save(f"{OUT}/10-{i}.png")
print("ok", obj, {k: v for k, v in agg(1, ALL).items()}, {k: v for k, v in agg(2, ALL).items()})
