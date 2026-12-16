# 옥현중 1·2학년 영어 기말 분석 합본 카드(11장). 사용: python3 blog/make_cards_analysis_okhyeon_all.py <폰트폴더> <출력폴더>
# 학년별 카드는 make_cards_analysis_okhyeon.py(중2)·okhyeon1.py(중1)에서 가져와 쪽 번호만 바꾼다.
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); FONT, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
T = 11
def grade(script, pmap, label):
    s = open(os.path.join(D, script)).read()
    s = s.replace("return _b(n, 8)", "return _b(PMAP.get(n, n), %d)" % T)
    s = s.replace('"시험 개요 · 어디서 나왔나"', '"%s 시험 개요"' % label)
    s = s.replace('"문항별 분석표"', '"%s 문항별 분석표"' % label)
    s = s.replace('"우리 자료와 맞대어 보니"', '"%s · 우리 자료와 맞대어 보니"' % label)
    s = s.split("for i, im in enumerate(cards, 1): im.save")[0]
    ns = {"__file__": os.path.join(D, script), "PMAP": pmap}
    argv = sys.argv; sys.argv = [script, FONT, OUT]; exec(s, ns); sys.argv = argv
    return ns
g2 = grade("make_cards_analysis_okhyeon.py", {2: 2, 4: 3, 5: 4}, "중2")
g1 = grade("make_cards_analysis_okhyeon1.py", {2: 5, 4: 6, 5: 7}, "중1")
c2, c1 = g2["cards"], g1["cards"]
H = g1  # 공통 도우미(base·cover·rows·contact·C·F 등)
_b, cover, rows, contact, C, F, W = H["_b"], H["cover"], H["rows"], H["contact"], H["C"], H["F"], H["W"]
NAVY, CORAL, GRAY, WHITE, SOFT, BLUE = H["NAVY"], H["CORAL"], H["GRAY"], H["WHITE"], H["SOFT"], H["BLUE"]
out = {}
im, d = _b(1, T); cover(d, "2026 2학기 기말 · 중1·중2", [("옥현중 영어", 0), ("기말고사", 0), ("분석", 1)], ["학년별 출제 · 적중 · 겨울방학까지"]); out[1] = im
out[2], out[3], out[4] = c2[1], c2[3], c2[4]
out[5], out[6], out[7] = c1[1], c1[3], c1[4]
# 8 학년 비교 표
im, d = _b(8, T); C(d, 95, "한눈에 보는 두 학년", F(58, "ExtraBold"), NAVY); C(d, 160, "객관식 26문항 100점 · 서술형 없음 (두 학년 모두)", F(30, "Regular"), GRAY)
R = [("", "중1", "중2"), ("범위", "동아 L7·L8", "동아 L7·L8"), ("따로 나온 문법", "6문항 22점", "5문항 20점"),
     ("More Reading", "1문항 4점", "4문항 16점"), ("교과서 밖 새 글", "1문항", "없음"),
     ("직접 적중", "8문항 32점", "11문항 43점"), ("지문·포인트 적중까지", "25 / 26", "26 / 26")]
y0, rh, x0, x1, x2 = 215, 92, 80, 470, 760
for i, (a, b, c) in enumerate(R):
    y = y0 + i*rh
    if i == 0: d.rounded_rectangle([x0, y, W-80, y+rh-10], radius=16, fill=NAVY)
    elif i % 2 == 0: d.rectangle([x0, y, W-80, y+rh-10], fill=SOFT)
    col = WHITE if i == 0 else NAVY
    d.text((x0+25, y+(rh-10)//2), a, font=F(30, "ExtraBold"), fill=col, anchor="lm")
    for xx, t in [(x1+70, b), (x2+70, c)]:
        hl = i >= 5
        d.text((xx+40, y+(rh-10)//2), t, font=F(32 if hl else 30, "ExtraBold" if hl else "Bold"), fill=(WHITE if i == 0 else (CORAL if hl else NAVY)), anchor="mm")
C(d, 900, "직접 적중 = 같은 지문(포인트) · 같은 유형 · 같은 정답 근거", F(28, "Bold"), NAVY)
C(d, 945, "중2는 학교 정답표와 대조 · 중1은 직접 풀어 근거 확인", F(26, "Regular"), GRAY); out[8] = im
im, d = _b(9, T); rows(d, "점수가 갈린 곳", "두 학년 공통: 문법은 '구별'에서 갈렸어요", [
    ("중2 · More Reading 2지문", "4문항 16점 · 본문만 보면 비는 곳"),
    ("중2 · 현재완료 · to부정사 용법", "각 5점 · 과거 표현·3용법 구별"),
    ("중1 · 맞는 문장 · 쓰임 같은 것", "5점 문항 5개 중 4개가 구별 문제"),
    ("중1 · 4형식 ↔ 3형식 전치사", "3문항 · give to / make for")]); out[9] = im
im, d = _b(10, T); rows(d, "겨울방학에 하는 것", "시험에서 갈린 곳이 그대로 방학 계획", [
    ("문법은 개념부터", "현재완료 · to부정사 3용법"),
    ("It 쓰임 · 4형식/3형식", "가주어 · 비인칭 · 전치사 to/for"),
    ("More Reading도 본문급", "직전대비 회차에 넣어요"),
    ("틀린 이유부터 찾기", "해석인지 개념인지 같이 확인")]); out[10] = im
im, d = _b(11, T); contact(d, "학교마다, 학년마다 시험지를 따로 뜯어봅니다"); out[11] = im
for k, im in out.items(): im.save(f"{OUT}/15-{k}.png")
print("ok", len(out))
