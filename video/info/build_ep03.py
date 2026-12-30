"""[정보] 3편 「호르무즈 해협은 왜 아직 막혀 있나」 HyperFrames 프로젝트 만들기.

사용법: python3 build_ep01.py <작업폴더>
  <작업폴더>/voice/timing.json, <id>.wav  (tts_lines.py 결과)
  <작업폴더>/map.json                     (지도 경로)
  결과: <작업폴더>/proj/index.html + assets, <작업폴더>/narration.wav, <작업폴더>/cues.json
"""
import json
import os
import re
import shutil
import subprocess
import sys

WORK = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
GSAP = sys.argv[2] if len(sys.argv) > 2 else os.path.join(WORK, "..", "tools", "node_modules", "gsap", "dist", "gsap.min.js")
PROJ = os.path.join(WORK, "proj")
os.makedirs(os.path.join(PROJ, "assets", "fonts"), exist_ok=True)
for f in ("NanumGothicBold.ttf", "NanumGothicExtraBold.ttf"):
    shutil.copy(os.path.join(WORK, "fonts", f), os.path.join(PROJ, "assets", "fonts", f))  # TSI 표 지운 글꼴
shutil.copy(GSAP, os.path.join(PROJ, "assets", "gsap.min.js"))

timing = json.load(open(os.path.join(WORK, "voice", "timing.json"), encoding="utf-8"))
MAP = json.load(open(os.path.join(WORK, "map.json")))
GAP, LEAD, TAIL = 0.12, 0.2, 1.2  # 12-04 피드백 "속도감 없음" → 줄 사이 간격 줄임

# ── 해설 이어 붙이기 + 장면 시간표 ──
t = LEAD
cue = {}
parts = []
for i, ln in enumerate(timing):
    cue[ln["id"]] = (round(t, 3), ln["dur"])
    parts.append((t, os.path.join(WORK, "voice", ln["id"] + ".wav")))
    t += ln["dur"] + GAP
TOTAL = round(t - GAP + TAIL, 2)
inputs, filt = [], []
for k, (st, p) in enumerate(parts):
    inputs += ["-i", p]
    filt.append(f"[{k}]adelay={int(st * 1000)}|{int(st * 1000)}[a{k}]")
mix = "".join(f"[a{k}]" for k in range(len(parts)))
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                ";".join(filt) + f";{mix}amix=inputs={len(parts)}:normalize=0,apad,atrim=0:{TOTAL}",
                "-ac", "1", "-ar", "44100", os.path.join(WORK, "narration.wav")], check=True)
json.dump({"total": TOTAL, "cue": cue}, open(os.path.join(WORK, "cues.json"), "w"), indent=1)

# ── 자막: 문장부호로 나눠 글자 수 비율로 시간 배분 ──
KEY = ["33km", "3km", "2천만 배럴", "20%", "80척", "3척", "5척", "7가지", "48시간", "69%", "48%", "1200km", "1853원", "29주", "91%",
       "아홉 달", "기뢰", "주장", "양보", "호르무즈", "얀부", "두바이유", "AP", "3명"]


def chunks(text):
    # 12-30 고침: 14자에서 딱 자르면 끝에 "다." "?" 같은 한두 글자만 다음 자막으로 넘어가던 문제 → 띄어쓰기 기준으로 고르게 나누고, 짧은 꼬리는 앞에 붙임
    bits = [b.strip() for b in re.split(r"(?<=[.,?!])\s+", text) if b.strip()]
    out = []
    for b in bits:
        n = -(-len(b) // 14)
        while n > 1:
            sp = [i for i, ch in enumerate(b) if ch == " "]
            if not sp:
                break
            cut = min(sp, key=lambda i: abs(i - len(b) / n))
            if cut < 4 or len(b) - cut < 4:
                break
            out.append(b[:cut].strip())
            b = b[cut:].strip()
            n -= 1
        out.append(b)
    res = []
    for c in out:
        if res and len(c) <= 4 and len(res[-1]) + len(c) <= 18 and res[-1][-1] not in ".,?!":
            res[-1] = res[-1] + ("" if c[0] in ".,?!" else " ") + c
        else:
            res.append(c)
    return res


def hl(s):
    s = s.replace("&", "&amp;").replace("<", "&lt;")
    for k in sorted(KEY, key=len, reverse=True):
        if k in s:
            s = s.replace(k, f"<b>{k}</b>", 1)
            break
    return s


caps_html, caps_js = [], []
n = 0
for ln in timing:
    st, du = cue[ln["id"]]
    cs = chunks(ln["text"])
    tot = sum(len(c) for c in cs)
    tt = st
    for c in cs:
        d = du * len(c) / tot
        n += 1
        cid = f"cap{n}"
        caps_html.append(f'<div id="{cid}" class="cap">{hl(c)}</div>')
        caps_js.append(f'tl.fromTo("#{cid}",{{autoAlpha:0,y:18}},{{autoAlpha:1,y:0,duration:0.12,ease:"power2.out"}},{tt:.3f});'
                       f'tl.set("#{cid}",{{autoAlpha:0}},{tt + d - 0.02:.3f});')
        tt += d

# ── 장면 그래픽 ──
H, J = [], []  # html, js
WHOOSH = []  # 장면 바뀔 때 휙 소리 시각
P = MAP["pts"]


def T(sid, off=0.0):
    return round(cue[sid][0] + off, 3)


def E(sid):
    return round(cue[sid][0] + cue[sid][1], 3)


def frag(sid, html, end=None):
    """장면 묶음: 장면 시작에 나타나고 다음 장면 시작 직전에 사라짐."""
    H.append(f'<div id="g_{sid}" class="grp">{html}</div>')
    a = T(sid) - 0.05
    b = end if end is not None else E(sid) + GAP
    J.append(f'tl.fromTo("#g_{sid}",{{autoAlpha:0,scale:1.06,y:24}},{{autoAlpha:1,scale:1,y:0,duration:0.18,ease:"power3.out"}},{a});'
             f'tl.to("#g_{sid}",{{autoAlpha:0,scale:0.97,duration:0.12}},{b - 0.12:.3f});')
    WHOOSH.append(round(max(a, 0), 3))


def pop(sel, at, d=0.45, frm="scale:0.6", ease="back.out(1.8)"):
    J.append(f'tl.fromTo("{sel}",{{autoAlpha:0,{frm}}},{{autoAlpha:1,scale:1,x:0,y:0,duration:{d},ease:"{ease}"}},{at:.3f});')


def count(sel, at, a, b, d=1.3, fmt="n"):
    J.append(f'(function(){{var o={{v:{a}}},el=document.querySelector("{sel}");'
             f'tl.fromTo(o,{{v:{a}}},{{v:{b},duration:{d},ease:"power2.out",onUpdate:function(){{el.textContent=F_{fmt}(o.v)}}}},{at:.3f});}})();')


def cam(at, cx, cy, s, d=1.2, ease="power2.inOut"):
    # 지도 무대(1080 x 900, 위쪽 260부터)의 가운데(540, 640)에 (cx,cy)가 오게
    J.append(f'tl.to("#map",{{x:{540 - cx * s:.1f},y:{450 - cy * s:.1f},scale:{s},duration:{d},ease:"{ease}"}},{at:.3f});')


def arrow(aid, x1, y1, x2, y2, color, bend=-120, w=10):
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + bend
    return (f'<path id="{aid}" d="M{x1:.0f},{y1:.0f} Q{mx:.0f},{my:.0f} {x2:.0f},{y2:.0f}" fill="none" stroke="{color}" '
            f'stroke-width="{w}" stroke-linecap="round" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110" '
            f'/>')


def draw(sel, at, d=0.9):
    J.append(f'tl.fromTo("{sel}",{{strokeDashoffset:110}},{{strokeDashoffset:0,duration:{d},ease:"power2.inOut"}},{at:.3f});')



R = MAP["routes"]
HZ, FUJ = P["HORMUZ"], P["FUJ"]


def mapon(sid, cx, cy, s, off=-0.1):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.3}},{T(sid) + off:.3f});')
    cam(T(sid), cx, cy, s, 0.05)


def mapoff(sid):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.25}},{E(sid):.3f});')


def mpath(pid, d, color, w, dash=False):
    extra = ' stroke-dasharray="100 120" stroke-dashoffset="110"'
    return (f'<path id="{pid}" d="{d}" fill="none" stroke="{color}" stroke-width="{w}" stroke-linecap="round" '
            f'stroke-linejoin="round" pathLength="100"{extra} opacity="0"/>')


def show(sel, at):
    J.append(f'tl.set("{sel}",{{opacity:1}},{at:.3f});')


def hide(sel, at):
    J.append(f'tl.to("{sel}",{{opacity:0,duration:0.2}},{at:.3f});')


map_over = "".join([
    mpath("r_in", R["laneIn"], "#FFD23F", 1.6), mpath("r_out", R["laneOut"], "#FFD23F", 1.6),
    mpath("r_oman", R["oman"], "#4DA3FF", 2.2),
    mpath("r_pipe", R["pipe"], "#FFD23F", 14), mpath("r_red", R["red"], "#5de08a", 14),
    mpath("r_sea", R["sea"], "#5de08a", 14), mpath("r_gulf", R["gulf"], "#FF4D5E", 14),
])
fires = "".join(f'<text id="fi{i}" x="{P["F%d" % i][0]}" y="{P["F%d" % i][1] + 2}" class="fire">🔥</text>' for i in range(1, 6))
pins = (fires +
        f'<g transform="translate({HZ[0]},{HZ[1]})"><g id="pinHZ"><circle r="9" fill="none" stroke="#FFD23F" stroke-width="1.6"/></g></g>'
        f'<g transform="translate({FUJ[0] + 4},{FUJ[1]})"><g id="pinFUJ"><text class="warn" text-anchor="middle" y="4">⚠️</text></g></g>'
        f'<g transform="translate({P["YANBU"][0]},{P["YANBU"][1]})"><g id="pinYB"><circle r="14" fill="#5de08a"/><text y="-30" text-anchor="middle" class="mlab">얀부</text></g></g>'
        f'<g transform="translate({P["KR"][0]},{P["KR"][1]})"><g id="pinKR"><circle r="16" fill="#4DA3FF"/><text y="-34" text-anchor="middle" class="mlab">한국</text></g></g>'
        f'<text id="xHZ" x="{HZ[0]}" y="{HZ[1] + 22}" text-anchor="middle" class="xm">✕</text>'
        f'<text id="lbIR" x="{P["IR"][0]}" y="{P["IR"][1]}" text-anchor="middle" class="clab2">이란</text>'
        f'<text id="lbOM" x="{P["OM"][0]}" y="{P["OM"][1]}" text-anchor="middle" class="clab2">오만</text>'
        f'<text id="lbSA" x="{P["SA"][0]}" y="{P["SA"][1]}" text-anchor="middle" class="clab2">사우디</text>')
GULF = (860, 730)

# s01 : 걸프 → 해협 확대
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.4}},{T("s01")});')
cam(T("s01"), GULF[0], GULF[1], 1.5, 0.05)
J.append(f'tl.fromTo(".clab2",{{opacity:0}},{{opacity:1,duration:0.4}},{T("s01", 0.2)});')
J.append(f'tl.to("#hlIR",{{fill:"#FF7A45",fillOpacity:0.55,duration:0.8}},{T("s01", 0.4)});')
cam(T("s01", 1.0), HZ[0], HZ[1], 5.2, 2.4, "power3.inOut")
J.append(f'tl.to(".clab2",{{opacity:0,duration:0.3}},{T("s01", 1.2)});')
pop("#pinHZ", T("s01", 3.0))
frag("s01", '<div class="tag yel" id="tg01">폭 33km</div><div class="pill red" id="p01">호르무즈 해협</div>')
pop("#tg01", T("s01", 1.8), 0.35, "scale:2", "power4.out"); pop("#p01", T("s01", 3.4))
mapoff("s01")

# s02 : 20% 고리 + 2천만 배럴
frag("s02", '<div class="pc solo"><div class="ring"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="80" class="rbg"/>'
     '<circle id="r02" cx="100" cy="100" r="80" class="rfg yel2" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100"/></svg>'
     '<div class="pv" id="n02">0%</div></div><div class="pl">세계 석유 소비</div></div>'
     '<div class="big yel" id="b02">하루 <span id="n02b">0</span>만 배럴</div>')
pop("#b02", T("s02", 0.1)); count("#n02b", T("s02", 0.1), 0, 2000, 1.4, "comma")
J.append(f'tl.to("#r02",{{strokeDashoffset:80,duration:1.2,ease:"power2.out"}},{T("s02", 2.2)});')
count("#n02", T("s02", 2.2), 0, 20, 1.2, "p0")

# s03 : 항로 3km
mapon("s03", HZ[0] + 5, HZ[1] + 3, 5.2)
show("#r_in", T("s03")); show("#r_out", T("s03"))
draw("#r_in", T("s03", 1.2), 1.2); draw("#r_out", T("s03", 1.6), 1.2)
frag("s03", '<div class="tag yel" id="tg03">배 길: 방향마다 3km</div>')
pop("#tg03", T("s03", 2.4))
hide("#pinHZ", E("s03")); hide("#r_in", E("s03")); hide("#r_out", E("s03"))
mapoff("s03")

# s04 : 달력 9칸
mons = "".join(f'<i id="m{k}">{k}월</i>' for k in range(3, 13))
frag("s04", f'<div class="pill red" id="p04">2월 28일 공습 → 봉쇄</div><div class="cal">{mons}</div>'
     '<div class="big red" id="b04">9개월+</div>')
pop("#p04", T("s04", 3.0))
J.append(f'tl.fromTo("#g_s04 .cal i",{{backgroundColor:"#1c2546"}},{{backgroundColor:"#FF4D5E",duration:0.15,stagger:0.18}},{T("s04", 0.4)});')
pop("#b04", T("s04", 2.2), 0.35, "scale:2", "power4.out")

# s05 : 80척 → 3척
frag("s05", '<div class="lab top">호르무즈 하루 통과 배</div><div class="bars2">'
     '<div class="col"><div class="b gray" id="b51"></div><div class="lab">평소</div><div class="dn" id="n51">0척</div></div>'
     '<div class="col"><div class="b red" id="b52"></div><div class="lab">11월 29일</div><div class="dn red" id="n52">0척</div></div></div>'
     '<div class="src" id="s05s">선박 추적 사이트 기준</div>')
J.append(f'tl.fromTo("#b51",{{scaleY:0}},{{scaleY:1,duration:1,ease:"power2.out"}},{T("s05", 0.8)});')
count("#n51", T("s05", 0.8), 0, 85, 1.0, "ship")
J.append(f'tl.fromTo("#b52",{{scaleY:0}},{{scaleY:0.035,duration:0.6,ease:"power2.out"}},{T("s05", 3.2)});')
count("#n52", T("s05", 3.2), 0, 3, 0.6, "ship"); pop("#s05s", T("s05", 0.4))

# s06 : 약속 → 깨짐
frag("s06", '<div class="tline"><div class="tn" id="t61"><b>2월</b>공습·봉쇄</div><div class="tar" id="t6a">→</div>'
     '<div class="tn blue" id="t62"><b>7월</b>약속(MOU)<small>파키스탄 중재</small></div><div class="tar" id="t6b">→</div>'
     '<div class="tn red" id="t63"><b>지금</b>깨짐</div></div><div class="pill yel" id="p06">쟁점: 해협 통제권</div>')
for k, (s_, off) in enumerate((("#t61", 0.1), ("#t6a", 0.6), ("#t62", 0.8), ("#t6b", 3.0), ("#t63", 3.2))):
    pop(s_, T("s06", off), 0.35, "x:-120")
pop("#p06", T("s06", 4.0))

# s07~s08 : 불 3개 → 5개
mapon("s07", 950, 725, 4.4)
for i in (1, 2, 3):
    pop(f"#fi{i}", T("s07", 2.6 + i * 0.25), 0.3, "scale:0.2")
frag("s07", '<div class="tag red" id="tg07">12월 4일 · 유조선 3척 기뢰?</div><div class="stamp2" id="sp07">이란 주장<br><small>확인 안 됨</small></div>')
pop("#tg07", T("s07", 0.8)); pop("#sp07", T("s07", 3.6), 0.3, "scale:2.4,rotation:-15", "power4.out")
J.append(f'tl.to("#fi1,#fi2,#fi3",{{opacity:0,duration:0.2}},{E("s07"):.3f});')
cam(T("s08"), 955, 728, 4.4, 0.6)
for i in range(1, 6):
    pop(f"#fi{i}", T("s08", 1.6 + i * 0.22), 0.3, "scale:0.2")
frag("s08", '<div class="tag red" id="tg08">12월 5일 · 유조선 5척 폭발?</div><div class="tag yel" id="tg08b">"허가 안 된 항로"</div>'
     '<div class="stamp2" id="sp08">이란 주장<br><small>확인 안 됨</small></div>')
pop("#tg08", T("s08", 0.2)); pop("#tg08b", T("s08", 1.2)); pop("#sp08", T("s08", 3.0), 0.3, "scale:2.4,rotation:-15", "power4.out")
J.append(f'tl.to("#fi1,#fi2,#fi3,#fi4,#fi5",{{opacity:0,duration:0.2}},{E("s08"):.3f});')
mapoff("s08")

# s09 : 검증 안 됨
frag("s09", '<div class="report" id="rp09"><div class="rh">이란 발표</div><div class="rl">배 이름 <b class="q2">?</b></div>'
     '<div class="rl">원인 <b class="q2">?</b></div><div class="rl red">AP: 확인 못 함</div></div>')
pop("#rp09", T("s09", 0.2), 0.5, "rotation:-12,scale:0.5")

# s10 : UKMTO 경보
mapon("s10", FUJ[0] - 5, FUJ[1] - 10, 3.6)
pop("#pinFUJ", T("s10", 1.0), 0.35, "scale:3", "power4.out")
J.append(f'tl.to("#pinFUJ",{{scale:1.25,duration:0.35,yoyo:true,repeat:5,transformOrigin:"50% 50%"}},{T("s10", 1.4)});')
frag("s10", '<div class="tag yel" id="tg10">영국 해사무역기구: 공격 경보</div><div class="tag red" id="tg10b">선원 3명 병원 이송</div>')
pop("#tg10", T("s10", 0.4)); pop("#tg10b", T("s10", 3.6))
mapoff("s10")

# s11~s12 : 조건 카드 7장
cards = ["해상봉쇄 해제", "제재 완화", "동결 자금 반환", "모든 전선 전투 중단", "?", "?", "?"]
ch = "".join(f'<div class="cd" id="cd{k}"><span class="bk">?</span><span class="fr">{c}</span></div>' for k, c in enumerate(cards))
frag("s11", f'<div class="lab top">이란의 조건</div><div class="big yel" id="b11">7가지</div><div class="cards">{ch}</div>', end=E("s12") + GAP)
pop("#b11", T("s11", 2.0), 0.35, "scale:2", "power4.out")
J.append(f'tl.fromTo("#g_s11 .cd",{{autoAlpha:0,y:80}},{{autoAlpha:1,y:0,duration:0.3,stagger:0.12}},{T("s11", 2.4)});')
for k, off in enumerate((0.5, 1.6, 2.6, 3.8)):
    J.append(f'tl.to("#cd{k}",{{rotationY:180,duration:0.4}},{T("s12", off)});'
             f'tl.set("#cd{k} .bk",{{display:"none"}},{T("s12", off + 0.2)});tl.set("#cd{k} .fr",{{display:"flex",rotationY:180}},{T("s12", off + 0.2)});'
             f'tl.set("#cd{k}",{{backgroundColor:"#FFD23F",borderColor:"#FFD23F"}},{T("s12", off + 0.2)});')

# s13 : 48시간 + 누가 먼저
frag("s13", '<div class="big yel" id="b13">⏱ 48시간</div><div class="lab" id="l13b">조건 채워지면 연다 (이란 주장)</div>'
     '<div class="duo d13"><div class="bx red" id="bx131">이란<br><small>조건 먼저</small></div><div class="brk" id="br13">🤝?</div>'
     '<div class="bx blue" id="bx132">미국<br><small>해협 먼저</small></div></div>')
pop("#b13", T("s13", 0.2), 0.35, "scale:2", "power4.out"); pop("#l13b", T("s13", 0.6))
pop("#bx131", T("s13", 3.4), 0.4, "x:-300"); pop("#bx132", T("s13", 3.6), 0.4, "x:300"); pop("#br13", T("s13", 4.2))

# s14 : 오만 쪽 호위 항로
mapon("s14", HZ[0] - 2, HZ[1] + 12, 3.8)
show("#r_oman", T("s14")); draw("#r_oman", T("s14", 1.2), 1.6)
frag("s14", '<div class="tag blue" id="tg14">🛡 미군 호위 항로 (보도)</div>')
pop("#tg14", T("s14", 1.8))
mapoff("s14")

# s15 : 69% → 48%
frag("s15", '<div class="lab top">한국 원유 중 중동산</div><div class="bars2">'
     '<div class="col"><div class="b red" id="b151"></div><div class="lab">2025년</div><div class="dn red" id="n151">0%</div></div>'
     '<div class="col"><div class="b blue" id="b152"></div><div class="lab">올해 5~7월</div><div class="dn" id="n152">0%</div></div></div>')
J.append(f'tl.fromTo("#b151",{{scaleY:0}},{{scaleY:0.69,duration:1,ease:"power2.out"}},{T("s15", 1.6)});')
count("#n151", T("s15", 1.6), 0, 69, 1.0, "p0")
J.append(f'tl.fromTo("#b152",{{scaleY:0}},{{scaleY:0.485,duration:1,ease:"power2.out"}},{T("s15", 4.0)});')
count("#n152", T("s15", 4.0), 0, 48, 1.0, "p0")

# s16 : 송유관 + 우회
mapon("s16", 1560, 560, 0.44)
J.append(f'tl.to("#hlKR",{{fillOpacity:0.9,duration:0.4}},{T("s16"):.3f});')
for r_ in ("#r_gulf", "#r_pipe", "#r_red", "#r_sea"):
    show(r_, T("s16"))
draw("#r_gulf", T("s16", 0.2), 0.8); pop("#xHZ", T("s16", 1.0), 0.3, "scale:3", "power4.out")
J.append(f'tl.to("#r_gulf",{{opacity:0.25,duration:0.3}},{T("s16", 1.2)});')
draw("#r_pipe", T("s16", 1.4), 1.0); pop("#pinYB", T("s16", 2.3))
draw("#r_red", T("s16", 2.8), 1.0); draw("#r_sea", T("s16", 3.6), 1.2); pop("#pinKR", T("s16", 4.6))
frag("s16", '<div class="tag yel" id="tg16">사우디 송유관 1200km</div>')
pop("#tg16", T("s16", 1.4))
mapoff("s16")

# s17 : 주유소
frag("s17", '<div class="pump"><div class="ph2">⛽ 휘발유</div><div class="pn" id="n17">0원</div><div class="pd blue">▼ 29주 연속 하락</div></div>'
     '<div class="pump p2" id="pm2"><div class="ph2">🛢 두바이유</div><div class="pn red">$87.8</div><div class="pd red">▲ 다시 상승</div></div>'
     '<div class="pill yel" id="p17">2~3주 뒤 주유소에 반영</div>')
count("#n17", T("s17", 0.1), 1700, 1853, 1.2, "won")
pop("#pm2", T("s17", 3.6), 0.4, "x:300"); pop("#p17", T("s17", 5.8))

# s18 : 요약
frag("s18", '<div class="report" id="rp18"><div class="rh">한 줄 요약</div><div class="rl">🔑 해협의 열쇠</div><div class="rl red">누가 먼저 양보?</div></div>')
pop("#rp18", T("s18", 0.2), 0.5, "rotation:-12,scale:0.5")

# s19 : 다음 편
frag("s19", '<div class="lab top">이란 물가 (1년 전보다)</div><div class="big red" id="n19">+0%</div>'
     '<div class="next" id="nx19">다음 편 ▶ 이란은 버틸 수 있을까</div>')
count("#n19", T("s19", 1.4), 0, 91, 1.4, "pp"); pop("#nx19", T("s19", 4.4), 0.4, "x:300")

# s20 : 질문
frag("s20", '<div class="vs"><div class="btn blue" id="bt1">올해 안에 열린다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">더 오래 간다</div></div>'
     '<div class="cm" id="cm20">💬 댓글로!</div><div class="src" id="nb20">출처: AP·뉴스1(이란 발표), UKMTO, 미 에너지정보청, 한국석유공사·대외경제정책연구원, 오피넷, 경향신문</div>',
     end=TOTAL + 1)
pop("#bt1", T("s20", 0.3)); pop("#bt2", T("s20", 0.7)); pop("#cm20", T("s20", 1.4)); pop("#nb20", T("s20", 1.8))

hlpaths = "".join(f'<path id="hl{k}" d="{MAP["hl"][k]}" fill="{c}" fill-opacity="{o}" stroke="{s}" stroke-width="1.2"/>'
                  for k, c, o, s in (("SA", "#1a2342", 1, "#2c3a66"), ("AE", "#1a2342", 1, "#2c3a66"), ("OM", "#1a2342", 1, "#2c3a66"),
                                     ("IR", "#1a2342", 1, "#FF7A45"), ("KR", "#4DA3FF", 0.3, "#4DA3FF")))
svg_map = (f'<svg id="map" width="{MAP["W"]}" height="{MAP["H"]}" viewBox="0 0 {MAP["W"]} {MAP["H"]}">'
           '<defs><filter id="glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/>'
           '<feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>'
           f'<image href="assets/land.png" x="0" y="0" width="{MAP["W"]}" height="{MAP["H"]}"/>{hlpaths}{map_over}{pins}</svg>')

CSS = """
@font-face{font-family:NG;src:url('assets/fonts/NanumGothicBold.ttf');font-weight:700}
@font-face{font-family:NGX;src:url('assets/fonts/NanumGothicExtraBold.ttf');font-weight:800}
:root{--bg:#0a0f1f;--ink:#F4F6FB;--yel:#FFD23F;--red:#FF4D5E;--blue:#4DA3FF;--dim:#8b95b5}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:var(--bg)}
#root{position:absolute;inset:0;font-family:NG,sans-serif;color:var(--ink);background:radial-gradient(ellipse at 50% 35%,#16204a 0%,#0a0f1f 65%)}
#gridbg{position:absolute;inset:0;background-image:linear-gradient(#ffffff07 1px,transparent 1px),linear-gradient(90deg,#ffffff07 1px,transparent 1px);background-size:90px 90px}
#tick{position:absolute;left:0;right:0;top:1560px;height:70px;background:#ffffff08;border-top:2px solid #ffffff14;border-bottom:2px solid #ffffff14;overflow:hidden}
#tickin{position:absolute;left:0;top:12px;white-space:nowrap;font-family:NGX;font-size:38px;color:#8b95b5}
#tickin .dn{color:#FF4D5E;font-size:38px}
#grain{position:absolute;inset:0;background-image:radial-gradient(#ffffff08 1px,transparent 1px);background-size:6px 6px}
#mapwrap{position:absolute;left:0;top:260px;width:1080px;height:900px;overflow:hidden;opacity:0;visibility:hidden}
#map{position:absolute;left:0;top:0;transform-origin:0 0}
.mlab{font-family:NGX;font-size:54px;fill:#fff}
#top{position:absolute;left:120px;right:192px;top:300px;display:flex;align-items:center;gap:16px}
#top .badge{background:var(--yel);color:#111;font-family:NGX;font-size:30px;padding:8px 18px;border-radius:10px}
#top .ttl{font-family:NGX;font-size:34px;color:#fff}
.grp{position:absolute;inset:0;opacity:0;visibility:hidden}
.big{position:absolute;left:0;right:0;top:520px;text-align:center;font-family:NGX;font-size:190px;letter-spacing:-4px;font-variant-numeric:tabular-nums}
.big.sm{font-size:120px;top:900px}
.red{color:var(--red)}.yel{color:var(--yel)}.blue{color:var(--blue)}
.lab{position:absolute;left:0;right:0;top:760px;text-align:center;font-size:44px;color:var(--dim)}
.pill{position:absolute;left:50%;top:880px;transform:translateX(-50%);white-space:nowrap;background:#fff;color:#111;font-family:NGX;font-size:52px;padding:18px 36px;border-radius:60px}
.pill.red{background:var(--red);color:#fff}.pill.yel{background:var(--yel)}
.chart{position:absolute;left:90px;top:380px;width:900px;height:600px}
.axis{stroke:#3a4670;stroke-width:4}.axis.dash{stroke-dasharray:14 12}
.line{fill:none;stroke:var(--red);stroke-width:12;stroke-linejoin:round;stroke-linecap:round}
.clab{font-family:NGX;font-size:40px;fill:#fff;text-anchor:middle}.clab.red{fill:var(--red)}.clab.sm{font-size:30px;fill:var(--dim)}
.wallet{position:absolute;left:140px;right:140px;top:520px}
.wlab{font-size:48px;color:var(--dim);text-align:center;margin-bottom:28px}
.bar{height:90px;border-radius:45px;background:#1c2546;overflow:hidden}
.fill{height:100%;width:100%;background:linear-gradient(90deg,var(--yel),#ffb020);transform-origin:0 50%}
.fill.blue{background:linear-gradient(90deg,var(--blue),#7cc4ff)}
.wallet .big{position:static;font-size:120px;margin-top:40px}
.paper{position:absolute;left:150px;right:150px;top:470px;background:#f3efe4;color:#111;border-radius:14px;padding:36px;box-shadow:0 30px 80px #0008}
.paper .ph{font-family:serif;font-size:44px;font-weight:900;border-bottom:4px solid #111;padding-bottom:12px;letter-spacing:4px}
.paper .pt{font-family:NGX;font-size:58px;margin-top:22px;line-height:1.25}
#pp03{top:330px;left:470px;right:150px}
.paper.big2 .big{position:static;font-size:150px;margin-top:26px;color:#d4002a}
.paper.big2 .lab{position:static;color:#555;font-size:36px}
.bars{position:absolute;left:200px;right:200px;top:380px;height:560px;display:flex;gap:120px;align-items:flex-end;justify-content:center}
.col{display:flex;flex-direction:column;align-items:center;gap:16px;height:100%;justify-content:flex-end}
.col .lab{position:static}
.b{width:200px;height:460px;border-radius:16px 16px 0 0;transform-origin:50% 100%}
.b.gray{background:#4a5682}.b.red{background:var(--red)}
#p05{top:300px}
.dom{position:absolute;left:0;right:0;top:1030px;text-align:center;font-family:NGX;font-size:50px;color:var(--yel)}
.car{position:absolute;left:290px;top:520px;width:500px;height:260px}
.cbody{position:absolute;inset:40px 0 0 0;background:var(--yel);color:#111;border-radius:40px;font-family:NGX;font-size:64px;display:flex;align-items:center;justify-content:center}
.clock{position:absolute;right:-30px;top:-10px;background:#fff;color:var(--red);font-family:NGX;font-size:44px;padding:10px 20px;border-radius:40px}
#n05b{top:330px;font-size:100px}#l05b{top:840px}
.q{position:absolute;left:0;right:0;top:420px;text-align:center;font-family:NGX;font-size:360px;color:var(--yel)}
.tag{position:absolute;font-family:NGX;font-size:46px;padding:14px 26px;border-radius:14px;white-space:nowrap}
.tag.blue{background:var(--blue);color:#06142e}.tag.red{background:var(--red);color:#fff}
#tg07a{left:130px;top:380px}#tg07b{left:130px;top:470px}#tg07c{right:200px;top:380px}
#tg07d{left:130px;top:380px}#tg07e{right:200px;top:470px}#tg12{left:50%;top:1040px;transform:translateX(-50%)}
.grid{position:absolute;left:240px;top:420px;width:600px;height:600px;display:grid;grid-template-columns:repeat(10,1fr);gap:8px}
.grid i{background:#1f2850;border-radius:6px}
.grid i.sam{background:var(--blue)}.grid i.sk{background:#ff7a45}
.legend{position:absolute;left:0;right:0;top:1035px;text-align:center;font-size:38px}
.legend .sam{color:var(--blue)}.legend .sk{color:#ff7a45}
#n08{top:300px;font-size:84px}
.src{position:absolute;left:120px;right:192px;top:1090px;text-align:center;font-size:26px;color:var(--dim)}
.chain{position:absolute;left:150px;right:150px;top:360px;display:flex;flex-direction:column;align-items:center;gap:14px}
.card{width:100%;background:#1c2546;border:3px solid #33407a;border-radius:24px;padding:34px;text-align:center;font-family:NGX;font-size:56px}
.card.red{background:var(--red);border-color:var(--red);color:#fff}
.dn{font-size:70px;color:var(--yel);font-family:NGX}
#g_s10 .big{top:300px;font-size:150px}#l10{top:470px}#p10{top:1000px}
.stamp{position:absolute;left:260px;top:430px;width:560px;border:12px solid var(--red);color:var(--red);font-family:NGX;font-size:96px;text-align:center;padding:30px;border-radius:24px;transform:rotate(-8deg);background:#0a0f1fcc}
.rate{position:absolute;left:0;right:0;top:330px;text-align:center}
.rate .lab{position:static;font-size:50px}.rate .big{position:static;font-size:170px}
.coins{position:absolute;left:0;right:0;top:1000px;text-align:center;font-family:NGX;font-size:72px;color:var(--yel)}
.fx{position:absolute;left:140px;right:140px;top:440px}
.fxrow{display:flex;justify-content:center;gap:60px;font-family:NGX;font-size:170px;margin-bottom:40px}
.won{color:var(--blue)}.usd{color:#5de08a}.eq{color:var(--dim)}
.fx .lab{position:static;margin-top:40px}
.boom{position:absolute;left:0;right:0;top:560px;text-align:center;font-family:NGX;font-size:120px;color:#fff;text-shadow:0 0 30px var(--red)}
.dominos{position:absolute;left:130px;top:560px;width:820px;height:300px;display:flex;gap:60px;align-items:flex-end}
.dm{width:70px;height:260px;background:linear-gradient(var(--red),#a3202d);border-radius:10px;transform-origin:100% 100%}
#l13{top:960px;font-size:42px;color:#fff}
.gov{position:absolute;left:340px;top:340px;width:400px}
.roof{width:0;height:0;border-left:200px solid transparent;border-right:200px solid transparent;border-bottom:110px solid #cfd6ea}
.pil{display:flex;justify-content:space-around;background:#1c2546;padding:0 20px;height:180px}
.pil i{width:40px;background:#cfd6ea}
.gov .lab{position:static;margin-top:14px;color:#fff}
.chk{position:absolute;left:220px;font-family:NGX;font-size:54px;color:#fff}
#ck1{top:780px}#ck2{top:880px}#ck3{top:980px}
.pouch{position:absolute;left:290px;top:560px;width:500px;height:440px}
.pbody{position:absolute;inset:80px 0 0 0;background:radial-gradient(circle at 40% 35%,#ffe27a,#d99a00);border-radius:48% 48% 42% 42%;display:flex;align-items:center;justify-content:center;font-family:NGX;font-size:76px;color:#3a2600;transform-origin:50% 100%}
.knot{position:absolute;left:190px;top:30px;width:120px;height:80px;background:#b07a00;border-radius:30px}
.fall{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:160px;color:var(--red);font-family:NGX}
#p14{top:330px}
.ringwrap{position:absolute;left:90px;top:300px;width:900px;height:800px}
.ringsvg{position:absolute;inset:0}
.node{position:absolute;width:260px;height:100px;background:#1c2546;border:3px solid var(--red);border-radius:50px;display:flex;align-items:center;justify-content:center;font-family:NGX;font-size:36px;text-align:center}
.report{position:absolute;left:300px;top:330px;width:480px;height:520px;background:#fff;color:#111;border-radius:16px;padding:30px;box-shadow:0 30px 80px #0009}
.rh{font-family:NGX;font-size:60px;border-bottom:4px solid #111;padding-bottom:10px}
.rl{font-size:40px;margin-top:20px;color:#444}
.rg{font-family:NGX;font-size:220px;color:var(--red);text-align:center}
.quote{position:absolute;left:120px;right:192px;top:900px;text-align:center;font-family:NGX;font-size:52px;line-height:1.35}
.quote b{color:var(--yel)}
.ballot{position:absolute;left:390px;top:760px;width:300px;height:220px;background:#e9eef9;border-radius:16px}
.slot{position:absolute;left:70px;top:22px;width:160px;height:14px;background:#111;border-radius:7px}
.vote{position:absolute;left:110px;top:-60px;width:80px;height:80px;background:#fff;border:4px solid #111;font-size:56px;color:var(--red);text-align:center;line-height:72px}
.btxt{position:absolute;left:0;right:0;bottom:24px;text-align:center;font-family:NGX;font-size:40px;color:#111}
#p17{top:330px}
.next{position:absolute;right:192px;top:1010px;background:var(--yel);color:#111;font-family:NGX;font-size:46px;padding:16px 28px;border-radius:14px}
.vs{position:absolute;left:120px;right:192px;top:420px;display:flex;flex-direction:column;align-items:center;gap:30px}
.btn{width:620px;text-align:center;font-family:NGX;font-size:80px;padding:44px;border-radius:30px}
.btn.blue{background:var(--blue);color:#06142e}.btn.yel2{background:var(--yel);color:#111}
.vsx{font-family:NGX;font-size:70px;color:var(--dim)}
.cm{position:absolute;left:0;right:0;top:940px;text-align:center;font-family:NGX;font-size:60px}
#nb18{top:1050px}

.lab.top{top:300px;color:#fff;font-family:NGX;font-size:50px}
.big.blue{color:var(--blue)}
.pill.blue{background:var(--blue);color:#06142e}
.hemi{position:absolute;left:120px;top:400px;width:840px;display:grid;grid-template-columns:repeat(29,1fr);gap:4px}
.hemi i{aspect-ratio:1;border-radius:50%;background:#FF4D5E}.hemi i.d{background:#2F7BFF}
#g_s03 .big{top:850px;font-size:130px}#p03{top:1020px}
#ck21{top:800px}#ck22{top:900px}#p02{top:300px}#gv02{top:430px}
.bx{color:#fff !important}
.grid.sen i{background:#FF4D5E}.grid.sen i.d{background:#2F7BFF}
#g_s04 .grid{top:400px;left:290px;width:500px;height:500px}#n04{top:930px}#p04{top:300px;display:none}
.two{position:absolute;left:100px;right:100px;top:420px;display:flex;justify-content:space-around}
.pc{width:400px;text-align:center}.ring{position:relative;width:360px;height:360px;margin:0 auto}
.ring svg{width:100%;height:100%;transform:rotate(-90deg)}.rbg{fill:none;stroke:#1f2850;stroke-width:22}
.rfg{fill:none;stroke:var(--blue);stroke-width:22;stroke-linecap:round}.rfg.red{stroke:var(--red)}
.pv{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-family:NGX;font-size:100px}
.pl{font-family:NGX;font-size:44px;margin-top:20px;line-height:1.3}
#g_s07 .lab.top{top:300px}#g_s07 .chart{top:420px}
#n08{top:330px}#l08{top:560px}
.icons{position:absolute;left:120px;right:120px;top:700px;display:flex;justify-content:space-around}
.ic{font-size:130px;text-align:center}.ic span{display:block;font-family:NGX;font-size:42px;margin-top:10px}
.duo{position:absolute;left:80px;right:80px;top:470px;display:flex;align-items:center;justify-content:space-between}
.bx{width:340px;height:300px;border-radius:24px;display:flex;align-items:center;justify-content:center;text-align:center;font-family:NGX;font-size:64px;line-height:1.2}
.bx small{font-size:40px;opacity:.85}.bx.red{background:var(--red)}.bx.blue{background:#2F7BFF}
.brk{font-size:150px}#p09{top:880px}
#tg10{left:50%;top:330px;transform:translateX(-50%)}
.xmark{position:absolute;left:0;right:0;top:560px;text-align:center;font-family:NGX;font-size:300px;color:var(--red);text-shadow:0 0 30px #000}
#st11{top:320px;left:290px;width:500px;font-size:84px}
.need{position:absolute;left:120px;right:120px;top:760px}
.nr{display:flex;align-items:center;gap:20px;margin-bottom:46px;font-family:NGX;font-size:44px}
.nr span{width:100px}.nr b{width:230px;color:var(--yel);font-size:40px}
.nbar{position:relative;flex:1;height:56px;background:#1c2546;border-radius:28px;overflow:hidden}
.nf{height:100%;width:100%;background:#2F7BFF;transform-origin:0 50%}
.nbar i{position:absolute;top:0;bottom:0;width:6px;background:var(--yel)}
#g_s12 .chain{top:330px}#p12{top:1000px}
#tg13{left:50%;top:330px;transform:translateX(-50%)}
.queue{position:absolute;left:150px;right:150px;top:400px;display:flex;flex-direction:column;gap:22px;align-items:center}
.qi{width:520px;padding:26px;border-radius:20px;background:#1c2546;text-align:center;font-family:NGX;font-size:50px}
.qi.me{background:var(--red);font-size:58px}.qi small{font-size:36px}
#l14{top:300px;color:#fff;font-family:NGX}
.report .rl.red{color:var(--red);font-family:NGX;font-size:56px}.report .rl{font-family:NGX;font-size:56px;margin-top:40px}
#rp15{height:420px}#qt15{top:880px}
.strait{position:absolute;left:140px;right:140px;top:420px;height:420px;border-radius:30px;overflow:hidden;background:#123a66}
.land{position:absolute;top:0;bottom:0;width:38%;background:#c9a96b}.land.l{left:0;border-radius:0 60% 40% 0}.land.r{right:0;border-radius:60% 0 0 40%}
.ship{position:absolute;left:44%;top:150px;font-size:110px}.xmark.sm{top:90px;font-size:230px}
#p16{top:300px}#nx16{top:1000px}
#nb17{top:1050px}
/* ep03 */
.fire{font-size:14px;text-anchor:middle}
.warn{font-size:12px}
.xm{font-family:NGX;font-size:60px;fill:#FF4D5E}
.clab2{font-family:NGX;font-size:30px;fill:#c9d3f0;opacity:0}
.mlab{font-size:72px}
.tag.yel{background:var(--yel);color:#111}
#tg01{left:50%;top:430px;transform:translateX(-50%)}#p01{top:1010px}
.pc.solo{position:absolute;left:340px;top:560px;width:400px}
.rfg.yel2{stroke:var(--yel)}
#b02{top:330px;font-size:96px}
#tg03{left:50%;top:330px;transform:translateX(-50%)}
.cal{position:absolute;left:140px;right:140px;top:430px;display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.cal i{font-style:normal;background:#1c2546;border-radius:16px;text-align:center;font-family:NGX;font-size:44px;padding:30px 0}
#b04{top:720px;font-size:170px}#p04{top:1000px}
.bars2{position:absolute;left:200px;right:200px;top:400px;height:620px;display:flex;gap:140px;align-items:flex-end;justify-content:center}
.bars2 .col .lab{position:static;font-size:40px}
.bars2 .b{height:420px}.b.blue{background:#2F7BFF}
.dn.red{color:var(--red)}
#s05s{top:1080px}
.tline{position:absolute;left:60px;right:60px;top:470px;display:flex;align-items:center;justify-content:center;gap:14px}
.tn{width:250px;background:#1c2546;border-radius:22px;padding:26px 10px;text-align:center;font-size:36px;line-height:1.3}
.tn b{display:block;font-family:NGX;font-size:52px}.tn small{display:block;font-size:28px;color:var(--dim)}
.tn.blue{border:4px solid var(--blue)}.tn.red{background:var(--red)}
.tar{font-family:NGX;font-size:60px;color:var(--dim)}
#p06{top:880px}
#tg07,#tg08{left:50%;top:320px;transform:translateX(-50%)}#tg08b{left:50%;top:420px;transform:translateX(-50%)}
.stamp2{position:absolute;left:600px;top:900px;width:400px;border:10px solid var(--red);color:var(--red);background:#0a0f1fdd;
  font-family:NGX;font-size:56px;text-align:center;padding:12px;border-radius:20px;transform:rotate(-8deg)}
.stamp2 small{font-size:38px}
#rp09{height:560px}.q2{color:var(--red);font-size:64px}
#tg10{left:50%;top:320px;transform:translateX(-50%)}#tg10b{left:50%;top:1010px;transform:translateX(-50%)}
#b11{top:390px;font-size:130px}
.cards{position:absolute;left:110px;right:110px;top:600px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;perspective:900px}
.cd{height:200px;border-radius:18px;background:#1c2546;border:3px solid #33407a;display:flex;align-items:center;justify-content:center;font-family:NGX;font-size:80px;color:var(--dim)}
.cd .fr{display:none;font-size:32px;word-break:keep-all;color:#111;text-align:center;line-height:1.25;padding:8px;align-items:center;justify-content:center}
.cd.on{background:var(--yel);border-color:var(--yel)}
#b13{top:320px;font-size:120px}#l13b{top:490px}
.duo.d13{top:600px}.d13 .bx{flex-direction:column}.tn.red{color:#fff}.duo.d13 .bx{height:240px}
#tg14{left:50%;top:330px;transform:translateX(-50%)}
#tg16{left:50%;top:330px;transform:translateX(-50%)}
.pump{position:absolute;left:150px;width:560px;top:330px;background:#1c2546;border-radius:26px;padding:30px;text-align:center}
.pump.p2{left:370px;top:640px;border:4px solid var(--red)}
.ph2{font-family:NGX;font-size:44px;color:var(--dim)}.pn{font-family:NGX;font-size:110px}.pd{font-family:NGX;font-size:40px}
#p17{top:1000px}
#rp18{height:440px}
#n19{top:440px;font-size:220px}#nx19{top:1000px}
#nb20{top:1060px}.btn{font-size:64px;padding:36px}#cm20{top:960px}
.cap{position:absolute;left:110px;right:200px;top:1140px;text-align:center;font-family:NGX;font-size:58px;line-height:1.2;color:#fff;
  text-shadow:0 0 6px #000,3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000,0 4px 14px #000;opacity:0;visibility:hidden}
.cap b{color:var(--yel)}
"""

FMT = """
function F_pct(v){return (v<0?'-':'')+Math.abs(v).toFixed(2)+'%'}
function F_man(v){return Math.round(v).toLocaleString('ko-KR')+'만 원'}
function F_dol(v){return '$'+Math.round(v)+'억'}
function F_jo(v){return '-'+Math.abs(v).toFixed(1)+'조'}
function F_n(v){return Math.round(v)}
function F_seat(v){return Math.round(v)+'석'}
function F_p0(v){return Math.round(v)+'%'}
function F_pp(v){return '+'+Math.round(v)+'%'}
function F_ship(v){return Math.round(v)+'척'}
function F_comma(v){return Math.round(v).toLocaleString('ko-KR')}
function F_won(v){return Math.round(v).toLocaleString('ko-KR')+'원'}
"""

TICK = ("호르무즈 봉쇄 9개월+ · 하루 통과 3척 (평소 80+) · 두바이유 $87.8 <span class=dn>▲</span> · 휘발유 1,853원 · 이란 조건 7가지 · " * 6)
J.append(f'tl.fromTo("#tickin",{{x:0}},{{x:-3200,duration:{TOTAL},ease:"none"}},0);')
html = f"""<!doctype html>
<html lang="ko">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="grain"></div><div id="gridbg"></div><div id="tick"><div id="tickin">{TICK}</div></div>
<div id="mapwrap">{svg_map}</div>
<div id="top"><span class="badge">지도로 보는 세계</span><span class="ttl">3편 · 호르무즈 해협은 왜 아직 막혀 있나</span></div>
{''.join(H)}
{''.join(caps_html)}
<audio id="narr" class="clip" src="assets/narration.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
gsap.set("#map",{{x:{540 - GULF[0]*1.5:.1f},y:{450 - GULF[1]*1.5:.1f},scale:1.5}});
tl.to("#top",{{autoAlpha:0,duration:0.3}},4.0);
{chr(10).join(J)}
{chr(10).join(caps_js)}
tl.to({{}},{{duration:0.01}},{TOTAL - 0.02});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script>
</body></html>
"""
shutil.copy(os.path.join(WORK, "land.png"), os.path.join(PROJ, "assets", "land.png"))
shutil.copy(os.path.join(WORK, "narration.wav"), os.path.join(PROJ, "assets", "narration.wav"))
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)
print("total", TOTAL, "scenes", len(cue), "captions", n)
json.dump({"total": TOTAL, "whoosh": sorted(set(WHOOSH))}, open(os.path.join(WORK, "sfx.json"), "w"))
