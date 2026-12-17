# 문수고 1학년 공통영어2 기말 분석 카드(9장). 사용: python3 blog/make_cards_analysis_munsu.py <폰트폴더> <출력폴더>
# 숫자는 문제 제작 세션 인계(12-17) 확정본. 시험지 사진·문항 원문·정답 번호·학생 점수는 쓰지 않는다.
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); FONT, OUT = sys.argv[1], sys.argv[2]; os.makedirs(OUT, exist_ok=True)
src = open(os.path.join(D, "make_cards_2026-12.py")).read().split("POSTS = {")[0]
sys.argv = [sys.argv[0], FONT, OUT, OUT]; exec(src)
T = 9; BLUE = "#3B5B9A"
_b = base
def base(n, total=None): return _b(n, T)
def bars(d, y0, items, maxv, rowh=100, unit=""):
    bx, bw = 380, 340
    for i, (lab, v, txt, col) in enumerate(items):
        y = y0 + i*rowh
        d.text((80, y+30), lab, font=fitf(d, lab, F(32, "ExtraBold"), 300), fill=NAVY, anchor="lm")
        d.rounded_rectangle([bx, y+5, bx+bw, y+55], radius=12, fill=SOFT)
        d.rounded_rectangle([bx, y+5, bx+max(24, int(bw*v/maxv)), y+55], radius=12, fill=col)
        d.text((W-80, y+30), txt, font=F(30, "ExtraBold"), fill=col, anchor="rm")
out = {}
im, d = base(1); cover(d, "2026 2학기 기말 · 고1 공통영어2", [("문수고 영어", 0), ("기말고사", 0), ("분석", 1)], ["범위는 다 봤는데, 왜 어려웠을까"]); out[1] = im
im, d = base(2); C(d, 95, "시험 한눈에", F(60, "ExtraBold"), NAVY); C(d, 160, "13쪽 · 선택형 30문항 · 100점 · 서술형 없음", F(30, "Regular"), GRAY)
bars(d, 230, [("교과서 3·4과", 14, "14문항", BLUE), ("Further Reading", 2, "2문항", BLUE), ("독립 문장 어법", 2, "2문항", BLUE),
              ("범위 밖 새 지문", 1, "1문항", GRAY), ("10월 고1 모의고사", 11, "11문항", CORAL)], 14, rowh=105)
d.rounded_rectangle([80, 775, W-80, 900], radius=22, fill=WHITE, outline=SOFT, width=3)
C(d, 815, "모의고사 9지문 11문항 = 37.6점", F(34, "ExtraBold"), CORAL)
C(d, 865, "함축 · 추론 · 삽입 · 요약 · 개요 — 고난도 유형만", F(28, "Bold"), NAVY)
C(d, 950, "교과서 비상 3·4과 + Further Reading(김환기)", F(26, "Regular"), GRAY); out[2] = im
im, d = base(3); C(d, 95, "우리 자료와 맞대어 보니", F(58, "ExtraBold"), NAVY); C(d, 160, "선택형 30문항 기준", F(30, "Regular"), GRAY)
bars(d, 240, [("직접 적중", 10, "10문항 · 32.6점", CORAL), ("포인트 적중까지", 29, "29문항 · 96점", BLUE), ("미적중", 1, "1문항 · 4점", GRAY)], 30, rowh=125)
d.rounded_rectangle([80, 640, W-80, 900], radius=22, fill=WHITE, outline=SOFT, width=3)
for i, (t, c) in enumerate([("직접 적중 = 같은 지문 · 같은 유형 · 같은 정답 근거", NAVY), ("포인트 적중 = 같은 지문·포인트를 다른 형태로", NAVY),
                            ("미적중 = 범위 밖 새 지문 1문항", GRAY), ("정답은 학원이 직접 풀어 확인했어요", GRAY)]):
    d.text((115, 690+i*58), t, font=F(29, "Bold"), fill=c, anchor="lm")
C(d, 950, "수업에서 안 다룬 교과서·모고 지문은 없었어요", F(28, "Bold"), CORAL); out[3] = im
im, d = base(4); rows(d, "이렇게 맞았어요", "직접 적중 대표 사례", [
    ("김환기 단락 어법", "학교가 밑줄 그은 두 자리 = 우리 문항 같은 자리"),
    ("Further Reading 불일치", "정답 근거가 우리 해설에 거의 그대로"),
    ("반 고흐·호퍼 '있는 대로'", "같은 지문 · 같은 형식으로 미리 풀어봄"),
    ("모고 요약문 · 빈칸", "히드라·웹 디자인 — 정답 근거가 같았어요")], numbered=False); out[4] = im
im, d = base(5); rows(d, "그런데 왜 어려웠을까", "다섯 가지 이유", [
    ("'있는 대로 고르기' 5문항", "16.7점 · 하나만 잘못 봐도 0점"),
    ("본문을 그대로 안 냈어요", "한 단어씩 비틀어서 다시 물음"),
    ("완료형이 줄줄이 4문항", "14.8점 · have p.p.가 흔들리면 다 무너짐"),
    ("모고 11문항 전부 고난도", "37.6점 · 개요·도표 적용 처음 보는 형식"),
    ("분량과 시간", "13쪽 30문항 · 모고가 뒤쪽에 몰림")]); out[5] = im
im, d = base(6); rows(d, "본문을 이렇게 비틀었어요", "외운 '모양'만으로는 못 푸는 시험", [
    ("분사 바꾸기", "filled → filling"),
    ("관계사 중복", "where … in 으로 바꿔 함정"),
    ("수동 완료 → 능동 완료", "같은 문장을 태만 바꿔서"),
    ("반대 뜻 낱말 · 없던 연결어", "문맥 낱말 · 문장 삽입 함정")], numbered=False); out[6] = im
im, d = base(7); C(d, 100, "무엇이 부족했나", F(60, "ExtraBold"), NAVY); C(d, 165, "학생 쪽도, 학원 쪽도 솔직하게", F(30, "Regular"), GRAY)
for x0, head, items, col in [(70, "학생", ["문장을 모양으로만 외움", "완료 개념이 약함", "'모두 고르기'를 감으로", "고난도 실전 시간 부족"], NAVY),
                             (W//2+10, "학원", ["원문 중심 OX·정리", "변형 문장 판별 부족", "개요·도표 형식 없었음", "독립·새 지문 어법 세트 부족"], CORAL)]:
    w = W//2-80
    d.rounded_rectangle([x0, 220, x0+w, 900], radius=26, fill=WHITE, outline=col, width=4)
    d.rounded_rectangle([x0, 220, x0+w, 310], radius=26, fill=col); d.rectangle([x0, 280, x0+w, 310], fill=col)
    d.text((x0+w//2, 265), head, font=F(40, "ExtraBold"), fill=WHITE, anchor="mm")
    for i, t in enumerate(items):
        d.text((x0+30, 380+i*130), "• " + t, font=fitf(d, "• " + t, F(30, "Bold"), w-50), fill=NAVY, anchor="lm")
C(d, 950, "적중이 높다고 준비가 충분했던 건 아니에요", F(28, "Bold"), CORAL); out[7] = im
im, d = base(8); rows(d, "겨울방학, 이렇게 바꿔요", "부족했던 곳이 그대로 방학 계획", [
    ("완료 개념부터 다시", "현재완료 → 과거완료 → 완료부정사 → 가정법"),
    ("변형 어법 훈련", "원문 vs 변형본 O/X + 근거 쓰기"),
    ("모고 실전 시간 훈련", "고난도 11문항 세트 · 개요·도표·함축"),
    ("처음 보는 지문 대응", "범위 밖 지문 (A)(B)(C) 어법")]); out[8] = im
im, d = base(9); contact(d, "바뀐 문장 앞에서도 흔들리지 않게"); out[9] = im
for k, im in out.items(): im.save(f"{OUT}/16-{k}.png")
print("ok", len(out))
