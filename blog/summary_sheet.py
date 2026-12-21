# 학교 시험 분석 '한 장 요약 분석표' (1080x1560). 분석 글 맨 앞에 넣는다.
# 다른 카드 스크립트에서: from summary_sheet import make
# Q 행 형식: (번호, 출처, 영역, 유형, 배점, 적중)  적중: ◎ 직접 / ○ 포인트 / △ 지문만 / × 미적중
import os
from PIL import Image, ImageDraw, ImageFont

BG = "#FBF7F0"; NAVY = "#1F2A44"; CORAL = "#E8664A"; SOFT = "#F1E6D6"; GRAY = "#6B7280"; WHITE = "#FFFFFF"; LINE = "#E6DCCB"
AREA_COL = {"독해": "#2F4A80", "어법": "#E8664A", "어휘": "#F2B544", "대화문": "#9AA3B2", "서술형": "#4E9A7A"}
HIT_TXT = {"◎": "직접", "○": "포인트", "△": "지문만", "×": "미적중"}

def make(fd, out, school, exam, sub, Q, key_items, src_order=None, note=""):
    def F(sz, w="Bold"): return ImageFont.truetype(os.path.join(fd, f"NanumGothic{'' if w == 'Regular' else w}.ttf"), sz)
    W, H = 1080, 1560
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    def card(x0, y0, x1, y1): d.rounded_rectangle([x0, y0, x1, y1], 22, fill=WHITE, outline=LINE, width=2)
    def label(x, y, t): d.text((x, y), t, font=F(30, "ExtraBold"), fill=NAVY)

    # 머리
    d.rounded_rectangle([60, 50, 330, 100], 25, fill=NAVY)
    d.text((195, 75), "에프엠 시험 분석", font=F(26), fill=WHITE, anchor="mm")
    d.text((350, 75), exam, font=F(26, "Regular"), fill=GRAY, anchor="lm")
    d.text((60, 125), school, font=F(64, "ExtraBold"), fill=NAVY)
    d.text((60, 210), "한 장 요약 분석표", font=F(64, "ExtraBold"), fill=CORAL)
    d.text((60, 300), sub, font=F(28, "Regular"), fill=GRAY)
    d.line([60, 350, W-60, 350], fill=NAVY, width=3)

    # 숫자 칸 4개
    tot = round(sum(q[4] for q in Q), 1)
    sv = [q for q in Q if q[2] == "서술형"]; mx = max(Q, key=lambda q: q[4])
    direct = [q for q in Q if q[5] == "◎"]; point = [q for q in Q if q[5] in "◎○"]
    def fmt(x): return f"{x:g}"
    tiles = [("전체 문항", f"{len(Q)}문항", f"총 {fmt(tot)}점"),
             ("서술형", f"{fmt(round(sum(q[4] for q in sv),1))}점" if sv else "없음", f"{len(sv)}문항" if sv else "전 문항 선택형"),
             ("최고 배점", f"{fmt(mx[4])}점", (f"{mx[0]}번 · {mx[3]}" if sum(q[4] == mx[4] for q in Q) == 1 else f"{fmt(mx[4])}점 문항 {sum(q[4] == mx[4] for q in Q)}개")),
             ("직접 적중", f"{len(direct)}문항", f"포인트까지 {len(point)} / {len(Q)}")]
    tw = (W - 120 - 3*20) // 4
    for i, (k, v, s) in enumerate(tiles):
        x0 = 60 + i*(tw+20); card(x0, 375, x0+tw, 535)
        d.text((x0+22, 398), k, font=F(24, "Regular"), fill=GRAY)
        d.text((x0+22, 432), v, font=F(46, "ExtraBold"), fill=CORAL if i == 3 else NAVY)
        d.text((x0+22, 497), s, font=F(21, "Regular"), fill=GRAY)

    # 문항 맵
    card(60, 560, W-60, 905); label(90, 580, "한눈에 보는 문항 맵")
    d.text((W-90, 592), "칸 = 번호 · 배점  |  ★ 직접 적중", font=F(21, "Regular"), fill=GRAY, anchor="ra")
    cols = 10; gap = 8; cw = (W - 180 - (cols-1)*gap) // cols
    rows_n = (len(Q) + cols - 1) // cols; ch = min(62, (230 - (rows_n-1)*gap) // rows_n)
    for i, q in enumerate(Q):
        r, c = divmod(i, cols); x0 = 90 + c*(cw+gap); y0 = 632 + r*(ch+gap)
        col = AREA_COL.get(q[2], GRAY)
        d.rounded_rectangle([x0, y0, x0+cw, y0+ch], 8, fill=col)
        tc = NAVY if q[2] == "어휘" else WHITE
        d.text((x0+cw//2, y0+ch//2-10), str(q[0]), font=F(22 if len(str(q[0])) < 4 else 17, "ExtraBold"), fill=tc, anchor="mm")
        d.text((x0+cw//2, y0+ch//2+14), fmt(q[4]), font=F(16, "Regular"), fill=tc, anchor="mm")
        if q[5] == "◎": d.text((x0+cw-6, y0+3), "★", font=F(16), fill=tc, anchor="ra")
    lx = 90; ly = 872
    for a in [a for a in AREA_COL if any(q[2] == a for q in Q)]:
        d.rounded_rectangle([lx, ly, lx+22, ly+22], 5, fill=AREA_COL[a]); d.text((lx+30, ly+11), a, font=F(22, "Regular"), fill=NAVY, anchor="lm")
        lx += 40 + int(d.textlength(a, font=F(22, "Regular"))) + 24

    # 출처별 배점 | 유형 빈도
    half = (W - 140) // 2
    card(60, 930, 60+half, 1235); label(90, 950, "출처별 배점")
    src = {}
    for q in Q: n, p = src.get(q[1], (0, 0)); src[q[1]] = (n+1, round(p+q[4], 1))
    keys = src_order or sorted(src, key=lambda k: -src[k][1]); keys = [k for k in keys if k in src][:6]
    mp = max(src[k][1] for k in keys); y = 1005
    for k in keys:
        n, p = src[k]
        d.text((90, y+18), k, font=F(21), fill=NAVY, anchor="lm")
        bx = 250; bw = half - 270 - 110
        d.rounded_rectangle([bx, y+6, bx+bw, y+30], 12, fill=SOFT)
        d.rounded_rectangle([bx, y+6, bx+max(24, int(bw*p/mp)), y+30], 12, fill=NAVY)
        d.text((60+half-24, y+18), f"{n}문항 · {fmt(p)}점", font=F(19), fill=NAVY, anchor="rm"); y += 37
    x0 = 80 + half; card(x0, 930, W-60, 1235); label(x0+30, 950, "많이 나온 유형")
    ty = {}
    for q in Q: n, p = ty.get(q[3], (0, 0)); ty[q[3]] = (n+1, round(p+q[4], 1))
    tk = sorted(ty, key=lambda k: (-ty[k][0], -ty[k][1]))[:6]; mn = max(ty[k][0] for k in tk); y = 1005
    for k in tk:
        n, p = ty[k]
        d.text((x0+30, y+18), k, font=F(21), fill=NAVY, anchor="lm")
        bx = x0+210; bw = half - 210 - 110
        d.line([bx, y+18, bx+bw, y+18], fill=SOFT, width=4)
        ex = bx + int(bw*n/mn); d.line([bx, y+18, ex, y+18], fill=CORAL, width=4); d.ellipse([ex-9, y+9, ex+9, y+27], fill=CORAL)
        d.text((W-84, y+18), f"{n}문항", font=F(21), fill=NAVY, anchor="rm"); y += 37

    # 핵심 문항
    card(60, 1258, W-60, 1460); label(90, 1280, "점수가 갈린 핵심 문항")
    y = 1322
    for tag, head, body in key_items[:2]:
        d.rounded_rectangle([90, y, 90+150, y+40], 20, fill=CORAL if "미적중" in tag or "갈린" in tag else NAVY)
        d.text((165, y+20), tag, font=F(20), fill=WHITE, anchor="mm")
        d.text((260, y+2), head, font=F(26, "ExtraBold"), fill=NAVY)
        d.text((260, y+36), body, font=F(20, "Regular"), fill=GRAY); y += 64
    # 바닥
    if note: d.text((W//2, 1478), note, font=F(19, "Regular"), fill=GRAY, anchor="mm")
    d.rectangle([0, H-60, W, H], fill=NAVY)
    d.text((W//2, H-30), "무거동영어학원 에프엠영어 · 시험지 원문·정답은 싣지 않아요", font=F(24), fill=WHITE, anchor="mm")
    im.save(out); return out
