"""[정보] 9편 「외국인은 왜 200조를 팔았나」 HyperFrames 프로젝트 만들기.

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
KEY = ["200조", "역대 최대", "103조", "170조", "222조", "85%", "삼성전자", "SK하이닉스", "1조", "5863억", "AI 걱정", "비중 맞추기", "금리", "칩 달러", "개인", "반도체", "다섯 가지", "투자 권유"]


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



R = MAP.get("routes", {})


def mapon(sid, cx, cy, s, off=-0.1):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.3}},{T(sid) + off:.3f});')
    cam(T(sid), cx, cy, s, 0.05)


def mapoff(sid):
    J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.25}},{E(sid):.3f});')


def C(i, cls, inner, top, st=""):
    """가운데 정렬 상자(top 위치 지정)."""
    return f'<div id="{i}" class="{cls} ctr" style="top:{top}px;{st}">{inner}</div>'


def bars(i, items, top=420, h=420, maxv=None):
    """막대그래프: items = [(아래 글자, 값, 색, 위 글자)]."""
    maxv = maxv or max(v for _, v, _, _ in items)
    cols = "".join(f'<div class="col"><div class="dn" style="color:{c}">{vt}</div>'
                   f'<div class="b" id="{i}b{k}" style="height:{max(h * v / maxv, 8):.0f}px;background:{c}"></div>'
                   f'<div class="lab">{lb}</div></div>' for k, (lb, v, c, vt) in enumerate(items))
    return f'<div class="barsx" id="{i}" style="top:{top}px">{cols}</div>'


def growbars(i, n, at, gap=0.35):
    for k in range(n):
        J.append(f'tl.fromTo("#{i}b{k}",{{scaleY:0}},{{scaleY:1,duration:0.6,ease:"power2.out"}},{at + k * gap:.3f});')


def cards(i, items, top=400, cls=""):
    """세로 카드 목록: items = [(글자, 색 클래스)]."""
    inner = "".join(f'<div class="card {c}" id="{i}{k}">{t}</div>' for k, (t, c) in enumerate(items))
    return f'<div class="chain {cls}" style="top:{top}px">{inner}</div>'


def popcards(i, n, at, gap=0.5, frm="x:-300"):
    for k in range(n):
        pop(f"#{i}{k}", at + k * gap, 0.35, frm)


def src(i, text, top=1050):
    return f'<div class="src" id="{i}" style="top:{top}px">{text}</div>'

KEY5 = ["200조", "역대 최대", "103조", "170조", "222조", "85%", "삼성전자", "SK하이닉스", "1조", "5863억", "AI 걱정", "비중 맞추기", "금리", "칩 달러", "개인", "반도체", "다섯 가지", "투자 권유"]
TICK_TEXT = "외국인 코스피 순매도 연간 200조 원 넘어 · 11월 중순 누적 222조 원 · 매도의 약 85% 삼성전자·SK하이닉스 · 12/7 -5,863억 원 · "
KR, US = P["KR"], P["US"]
arw = (arrow("ao1", KR[0] + 30, KR[1] - 10, US[0] - 120, US[1] - 20, "#FF4D5E", -300, 10)
)
map_over = arw
pins = (f'<g transform="translate({KR[0]},{KR[1]})"><g id="pinKR"><circle r="12" fill="#FF4D5E"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">코스피</text></g></g>')

# s01 : 지도 · 돈이 빠져나감
mapon("s01", 1660, 470, 0.6)
J.append(f'tl.set("#hlKR",{{fill:"#FF4D5E",fillOpacity:0.7}},0);')
pop("#pinKR", T("s01", 0.2)); draw("#ao1", T("s01", 0.6), 1.2); 
frag("s01", '<div class="big red ctr" id="e9n1" style="top:840px;font-size:170px">0조</div>')
count("#e9n1", T("s01", 1.6), 0, 200, 1.2, "jop")
mapoff("s01")
# s02 누적 계단
frag("s02", C("e9l2", "lab", "외국인 누적 순매도", 300) + bars("e9b2", [("6월 초", 103, "#FF7A45", "103조"), ("9월 초", 170, "#FF4D5E", "170조"), ("11월 중순", 222, "#d4002a", "222조")], 420, 520, 222))
growbars("e9b2", 3, T("s02", 0.2), 1.7)
# s03 85%
frag("s03", '<div class="circs" style="top:330px"><div id="e9c1" style="width:420px;height:420px;background:#FF4D5E;font-size:110px">85%</div></div>'
     + '<div class="row" style="top:900px"><div class="card" id="e9k1">삼성전자</div><div class="card" id="e9k2">SK하이닉스</div></div>')
pop("#e9c1", T("s03", 0.4), 0.5, "scale:0.2"); pop("#e9k1", T("s03", 2.4), 0.35, "x:-300"); pop("#e9k2", T("s03", 2.9), 0.35, "x:300")
# s04~s05 12월 하루하루
def daily(i, items, top=330):
    # items = [(날짜, 값(억), 글자)] : 위=매수(초록), 아래=매도(빨강)
    mx = max(abs(v) for _, v, _ in items)
    cols = ""
    for k, (d, v, t) in enumerate(items):
        h = 180 * abs(v) / mx
        if v >= 0:
            cols += (f'<div class="dc"><div class="dv" style="font-size:30px;top:{260 - h - 54:.0f}px;color:#5de08a">{t}</div>'
                     f'<div class="bb" id="{i}{k}" style="top:{260 - h:.0f}px;height:{h:.0f}px;background:#5de08a"></div>'
                     f'<div class="dl" style="top:530px">{d}</div></div>')
        else:
            cols += (f'<div class="dc"><div class="bb dn2" id="{i}{k}" style="top:264px;height:{h:.0f}px;background:#FF4D5E"></div>'
                     f'<div class="dv" style="font-size:30px;top:{264 + h + 10:.0f}px;color:#FF4D5E">{t}</div>'
                     f'<div class="dl" style="top:530px">{d}</div></div>')
    return f'<div class="daily" style="top:{top}px"><div class="zero" style="top:260px;left:0;right:0"></div>{cols}</div>'


DAYS = [("12/1", 10000, "+1조 넘게"), ("12/4", -10000, "-1조 넘게"), ("12/7", -5863, "-5863억"), ("12/8", -10000, "-1조 넘게")]
frag("s04", C("e9l4", "lab", "12월 · 외국인 하루 매매", 300) + daily("e9d4", DAYS))
J.append(f'tl.fromTo("#e9d40",{{scaleY:0}},{{scaleY:1,duration:0.5}},{T("s04", 0.6):.3f});')
J.append(f'tl.fromTo("#e9d41",{{scaleY:0}},{{scaleY:1,duration:0.5}},{T("s04", 2.6):.3f});')
J.append(f'tl.set("#e9d42,#e9d43",{{scaleY:0}},{T("s04"):.3f});')
frag("s05", C("e9l5", "lab", "12월 · 외국인 하루 매매", 300) + daily("e9d5", DAYS))
J.append(f'tl.set("#e9d50,#e9d51",{{scaleY:1}},{T("s05") - 0.05:.3f});')
J.append(f'tl.fromTo("#e9d52",{{scaleY:0}},{{scaleY:1,duration:0.5}},{T("s05", 0.3):.3f});')
J.append(f'tl.fromTo("#e9d53",{{scaleY:0}},{{scaleY:1,duration:0.5}},{T("s05", 2.0):.3f});')
# s06 이유 1
frag("s06", C("e9t6", "tag red", "이유 ① AI 걱정", 320) + cards("e9k6", [("🟩 엔비디아 · 보고서 연기", ""), ("🤖 오픈AI · 매출 목표 미달", ""), ("💾 반도체 흔들", "red")], 480))
pop("#e9t6", T("s06", 0.1)); popcards("e9k6", 3, T("s06", 1.4), 1.8)
# s07~s08 비중 맞추기
frag("s07", C("e9t7", "tag yel", "이유 ② 해석 A · 비중 맞추기", 320) + C("e9i7", "ico", "⚖️", 520, "font-size:240px"))
pop("#e9t7", T("s07", 0.1)); pop("#e9i7", T("s07", 1.0), 0.5, "rotation:-25")
frag("s08", cards("e9k8", [("📈 한국 주식 비중 커짐", ""), ("📏 펀드가 정한 비율 넘침", ""), ("🤖 자동으로 매도", "yel2")], 400))
popcards("e9k8", 3, T("s08", 0.2), 1.6)
# s09 해석 B
frag("s09", C("e9t9", "tag blue", "해석 B · 이익 계속될까?", 320) + C("e9i9", "ico", "🤔", 520, "font-size:240px") + C("e9p9", "pill", "💾 반도체 이익 의심", 860))
pop("#e9t9", T("s09", 0.1)); pop("#e9i9", T("s09", 0.8)); pop("#e9p9", T("s09", 2.0))
# s10 금리
frag("s10", C("e9t10", "tag red", "이유 ③ 미국 금리 ↑", 320) + '<div class="duo" style="top:500px"><div class="bx blue" id="e9x1">🇰🇷<small>이자 낮음</small></div>'
     '<div class="brk vsx">💵→</div><div class="bx red" id="e9x2">🇺🇸<small>이자 높음</small></div></div>')
pop("#e9t10", T("s10", 0.1)); pop("#e9x1", T("s10", 1.2), 0.4, "x:-300"); pop("#e9x2", T("s10", 2.2), 0.4, "x:300")
# s11
frag("s11", '<div class="duo" style="top:380px"><div class="bx red" id="e9y1">💸<small>외국인 매도</small></div><div class="brk vsx" style="font-size:60px">그래도</div>'
     '<div class="bx blue" id="e9y2">💪<small>원화 강세</small></div></div>' + C("e9p11", "pill yel", "6편 · 💾 칩 달러 덕분", 860))
pop("#e9y1", T("s11", 0.2), 0.4, "x:-300"); pop("#e9y2", T("s11", 1.6), 0.4, "x:300"); pop("#e9p11", T("s11", 3.0))
# s12
frag("s12", cards("e9k12", [("🌏 외국인 매도", "red"), ("🙋 개인이 받아 줌", ""), ("⚠️ 12월엔 개인도 매도", "yel2")], 400))
popcards("e9k12", 3, T("s12", 0.2), 1.8)
# s13
frag("s13", '<div class="report" id="e9rp"><div class="rh">한 줄 요약</div><div class="rl">외국인 매도</div><div class="rl red">💾 반도체 2곳</div></div>')
pop("#e9rp", T("s13", 0.2), 0.5, "rotation:-12,scale:0.5")
# s14
frag("s14", '<div id="lights" style="opacity:1;visibility:inherit"><i id="e9g0">1</i><i id="e9g1">2</i><i id="e9g2">3</i><i id="e9g3">4</i><i id="e9g4">5</i></div>'
     + C("e9p14", "pill yel", "바닥 신호 다섯 가지", 560) + '<div class="next" id="e9nx">다음 편 ▶ 바닥 신호 5가지</div>')
for k in range(5):
    pop(f"#e9g{k}", T("s14", 0.6 + k * 0.25), 0.3, "scale:0.3")
pop("#e9p14", T("s14", 2.0)); pop("#e9nx", T("s14", 3.0), 0.4, "x:300")
# s15
frag("s15", '<div class="vs"><div class="btn blue" id="bt1">곧 돌아온다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">아직 멀었다</div></div>'
     '<div class="cm" id="e9cm">💬 댓글로!</div>' + src("e9nb", "출처: 헤럴드경제(222조·85%), 뉴스1·서울경제(103조), 와우TV(9월), 뉴스핌·뉴데일리(12월 매매), 파이낸셜뉴스(개인 매도) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s15", 0.3)); pop("#bt2", T("s15", 0.7)); pop("#e9cm", T("s15", 1.4)); pop("#e9nb", T("s15", 1.8))

hlpaths = "".join(f'<path id="hl{k}" d="{MAP["hl"][k]}" fill="{c}" fill-opacity="{o}" stroke="{s}" stroke-width="1.2"/>'
                  for k, c, o, s in (("US", "#1a2342", 1, "#5de08a"), ("KR", "#1a2342", 1, "#FF4D5E")))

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
/* ep05 */
.mlab.sm3{font-size:13px}
.bolt{font-size:20px}
.duo.d01{top:420px}.d01 .bx{flex-direction:column;font-size:150px;height:340px}.d01 .bx small{font-size:52px;opacity:1}.d01 .vsx{font-size:70px}
#p01{top:880px}
#tg02{left:0;right:0;margin:0 auto;width:fit-content;top:320px}
.seats{position:absolute;left:0;right:0;top:830px;display:flex;justify-content:center;gap:20px}
.seats .s{font-family:NGX;font-size:44px;padding:16px 26px;border-radius:16px;background:#1c2546;border:3px solid #fff}
.seats .ru{border-color:var(--red)}.seats .ua{border-color:var(--blue)}
#p02{top:960px}
.okbig{position:absolute;left:0;right:0;top:420px;text-align:center;font-family:NGX;font-size:300px;color:#5de08a}
#g_s03 #p03{top:820px;font-size:72px}
.chain.c04{top:440px}.chain.c08{top:420px}
.tar2{font-family:NGX;font-size:80px;color:var(--dim)}
.card.yel2{background:var(--yel);border-color:var(--yel);color:#111}
#l08{top:1000px}
.who .nm small{font-size:40px;color:var(--dim)}
#tg05,#tg13,#tg14{left:0;right:0;margin:0 auto;width:fit-content;top:960px}
#pp06{top:440px}.pl2{font-size:44px;color:#444;margin-top:18px}
#p07{top:320px}#q07{top:520px;font-size:64px}#g_s07 .xmark.sm2{top:640px;font-size:240px;opacity:.85}
#tg09{left:0;right:0;margin:0 auto;width:fit-content;top:300px}
.nums{position:absolute;left:100px;right:100px;top:930px;display:flex;justify-content:space-around;text-align:center}
.nums b{display:block;font-family:NGX;font-size:110px;color:var(--red);text-shadow:0 0 20px #000}.nums span{font-size:40px;color:#fff;text-shadow:0 0 10px #000}
#tg10,#tg11,#tg12{left:0;right:0;margin:0 auto;width:fit-content;top:300px}#g_s10 #p10{top:1000px}
#g_s12 #p12{top:950px}#l12{top:1070px;font-size:30px;color:#cfd6ea;display:block}
#tg15{left:0;right:0;margin:0 auto;width:fit-content;top:300px}#cb15{top:420px}#cb15 .ch{font-size:70px}#cb15 .cq{font-size:200px;line-height:320px}#g_s15 #p15{top:900px;font-size:44px}
#cb16{top:340px}#cb16 .ch{font-size:66px}#cb16 .cq{font-size:200px;line-height:320px}#g_s16 #p16{top:860px}
#rp17{height:440px}
#nx18{top:960px}
#nb19{top:1050px}.btn{font-size:64px;padding:36px}#cm19{top:960px}
/* 6편~ 공통 */
.ctr{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;max-width:860px;text-align:center}
.tag.ctr{white-space:nowrap}
.barsx{position:absolute;left:100px;right:100px;display:flex;gap:40px;align-items:flex-end;justify-content:center}
.barsx .col{height:auto;gap:12px}.barsx .b{width:170px;border-radius:14px 14px 0 0;transform-origin:50% 100%}
.barsx .lab{position:static;font-size:38px;color:#fff}.barsx .dn{font-size:52px}
.mlab.w{font-size:44px}.mlab.k{font-size:20px}
.ico{font-size:200px;line-height:1}
.row{position:absolute;left:100px;right:100px;display:flex;justify-content:center;gap:28px}
.row .card{width:auto;flex:1;padding:26px 10px;font-size:44px}
.card small{display:block;font-size:34px;color:var(--dim);margin-top:8px}
.card.red small,.card.yel2 small{color:#222}
.stampx{position:absolute;border:12px solid var(--red);color:var(--red);font-family:NGX;font-size:110px;padding:14px 40px;border-radius:24px;transform:rotate(-8deg);background:#0a0f1fcc}
.steps{position:absolute;left:110px;right:110px;display:flex;gap:14px;align-items:flex-end;height:460px}
.steps .col{flex:1;height:100%;justify-content:flex-end;gap:8px}
.steps .b{width:100%;border-radius:10px 10px 0 0;background:var(--blue);transform-origin:50% 100%}
.steps .lab{position:static;font-size:28px;color:#fff}.steps .dn{font-size:30px}
.daily{position:absolute;left:120px;right:120px;height:560px;display:flex;gap:30px}
.daily .dc{flex:1;position:relative}
.daily .zero{position:absolute;left:100px;right:100px;height:4px;background:#3a4670}
.daily .bb{position:absolute;left:20%;right:20%;border-radius:10px;transform-origin:50% 100%}
.daily .bb.dn2{transform-origin:50% 0%}
.daily .dl{position:absolute;left:0;right:0;text-align:center;font-family:NGX;font-size:40px}
.daily .dv{position:absolute;left:-20px;right:-20px;text-align:center;font-family:NGX;font-size:38px}
#lights{position:absolute;left:0;right:0;top:300px;display:flex;justify-content:center;gap:26px;opacity:0;visibility:hidden}
#lights i{width:120px;height:120px;border-radius:50%;background:#1c2546;border:5px solid #33407a;font-style:normal;font-family:NGX;font-size:56px;display:flex;align-items:center;justify-content:center;color:#5a6690}
.weeks{position:absolute;left:140px;right:140px;display:flex;gap:16px}
.weeks i{flex:1;height:120px;border-radius:16px;background:#1c2546;font-style:normal;font-family:NGX;font-size:34px;display:flex;align-items:center;justify-content:center}
.circs{position:absolute;left:100px;right:100px;height:520px;display:flex;align-items:center;justify-content:center;gap:70px}
.circs div{border-radius:50%;display:flex;align-items:center;justify-content:center;text-align:center;font-family:NGX}
.range{position:absolute;left:120px;right:120px}
.rrow{display:flex;align-items:center;gap:20px;margin-bottom:60px;font-family:NGX;font-size:42px}
.rrow span.n{width:180px}
.rbar{position:relative;flex:1;height:70px;background:#1c2546;border-radius:35px}
.rbar i{position:absolute;top:0;bottom:0;border-radius:35px;background:linear-gradient(90deg,var(--red),var(--yel),#5de08a);transform-origin:0 50%}
.rbar b{position:absolute;top:80px;font-size:34px;color:var(--dim);transform:translateX(-50%)}
.chip{font-size:44px}
.duo.d01{top:480px}

.cap{position:absolute;left:110px;right:200px;top:1140px;text-align:center;font-family:NGX;font-size:58px;line-height:1.2;color:#fff;
  text-shadow:0 0 6px #000,3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000,0 4px 14px #000;opacity:0;visibility:hidden}
.cap b{color:var(--yel)}
"""

FMT = """
function F_eokd(v){return Math.round(v).toLocaleString('ko-KR')+'억 달러'}
function F_jop(v){return Math.round(v)+'조'}
function F_jo2(v){return v.toFixed(2)+'조'}
function F_p1(v){return v.toFixed(1)+'%'}
function F_p2(v){return v.toFixed(2)+'%'}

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

TICK = (TICK_TEXT * 6)
J.append(f'tl.fromTo("#tickin",{{x:0}},{{x:-3200,duration:{TOTAL},ease:"none"}},0);')
html = f"""<!doctype html>
<html lang="ko">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="grain"></div><div id="gridbg"></div><div id="tick"><div id="tickin">{TICK}</div></div>
<div id="mapwrap">{svg_map}</div>
<div id="top"><span class="badge">지도로 보는 세계</span><span class="ttl">9편 · 외국인은 왜 200조를 팔았나</span></div>
{''.join(H)}
{''.join(caps_html)}
<audio id="narr" class="clip" src="assets/narration.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
gsap.set("#map",{{x:-456.0,y:168.0,scale:0.6}});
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
