"""[정보] 4편 「물가 91%, 이란은 버틸 수 있을까」 HyperFrames 프로젝트 만들기.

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
KEY = ["91%", "114%", "86%", "142만", "300만", "31개 주", "47년", "180차례", "10억 달러", "30개 도시", "1주년", "두 배", "2배",
       "모즈타바", "알리 하메네이", "강경", "돈줄", "지갑", "바닥", "정전", "파업", "성탄절", "호르무즈", "이란"]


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
HZ = P["HORMUZ"]
IRC = (895, 600)
DOTS = MAP["irDots"]


def mapon(sid, cx, cy, s, off=-0.1):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.3}},{T(sid) + off:.3f});')
    cam(T(sid), cx, cy, s, 0.05)


def mapoff(sid):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.25}},{E(sid):.3f});')


def pick(n):
    step = len(DOTS) / n
    return [DOTS[int(i * step)] for i in range(n)]


dots31 = "".join(f'<circle class="pd" cx="{x}" cy="{y}" r="7" fill="#FF4D5E"/>' for x, y in pick(31))
dots30 = "".join(f'<text class="tk" x="{x}" y="{y + 6}" text-anchor="middle">🚚</text>' for x, y in pick(30))
blk = (f'<path id="blk" d="M{HZ[0] + 10},{HZ[1] + 60} Q{HZ[0] + 120},{HZ[1] + 40} {HZ[0] + 330},{HZ[1] + 30}" fill="none" stroke="#4DA3FF" '
       f'stroke-width="6" stroke-dasharray="14 10" opacity="0"/>'
       + "".join(f'<text class="shp" x="{HZ[0] + 60 + k * 90}" y="{HZ[1] + 62 - k * 8}" text-anchor="middle">🚢</text>' for k in range(3)))
map_over = f'<g id="g31">{dots31}</g><g id="g30">{dots30}</g>{blk}'
pins = (f'<g transform="translate({P["TEH"][0]},{P["TEH"][1]})"><g id="pinTEH"><circle r="8" fill="#FFD23F"/>'
        f'<text y="-16" text-anchor="middle" class="mlab sm2">테헤란</text></g></g>')

# s01 : 이란 지도 붉게
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.4}},{T("s01")});')
cam(T("s01"), IRC[0], IRC[1], 1.2, 0.05)
cam(T("s01", 0.2), IRC[0], IRC[1], 2.2, 2.0, "power2.out")
J.append(f'tl.to("#hlIR",{{fill:"#FF4D5E",fillOpacity:0.75,duration:1.0}},{T("s01", 0.6)});')
frag("s01", '<div class="tag yel" id="tg01">🍞 먹거리 값 1년 새 2배+</div><div class="pill red" id="p01">이란</div>')
pop("#tg01", T("s01", 0.8), 0.35, "scale:2", "power4.out"); pop("#p01", T("s01", 2.6))
mapoff("s01")

# s02 : 91% / 114%
frag("s02", '<div class="lab top">이란 통계청 · 11월 물가 (1년 전보다)</div><div class="big red" id="n02">+0%</div>'
     '<div class="food" id="fd02">🛒 먹거리 <b id="n02b">+0%</b></div>')
count("#n02", T("s02", 0.3), 0, 91, 1.4, "pp")
pop("#fd02", T("s02", 3.2), 0.4, "y:80"); count("#n02b", T("s02", 3.2), 0, 114, 1.0, "pp")

# s03 : 91 vs 86
frag("s03", '<div class="bars2">'
     '<div class="col"><div class="b red" id="b31"></div><div class="lab">통계청</div><div class="dn red">91%</div></div>'
     '<div class="col"><div class="b orange" id="b32"></div><div class="lab">중앙은행</div><div class="dn">86%</div></div></div>'
     '<div class="pill yel" id="p03">어느 쪽이든 거의 2배</div>')
J.append(f'tl.fromTo("#b31",{{scaleY:0}},{{scaleY:0.91,duration:0.8,ease:"power2.out"}},{T("s03", 0.1)});')
J.append(f'tl.fromTo("#b32",{{scaleY:0}},{{scaleY:0.86,duration:0.8,ease:"power2.out"}},{T("s03", 0.6)});')
pop("#p03", T("s03", 2.8))

# s04 : 리알 환율
frag("s04", '<div class="lab top">1달러 = 몇 리알?</div><div class="big yel" id="n04">0</div><div class="lab" id="l04">리알</div>'
     '<div class="cash" id="cs04"><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>'
     '<div class="yr"><span id="y04a">1년 전</span><span id="y04b">지난달 말</span></div>')
count("#n04", T("s04", 0.1), 1420000, 1420000, 0.1, "comma"); pop("#y04a", T("s04", 1.8))
count("#n04", T("s04", 4.2), 1420000, 3000000, 1.6, "comma"); pop("#y04b", T("s04", 4.2))
J.append(f'tl.fromTo("#cs04 i",{{scaleY:0}},{{scaleY:1,duration:0.2,stagger:0.18,transformOrigin:"50% 100%"}},{T("s04", 4.2)});')

# s05 : 가게 셔터
shops = "".join(f'<div class="shop" id="sp{k}"><div class="aw"></div><div class="sh" id="sh{k}"></div></div>' for k in range(4))
frag("s05", f'<div class="pill yel" id="p05">2025년 12월 말 · 테헤란</div><div class="shops">{shops}</div><div class="lab" id="l05">가게 문 닫고 거리로</div>')
pop("#p05", T("s05", 0.2))
J.append(f'tl.fromTo("#g_s05 .sh",{{scaleY:0}},{{scaleY:1,duration:0.35,stagger:0.25,transformOrigin:"50% 0%"}},{T("s05", 3.0)});')
pop("#l05", T("s05", 4.2))

# s06 : 31개 주 점
mapon("s06", IRC[0], IRC[1], 2.2)
J.append(f'tl.set("#hlIR",{{fill:"#1a2342",fillOpacity:1}},{T("s06") - 0.1:.3f});')
J.append(f'tl.fromTo("#g31 .pd",{{opacity:0,scale:0,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.2,stagger:0.07}},{T("s06", 0.3)});')
J.append(f'tl.to("#g31",{{opacity:0,duration:0.2}},{E("s06"):.3f});')
frag("s06", '<div class="tag red" id="tg06">31개 주로 확산</div><div class="tag yel" id="tg06b">1월 강경 진압</div>')
pop("#tg06", T("s06", 1.0)); pop("#tg06b", T("s06", 3.4))
mapoff("s06")

# s07~s08 : 지도자 교체
frag("s07", '<div class="pill red" id="p07">2월 28일 공습</div><div class="who" id="w71"><div class="sil">👤</div><div class="nm">알리 하메네이</div>'
     '<div class="xmark sm2" id="x07">✕</div></div>')
pop("#p07", T("s07", 0.3)); pop("#w71", T("s07", 2.0)); pop("#x07", T("s07", 3.4), 0.3, "scale:3", "power4.out")
frag("s08", '<div class="pill yel" id="p08">3월 9일</div><div class="duo2"><div class="who dim"><div class="sil">👤</div><div class="nm">아버지</div></div>'
     '<div class="tar">→</div><div class="who on" id="w82"><div class="sil">👤</div><div class="nm">모즈타바<br>하메네이</div></div></div>'
     '<div class="tag red" id="tg08">강경파 · 혁명수비대와 가까움</div>')
pop("#p08", T("s08", 0.2)); pop("#w82", T("s08", 1.0), 0.4, "x:200"); pop("#tg08", T("s08", 4.4))

# s09 : 해상봉쇄
mapon("s09", HZ[0] + 120, HZ[1] - 10, 2.4)
J.append(f'tl.set("#blk",{{opacity:1}},{T("s09"):.3f});tl.fromTo("#blk",{{strokeDashoffset:400}},{{strokeDashoffset:0,duration:1.2}},{T("s09", 0.6)});')
J.append(f'tl.fromTo(".shp",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.3,stagger:0.2}},{T("s09", 0.9)});')
J.append(f'tl.to("#blk,.shp",{{opacity:0,duration:0.2}},{E("s09"):.3f});')
frag("s09", '<div class="tag blue" id="tg09">🇺🇸 4월~ 해상봉쇄</div><div class="pill yel" id="p09">미사일 대신 돈줄 조이기</div>')
pop("#tg09", T("s09", 0.4)); pop("#p09", T("s09", 3.4))
mapoff("s09")

# s10 : 석유 게이지
frag("s10", '<div class="lab top">이란이 팔 수 있는 석유</div><div class="tank"><div class="oil" id="oil10"></div><div class="tv" id="tv10">🛢</div></div>'
     '<div class="tag red" id="tg10">CIA 국장 "이달 말 바닥"</div><div class="lab" id="l10">47년 만에 처음? (주장)</div>')
J.append(f'tl.fromTo("#oil10",{{scaleY:0.7}},{{scaleY:0.02,duration:2.6,ease:"power2.in"}},{T("s10", 0.6)});')
pop("#tg10", T("s10", 0.3)); pop("#l10", T("s10", 3.6))

# s11 : 몰래 수출
frag("s11", '<div class="tag yel" id="tg11">월스트리트저널</div><div class="big yel" id="n11">0차례+</div><div class="lab" id="l11">봉쇄 피해 몰래 수출</div>'
     '<div class="pill" id="p11">약 10억 달러어치</div>')
pop("#tg11", T("s11", 0.2)); count("#n11", T("s11", 1.4), 0, 180, 1.4, "times"); pop("#l11", T("s11", 1.6)); pop("#p11", T("s11", 4.8))

# s12 : 정전
days = "".join(f'<i class="{"off" if k in (0, 2, 4) else ""}">{d}</i>' for k, d in enumerate("월화수목금토일"))
frag("s12", f'<div class="bulb" id="bb12">💡</div><div class="week">{days}</div><div class="pill red" id="p12">주 3회 · 2시간씩 정전</div>'
     '<div class="lab" id="l12">테헤란</div>')
J.append(f'tl.to("#bb12",{{opacity:0.15,duration:0.08,yoyo:true,repeat:5}},{T("s12", 2.0)});')
J.append(f'tl.fromTo("#g_s12 .week i.off",{{backgroundColor:"#1c2546"}},{{backgroundColor:"#000",color:"#555",duration:0.2,stagger:0.3}},{T("s12", 2.4)});')
pop("#p12", T("s12", 3.6)); pop("#l12", T("s12", 0.2))

# s13 : 트럭 파업
mapon("s13", IRC[0], IRC[1], 2.2)
J.append(f'tl.fromTo("#g30 .tk",{{opacity:0}},{{opacity:1,duration:0.15,stagger:0.07}},{T("s13", 0.4)});')
J.append(f'tl.to("#g30",{{opacity:0,duration:0.2}},{E("s13"):.3f});')
frag("s13", '<div class="tag yel" id="tg13">🚚 화물트럭 파업 30개 도시</div><div class="lab" id="l13">이란 인터내셔널(반정부 매체) 보도</div>')
pop("#tg13", T("s13", 0.6)); pop("#l13", T("s13", 2.6))
mapoff("s13")

# s14 : 1월 달력
frag("s14", '<div class="calbig" id="cb14"><div class="ch">1월</div><div class="cq">?</div></div><div class="pill red" id="p14">작년 시위 1주년</div>')
pop("#cb14", T("s14", 0.2), 0.5, "rotation:-10,scale:0.5"); pop("#p14", T("s14", 2.2))

# s15 : 요약
frag("s15", '<div class="report" id="rp15"><div class="rh">한 줄 요약</div><div class="rl">⚔️ 전쟁</div><div class="rl red">👛 + 지갑</div></div>')
pop("#rp15", T("s15", 0.2), 0.5, "rotation:-12,scale:0.5")

# s16 : 우리와는
frag("s16", '<div class="chain"><div class="card" id="k1">🇮🇷 이란이 버틸수록</div><div class="card" id="k2">🌊 호르무즈 오래 막힘</div>'
     '<div class="card red" id="k3">⛽ 기름값 걱정 길어짐</div></div>')
for i, off in ((1, 0.5), (2, 2.0), (3, 3.2)):
    pop(f"#k{i}", T("s16", off), 0.4, "x:-300")

# s17 : 다음 편
frag("s17", '<div class="duo d17"><div class="bx red" id="bx171">러시아</div><div class="brk" id="br17">🎄</div><div class="bx blue" id="bx172">우크라이나</div></div>'
     '<div class="pill yel" id="p17">성탄절 전에 끝날까?</div><div class="next" id="nx17">다음 편 ▶ 러시아·우크라이나</div>')
pop("#bx171", T("s17", 0.4), 0.4, "x:-300"); pop("#bx172", T("s17", 0.6), 0.4, "x:300"); pop("#br17", T("s17", 2.4))
pop("#p17", T("s17", 3.0)); pop("#nx17", T("s17", 5.0), 0.4, "x:300")

# s18 : 질문
frag("s18", '<div class="vs"><div class="btn blue" id="bt1">버틴다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">못 버틴다</div></div>'
     '<div class="cm" id="cm18">💬 댓글로!</div><div class="src" id="nb18">출처: 이란 통계청·중앙은행(이란 인터내셔널·라틴타임스 인용), 인베스팅닷컴, 뉴시스, 뉴스1(CIA 국장·WSJ), Ynet, 알자지라</div>',
     end=TOTAL + 1)
pop("#bt1", T("s18", 0.3)); pop("#bt2", T("s18", 0.7)); pop("#cm18", T("s18", 1.4)); pop("#nb18", T("s18", 1.8))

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
.pill{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:880px;white-space:nowrap;background:#fff;color:#111;font-family:NGX;font-size:52px;padding:18px 36px;border-radius:60px}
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
#tg07d{left:130px;top:380px}#tg07e{right:200px;top:470px}#tg12{left:0;right:0;margin:0 auto;width:fit-content;top:1040px}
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
#tg10{left:0;right:0;margin:0 auto;width:fit-content;top:330px}
.xmark{position:absolute;left:0;right:0;top:560px;text-align:center;font-family:NGX;font-size:300px;color:var(--red);text-shadow:0 0 30px #000}
#st11{top:320px;left:290px;width:500px;font-size:84px}
.need{position:absolute;left:120px;right:120px;top:760px}
.nr{display:flex;align-items:center;gap:20px;margin-bottom:46px;font-family:NGX;font-size:44px}
.nr span{width:100px}.nr b{width:230px;color:var(--yel);font-size:40px}
.nbar{position:relative;flex:1;height:56px;background:#1c2546;border-radius:28px;overflow:hidden}
.nf{height:100%;width:100%;background:#2F7BFF;transform-origin:0 50%}
.nbar i{position:absolute;top:0;bottom:0;width:6px;background:var(--yel)}
#g_s12 .chain{top:330px}#p12{top:1000px}
#tg13{left:0;right:0;margin:0 auto;width:fit-content;top:330px}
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
#tg01{left:0;right:0;margin:0 auto;width:fit-content;top:430px}#p01{top:1010px}
.pc.solo{position:absolute;left:340px;top:560px;width:400px}
.rfg.yel2{stroke:var(--yel)}
#b02{top:330px;font-size:96px}
#tg03{left:0;right:0;margin:0 auto;width:fit-content;top:330px}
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
#tg07,#tg08{left:0;right:0;margin:0 auto;width:fit-content;top:320px}#tg08b{left:0;right:0;margin:0 auto;width:fit-content;top:420px}
.stamp2{position:absolute;left:600px;top:900px;width:400px;border:10px solid var(--red);color:var(--red);background:#0a0f1fdd;
  font-family:NGX;font-size:56px;text-align:center;padding:12px;border-radius:20px;transform:rotate(-8deg)}
.stamp2 small{font-size:38px}
#rp09{height:560px}.q2{color:var(--red);font-size:64px}
#tg10{left:0;right:0;margin:0 auto;width:fit-content;top:320px}#tg10b{left:0;right:0;margin:0 auto;width:fit-content;top:1010px}
#b11{top:390px;font-size:130px}
.cards{position:absolute;left:110px;right:110px;top:600px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px;perspective:900px}
.cd{height:200px;border-radius:18px;background:#1c2546;border:3px solid #33407a;display:flex;align-items:center;justify-content:center;font-family:NGX;font-size:80px;color:var(--dim)}
.cd .fr{display:none;font-size:32px;word-break:keep-all;color:#111;text-align:center;line-height:1.25;padding:8px;align-items:center;justify-content:center}
.cd.on{background:var(--yel);border-color:var(--yel)}
#b13{top:320px;font-size:120px}#l13b{top:490px}
.duo.d13{top:600px}.d13 .bx{flex-direction:column}.tn.red{color:#fff}.duo.d13 .bx{height:240px}
#tg14{left:0;right:0;margin:0 auto;width:fit-content;top:330px}
#tg16{left:0;right:0;margin:0 auto;width:fit-content;top:330px}
.pump{position:absolute;left:150px;width:560px;top:330px;background:#1c2546;border-radius:26px;padding:30px;text-align:center}
.pump.p2{left:370px;top:640px;border:4px solid var(--red)}
.ph2{font-family:NGX;font-size:44px;color:var(--dim)}.pn{font-family:NGX;font-size:110px}.pd{font-family:NGX;font-size:40px}
#p17{top:1000px}
#rp18{height:440px}
#n19{top:440px;font-size:220px}#nx19{top:1000px}
#nb20{top:1060px}.btn{font-size:64px;padding:36px}#cm20{top:960px}
/* ep04 */
.mlab.sm2{font-size:22px}
#g_s01 #tg01{top:430px}
.tk{font-size:16px}.shp{font-size:22px}
#tg01{left:0;right:0;margin:0 auto;width:fit-content;top:330px}#p01{top:1010px}
#g_s02 .lab.top{font-size:40px}#n02{top:430px;font-size:240px}
.food{position:absolute;left:0;right:0;top:780px;text-align:center;font-family:NGX;font-size:80px}.food b{color:var(--red)}
.b.orange{background:#ff7a45}#p03{top:1040px}
#n04{top:420px;font-size:150px}#l04{top:600px}
.cash{position:absolute;left:300px;right:300px;top:700px;height:240px;display:flex;gap:10px;align-items:flex-end}
.cash i{flex:1;height:100%;background:linear-gradient(#7fd18b,#3e8f4c);border-radius:6px}
.yr{position:absolute;left:0;right:0;top:980px;display:flex;justify-content:center;gap:200px;font-family:NGX;font-size:44px;color:var(--dim)}
#p05{top:310px}.shops{position:absolute;left:120px;right:120px;top:470px;display:flex;gap:24px}
.shop{flex:1;height:340px;background:#2a3560;border-radius:14px;position:relative;overflow:hidden}
.aw{height:60px;background:repeating-linear-gradient(90deg,#FF4D5E 0 30px,#fff 30px 60px)}
.sh{position:absolute;left:0;right:0;top:60px;bottom:0;background:repeating-linear-gradient(#9aa3bf 0 18px,#6f7896 18px 24px)}
#l05{top:870px;color:#fff;font-family:NGX}
#tg06{left:0;right:0;margin:0 auto;width:fit-content;top:330px}#tg06b{left:0;right:0;margin:0 auto;width:fit-content;top:1010px}
#p07{top:310px}.who{position:absolute;left:340px;top:450px;width:400px;text-align:center}
.who .sil{font-size:260px;filter:grayscale(1)}.who .nm{font-family:NGX;font-size:56px;line-height:1.2}
.xmark.sm2{top:40px;font-size:300px}
#p08{top:310px}.duo2{position:absolute;left:80px;right:80px;top:450px;display:flex;align-items:center;justify-content:space-around}
.duo2 .who{position:static;width:340px}.who.dim{opacity:.35}.who.on .nm{color:var(--yel)}
#tg08{left:0;right:0;margin:0 auto;width:fit-content;top:1000px}
#tg09{left:0;right:0;margin:0 auto;width:fit-content;top:330px}#p09{top:1010px}
.tank{position:absolute;left:390px;top:420px;width:300px;height:440px;border:8px solid #cfd6ea;border-radius:30px;overflow:hidden}
.oil{position:absolute;left:0;right:0;bottom:0;height:100%;background:linear-gradient(#333,#111);transform-origin:50% 100%}
.tv{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;font-size:120px}
#tg10{left:0;right:0;margin:0 auto;width:fit-content;top:890px}#l10{top:1000px;color:#fff}
#tg11{left:0;right:0;margin:0 auto;width:fit-content;top:320px}#n11{top:460px;font-size:170px}#l11{top:680px;color:#fff}#p11{top:860px}
.bulb{position:absolute;left:0;right:0;top:300px;text-align:center;font-size:200px}
.week{position:absolute;left:120px;right:120px;top:600px;display:flex;gap:12px}
.week i{flex:1;font-style:normal;text-align:center;background:#1c2546;border-radius:14px;padding:30px 0;font-family:NGX;font-size:46px}
#p12{top:820px}#l12{top:540px;display:none}
#tg13{left:0;right:0;margin:0 auto;width:fit-content;top:330px}#l13{top:1040px;font-size:34px;color:#fff}
.calbig{position:absolute;left:340px;top:380px;width:400px;height:440px;background:#fff;border-radius:24px;overflow:hidden;color:#111;text-align:center}
.ch{background:var(--red);color:#fff;font-family:NGX;font-size:80px;padding:20px}.cq{font-family:NGX;font-size:260px;color:var(--red)}
#p14{top:900px}#rp15{height:460px}
.duo.d17 .bx{font-size:52px;height:220px}.duo.d17{top:440px}#p17{top:760px}#nx17{top:1000px}
#nb18{top:1060px}.btn{font-size:72px;padding:36px}#cm18{top:960px}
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
function F_times(v){return Math.round(v)+'차례+'}
function F_ship(v){return Math.round(v)+'척'}
function F_comma(v){return Math.round(v).toLocaleString('ko-KR')}
function F_won(v){return Math.round(v).toLocaleString('ko-KR')+'원'}
"""

TICK = ("이란 물가 +91% (통계청) · 먹거리 +114% · 1달러 = 300만 리알 · 테헤란 주 3회 정전 · 트럭 파업 30개 도시 · " * 6)
J.append(f'tl.fromTo("#tickin",{{x:0}},{{x:-3200,duration:{TOTAL},ease:"none"}},0);')
html = f"""<!doctype html>
<html lang="ko">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="grain"></div><div id="gridbg"></div><div id="tick"><div id="tickin">{TICK}</div></div>
<div id="mapwrap">{svg_map}</div>
<div id="top"><span class="badge">지도로 보는 세계</span><span class="ttl">4편 · 물가 91%, 이란은 버틸 수 있을까</span></div>
{''.join(H)}
{''.join(caps_html)}
<audio id="narr" class="clip" src="assets/narration.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
gsap.set("#map",{{x:{540 - IRC[0]*1.2:.1f},y:{450 - IRC[1]*1.2:.1f},scale:1.2}});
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
