"""[정보] 2편 「트럼프 참패, 미국에서 무슨 일이?」 HyperFrames 프로젝트 만들기.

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
KEY = ["258석", "56석", "1992년", "9곳", "89%", "62%", "48%", "36%", "38%", "67표", "290표", "거부권", "관세 철회", "브레이크",
       "참패", "출구조사", "호르무즈", "반도체", "한국", "캐나다", "관세", "이란 전쟁"]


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



KR, US, CA, JP = P["KR"], P["US"], P["CA"], P["JP"]
map_over = "".join([
    arrow("a_us_ca", US[0], US[1], CA[0], CA[1] + 40, "#5de08a", -120, 12),
    arrow("a_us_kr", US[0] - 60, US[1], KR[0] + 40, KR[1], "#FF5A6A", -300, 12),
    arrow("a_us_jp", US[0] - 60, US[1] + 30, JP[0] + 30, JP[1] + 20, "#FF5A6A", -220, 10),
])
pins = "".join(f'<g id="pin{k}" transform="translate({P[k][0]:.0f},{P[k][1]:.0f})"><circle r="26" fill="{c}" opacity="0.25"/>'
               f'<circle r="11" fill="{c}"/><text y="-40" text-anchor="middle" class="mlab">{lab}</text></g>'
               for k, c, lab in (("KR", "#4DA3FF", "한국"), ("US", "#4DA3FF", "미국"), ("CA", "#5de08a", "캐나다"), ("JP", "#FFB020", "일본")))

# s01 : 미국 지도 빨강 -> 파랑
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.4}},{T("s01", 0.0)});')
cam(T("s01"), US[0], US[1] + 30, 1.0, 0.05)
J.append(f'tl.set("#hlUS",{{fill:"#FF4D5E",stroke:"#FF4D5E",fillOpacity:0.95}},{T("s01"):.3f});')
J.append(f'tl.to("#hlUS",{{fill:"#2F7BFF",stroke:"#4DA3FF",duration:1.2,ease:"power2.inOut"}},{T("s01", 1.0)});')
frag("s01", '<div class="pill red" id="p01">공화당 참패</div>')
pop("#p01", T("s01", 3.0), 0.35, "scale:2.2", "power4.out")
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{E("s01"):.3f});')

# s02 : 의사당 + 두 개 체크
frag("s02", '<div class="gov" id="gv02"><div class="roof"></div><div class="pil"><i></i><i></i><i></i><i></i></div><div class="lab">미국 의회</div></div>'
     '<div class="chk" id="ck21">✔ 하원 → 민주당</div><div class="chk" id="ck22">✔ 상원 → 민주당</div>'
     '<div class="pill yel" id="p02">11월 3일 중간선거</div>')
pop("#p02", T("s02", 0.1)); pop("#gv02", T("s02", 0.3))
pop("#ck21", T("s02", 2.0), 0.35, "x:200"); pop("#ck22", T("s02", 2.8), 0.35, "x:200")

# s03 : 하원 막대 (435석)
seats = "".join(f'<i id="h{i}" class="{"d" if i < 258 else "r"}"></i>' for i in range(435))
frag("s03", f'<div class="lab top">하원 435석</div><div class="hemi">{seats}</div><div class="big blue" id="n03">0</div>'
     '<div class="pill blue" id="p03">1992년 이후 최대</div>')
J.append(f'tl.fromTo("#g_s03 .hemi i",{{scale:0}},{{scale:1,duration:0.15,stagger:0.004,ease:"back.out(2)"}},{T("s03", 0.2)});')
count("#n03", T("s03", 1.0), 0, 258, 1.6, "seat")
pop("#p03", T("s03", 3.6))

# s04 : 상원 100석
sen = "".join(f'<i id="se{i}" class="{"d" if i < 56 else "r"}{" flip" if 47 <= i < 56 else ""}"></i>' for i in range(100))
frag("s04", f'<div class="lab top">상원 100석</div><div class="grid sen">{sen}</div><div class="big blue sm" id="n04">56석</div>'
     '<div class="pill red" id="p04">9곳 뒤집힘</div>')
J.append(f'tl.fromTo("#g_s04 .grid i",{{scale:0}},{{scale:1,duration:0.2,stagger:0.012}},{T("s04", 0.1)});')
J.append(f'tl.fromTo("#g_s04 .grid i.flip",{{backgroundColor:"#FF4D5E"}},{{backgroundColor:"#2F7BFF",duration:0.3,stagger:0.12}},{T("s04", 1.8)});')
pop("#p04", T("s04", 1.8)); pop("#n04", T("s04", 3.2))

# s05 : 출구조사 클립보드
frag("s05", '<div class="report" id="rp05"><div class="rh">출구조사</div><div class="rl">EXIT POLL</div><div class="rg yel">?</div></div>')
pop("#rp05", T("s05", 0.2), 0.5, "rotation:-12,scale:0.5")

# s06 : 89% / 62%
frag("s06", '<div class="two"><div class="pc"><div class="ring"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="80" class="rbg"/>'
     '<circle id="r61" cx="100" cy="100" r="80" class="rfg" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100"/></svg>'
     '<div class="pv" id="n61">0%</div></div><div class="pl">생활비가<br>중요한 문제</div></div>'
     '<div class="pc"><div class="ring"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="80" class="rbg"/>'
     '<circle id="r62" cx="100" cy="100" r="80" class="rfg red" pathLength="100" stroke-dasharray="100 100" stroke-dashoffset="100"/></svg>'
     '<div class="pv" id="n62">0%</div></div><div class="pl">물가는<br>트럼프 책임</div></div></div>')
J.append(f'tl.to("#r61",{{strokeDashoffset:11,duration:1.2,ease:"power2.out"}},{T("s06", 0.4)});')
count("#n61", T("s06", 0.4), 0, 89, 1.2, "p0")
J.append(f'tl.to("#r62",{{strokeDashoffset:38,duration:1.2,ease:"power2.out"}},{T("s06", 3.0)});')
count("#n62", T("s06", 3.0), 0, 62, 1.2, "p0")

# s07 : 지지율 선 그래프
frag("s07", '<svg class="chart" viewBox="0 0 900 600"><line x1="60" y1="520" x2="860" y2="520" class="axis"/>'
     '<polyline id="ln07" points="80,150 260,160 380,170 470,330 600,420 720,380 840,390" class="line" pathLength="100" '
     'stroke-dasharray="100 120" stroke-dashoffset="110"/><circle id="d07a" cx="260" cy="160" r="14" fill="#FFD23F"/>'
     '<circle id="d07b" cx="600" cy="420" r="16" fill="#FF4D5E"/><text id="t07a" x="260" y="120" class="clab">48% (평균)</text>'
     '<text id="t07b" x="600" y="480" class="clab red">36%</text><text id="t07c" x="490" y="50" class="clab sm" style="text-anchor:start">이란 전쟁</text>'
     '<line x1="470" y1="60" x2="470" y2="520" class="axis dash"/></svg><div class="lab top">트럼프 지지율</div>')
draw("#ln07", T("s07", 0.3), 2.8)
pop("#d07a", T("s07", 1.2)); pop("#t07a", T("s07", 1.2)); pop("#t07c", T("s07", 1.8))
pop("#d07b", T("s07", 3.2)); pop("#t07b", T("s07", 3.2))

# s08 : 38% + 아이콘 3개
frag("s08", '<div class="big red" id="n08">38%</div><div class="lab" id="l08">선거 당일 지지율 (출구조사)</div>'
     '<div class="icons"><div class="ic" id="ic1">🛒<span>장바구니</span></div><div class="ic" id="ic2">✈️<span>전쟁</span></div>'
     '<div class="ic" id="ic3">💰<span>부패</span></div></div>')
pop("#n08", T("s08", 0.1), 0.35, "scale:2", "power4.out"); pop("#l08", T("s08", 0.4))
for i, off in ((1, 2.6), (2, 3.3), (3, 4.0)):
    pop(f"#ic{i}", T("s08", off), 0.35, "y:80")

# s09 : 백악관 <-> 의회 브레이크
frag("s09", '<div class="duo"><div class="bx red" id="bx91">백악관<br><small>트럼프</small></div>'
     '<div class="brk" id="br9">🛑</div><div class="bx blue" id="bx92">의회<br><small>민주당</small></div></div>'
     '<div class="pill yel" id="p09">남은 2년 = 브레이크</div>')
pop("#bx92", T("s09", 0.3), 0.4, "x:300"); pop("#bx91", T("s09", 2.0), 0.4, "x:-300")
pop("#br9", T("s09", 3.0), 0.35, "scale:3", "power4.out"); pop("#p09", T("s09", 3.6))

# s10 : 지도 - 캐나다 관세
J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.4}},{T("s10") - 0.1:.3f});')
cam(T("s10"), US[0], US[1] - 80, 0.75, 0.05)
J.append(f'tl.to("#hlCA",{{fillOpacity:0.9,duration:0.4}},{T("s10", 1.6)});')
pop("#pinCA", T("s10", 1.6)); pop("#pinUS", T("s10", 0.4))
J.append(f'tl.set("#a_us_ca",{{opacity:1}},{T("s10"):.3f});')
draw("#a_us_ca", T("s10", 3.0), 0.9)
frag("s10", '<div class="tag red" id="tg10">관세 철회 법안 (1월)</div><div class="xmark" id="xm10">✕</div>')
pop("#tg10", T("s10", 0.6)); pop("#xm10", T("s10", 3.8), 0.35, "scale:3", "power4.out")
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{E("s10"):.3f});')

# s11 : 거부권 도장 + 필요한 표
frag("s11", '<div class="stamp" id="st11">VETO<br>거부권</div>'
     '<div class="need"><div class="nr"><span>상원</span><div class="nbar"><div class="nf" id="nf1"></div><i style="left:67%"></i></div><b>67표 필요</b></div>'
     '<div class="nr"><span>하원</span><div class="nbar"><div class="nf" id="nf2"></div><i style="left:66.7%"></i></div><b>290표 필요</b></div></div>')
pop("#st11", T("s11", 0.2), 0.35, "scale:2.4,rotation:-15", "power4.out")
J.append(f'tl.fromTo("#nf1",{{scaleX:0}},{{scaleX:0.56,duration:0.9,ease:"power2.out"}},{T("s11", 2.6)});')
J.append(f'tl.fromTo("#nf2",{{scaleX:0}},{{scaleX:0.593,duration:0.9,ease:"power2.out"}},{T("s11", 3.6)});')

# s12 : 남는 관세 3개
frag("s12", '<div class="chain"><div class="card" id="k1">🔩 철강</div><div class="card" id="k2">🚗 자동차</div>'
     '<div class="card red" id="k3">💾 반도체</div></div><div class="pill yel" id="p12">국가안보 관세 = 남을 가능성</div>')
for i, off in ((1, 0.6), (2, 1.2), (3, 1.8)):
    pop(f"#k{i}", T("s12", off), 0.4, "x:-300")
pop("#p12", T("s12", 3.6))

# s13 : 지도 - 한국·일본 화살표
J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.4}},{T("s13") - 0.1:.3f});')
cam(T("s13"), 1650, 470, 0.48, 0.05)
J.append(f'tl.to("#hlCA",{{fillOpacity:0.15,duration:0.2}},{T("s13"):.3f});tl.to("#hlKR",{{fillOpacity:1,duration:0.4}},{T("s13", 0.6)});')
pop("#pinKR", T("s13", 0.6)); pop("#pinJP", T("s13", 1.6))
for a_ in ("#a_us_kr", "#a_us_jp"):
    J.append(f'tl.set("{a_}",{{opacity:1}},{T("s13"):.3f});')
draw("#a_us_kr", T("s13", 2.2), 1.0); draw("#a_us_jp", T("s13", 2.6), 1.0)
frag("s13", '<div class="tag red" id="tg13">새 관세 계획</div>')
pop("#tg13", T("s13", 2.4))
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{E("s13"):.3f});')

# s14 : 줄 서기
frag("s14", '<div class="queue"><div class="qi" id="q1">캐나다</div><div class="qi" id="q2">…</div><div class="qi" id="q3">…</div>'
     '<div class="qi me" id="q4">🇰🇷 한국<br><small>반도체·자동차</small></div></div><div class="lab" id="l14">관세 풀리는 순서</div>')
pop("#l14", T("s14", 0.1))
for i in range(1, 5):
    pop(f"#q{i}", T("s14", 0.4 + i * 0.5), 0.35, "y:-80")

# s15 : 요약
frag("s15", '<div class="report" id="rp15"><div class="rh">한 줄 요약</div><div class="rl">의회 ✔ 바뀜</div><div class="rl red">관세 ✕ 그대로</div></div>'
     '<div class="quote" id="qt15">미국 의회는 바뀌었지만<br>한국 수출품 <b>관세</b>는 쉽게 안 바뀐다</div>')
pop("#rp15", T("s15", 0.2), 0.5, "rotation:-12,scale:0.5"); pop("#qt15", T("s15", 1.4), 0.4, "y:60")

# s16 : 다음 편 - 호르무즈
frag("s16", '<div class="strait"><div class="sea"></div><div class="land l"></div><div class="land r"></div>'
     '<div class="ship" id="sh16">🛢️</div><div class="xmark sm" id="xm16">✕</div></div>'
     '<div class="pill red" id="p16">호르무즈 해협</div><div class="next" id="nx16">다음 편 ▶ 왜 아직 막혀 있나</div>')
pop("#p16", T("s16", 2.0))
J.append(f'tl.fromTo("#sh16",{{x:-260}},{{x:0,duration:1.6,ease:"power2.out"}},{T("s16", 2.4)});')
pop("#xm16", T("s16", 4.0), 0.35, "scale:3", "power4.out"); pop("#nx16", T("s16", 5.0), 0.4, "x:300")

# s17 : 질문
frag("s17", '<div class="vs"><div class="btn blue" id="bt1">풀린다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">안 풀린다</div></div>'
     '<div class="cm" id="cm17">💬 댓글로!</div><div class="src" id="nb17">출처: NBC·CBS 출구조사, NPR, 야후뉴스, 뉴스1, 한국경제, 블룸버그(인베스팅닷컴)</div>',
     end=TOTAL + 1)
pop("#bt1", T("s17", 0.3)); pop("#bt2", T("s17", 0.7)); pop("#cm17", T("s17", 1.4)); pop("#nb17", T("s17", 2.0))

hlpaths = "".join(f'<path id="hl{k}" d="{d}" fill="{c}" fill-opacity="0.15" stroke="{c}" stroke-width="2"/>'
                  for k, d, c in (("US", MAP["hl"]["US"], "#FF5A6A"), ("CA", MAP["hl"]["CA"], "#5de08a"), ("CN", MAP["hl"]["CN"], "#3a4670"),
                                  ("JP", MAP["hl"]["JP"], "#FFB020"), ("KR", MAP["hl"]["KR"], "#4DA3FF")))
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
"""

TICK = ("하원 D 258+ · R 173 · 상원 D 56 · 트럼프 지지율 <span class=dn>38%</span> · 거부권 재의결 상원 67 / 하원 290 · " * 6)
J.append(f'tl.fromTo("#tickin",{{x:0}},{{x:-3200,duration:{TOTAL},ease:"none"}},0);')
html = f"""<!doctype html>
<html lang="ko">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="grain"></div><div id="gridbg"></div><div id="tick"><div id="tickin">{TICK}</div></div>
<div id="mapwrap">{svg_map}</div>
<div id="top"><span class="badge">지도로 보는 세계</span><span class="ttl">2편 · 트럼프 참패, 미국에서 무슨 일이?</span></div>
{''.join(H)}
{''.join(caps_html)}
<audio id="narr" class="clip" src="assets/narration.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
gsap.set("#map",{{x:{540 - US[0]:.1f},y:{450 - US[1] - 30:.1f},scale:1}});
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
