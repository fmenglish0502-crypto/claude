"""[정보] 1편 「코스피는 왜 반토막 났을까」 HyperFrames 프로젝트 만들기.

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
KEY = ["5%", "5241", "8000", "650만", "500억", "20%", "5.92%", "사이드카", "절반", "10조 4천억", "11.7%", "9579억", "폭락", "650만 원",
       "금리", "환율", "관세", "빚투", "증시안정펀드", "18년", "성적표", "미국 선거", "트럼프", "투자 권유", "오픈AI", "삼성전자", "SK하이닉스"]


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


KR, US, CN = P["KR"], P["US"], P["CN"]
# 지도 위 화살표·핀 (지도와 함께 움직임)
map_over = "".join([
    arrow("a_us_kr", US[0], US[1], KR[0] + 40, KR[1], "#FF5A6A", -260),
    arrow("a_kr_us", KR[0] + 40, KR[1], US[0], US[1], "#4DA3FF", -330),
    arrow("a_out1", KR[0], KR[1], US[0] - 40, US[1] - 20, "#FFD23F", -420, 14),
    arrow("a_out2", KR[0], KR[1], 1500, 1250, "#FFD23F", 120, 10),
    arrow("a_out3", KR[0], KR[1], 1900, 300, "#FFD23F", -200, 10),
    arrow("a_cn_us", CN[0], CN[1], US[0], US[1] + 40, "#FFB020", -380, 12),
    arrow("a_us_cn", US[0], US[1] + 40, CN[0], CN[1] + 30, "#FF5A6A", 160, 12),
])
pins = "".join(f'<g id="pin{k}" transform="translate({P[k][0]:.0f},{P[k][1]:.0f})"><circle r="26" fill="{c}" opacity="0.25"/>'
               f'<circle r="11" fill="{c}"/><text y="-40" text-anchor="middle" class="mlab">{lab}</text></g>'
               for k, c, lab in (("KR", "#4DA3FF", "한국"), ("US", "#FF5A6A", "미국"), ("CN", "#FFB020", "중국")))

# s01 ~ s02b : 숫자
frag("s01", '<div class="big red" id="n01">-0.00%</div><div class="lab" id="l01">오늘 코스피 하루</div>'
     '<div class="pill" id="p01">범인은 한국이 아니다?</div>')
count("#n01", T("s01", 0.1), 0, -5.01, 1.2, "pct")
pop("#l01", T("s01", 0.2))
pop("#p01", T("s01", 2.4))
J.append(f'tl.fromTo("#n01",{{x:-6}},{{x:6,duration:0.06,repeat:9,yoyo:true}},{T("s01", 1.3)});')

frag("s02", '<svg class="chart" viewBox="0 0 900 600"><line x1="60" y1="520" x2="860" y2="520" class="axis"/>'
     '<polyline id="ln02" points="80,120 250,150 400,110 520,260 640,420 760,330 840,400" class="line" pathLength="100" '
     'stroke-dasharray="100 120" stroke-dashoffset="110"/>'
     '<circle id="d02a" cx="400" cy="110" r="14" fill="#FFD23F"/><circle id="d02b" cx="840" cy="400" r="16" fill="#FF4D5E"/>'
     '<text id="t02a" x="400" y="80" class="clab">8000+ (여름)</text><text id="t02b" x="860" y="470" class="clab red" style="text-anchor:end">5241 (오늘)</text>'
     '</svg><div class="big red sm" id="n02">-35%</div>')
draw("#ln02", T("s02", 0.1), 2.0)
pop("#d02a", T("s02", 0.6)); pop("#t02a", T("s02", 0.6))
pop("#d02b", T("s02", 2.2)); pop("#t02b", T("s02", 2.2))
pop("#n02", T("s02", 3.6))

frag("s02b", '<div class="wallet"><div class="wlab">내 계좌</div><div class="bar"><div id="wb" class="fill"></div></div>'
     '<div class="big sm" id="n02b">1,000만 원</div></div>')
J.append(f'tl.fromTo("#wb",{{scaleX:1}},{{scaleX:0.65,duration:1.6,ease:"power2.inOut"}},{T("s02b", 1.6)});')
count("#n02b", T("s02b", 1.6), 1000, 650, 1.6, "man")

# s03 : 장중 그래프 + 신문
frag("s03", '<svg class="chart" viewBox="0 0 900 600"><line x1="60" y1="300" x2="860" y2="300" class="axis dash"/>'
     '<polyline id="ln03" points="80,300 200,270 320,240 420,220 470,230 520,330 600,420 700,470 840,490" class="line" '
     'pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/>'
     '<text x="80" y="560" class="clab sm">09:00</text><text x="470" y="560" class="clab sm">점심</text><text x="840" y="560" class="clab sm">15:30</text>'
     '</svg><div class="paper" id="pp03"><div class="ph">WALL STREET</div><div class="pt">속보</div></div>')
draw("#ln03", T("s03", 0.0), 4.2)
pop("#pp03", T("s03", 2.4), 0.5, "scale:2,rotation:-25")

# s04 : 신문 기사
frag("s04", '<div class="paper big2" id="pp04"><div class="ph">WSJ</div><div class="pt">오픈AI 매출, 두 달째 제자리</div>'
     '<div class="big yel" id="n04">$0억</div><div class="lab">1년 매출(환산)</div></div>')
pop("#pp04", T("s04", 0.1), 0.5, "y:300")
count("#n04", T("s04", 2.6), 0, 500, 1.4, "dol")

# s05 : 예상 vs 실제
frag("s05", '<div class="bars"><div class="col"><div class="b gray" id="b05a"></div><div class="lab">회사 예상</div></div>'
     '<div class="col"><div class="b red" id="b05b"></div><div class="lab">실제</div></div></div>'
     '<div class="pill red" id="p05">-20%</div><div class="dom" id="dm05">미국 선물 ↓ → 코스피 ↓</div>')
J.append(f'tl.fromTo("#b05a",{{scaleY:0}},{{scaleY:1,duration:0.8,ease:"power3.out"}},{T("s05", 0.2)});')
J.append(f'tl.fromTo("#b05b",{{scaleY:0}},{{scaleY:0.8,duration:0.8,ease:"power3.out"}},{T("s05", 0.8)});')
pop("#p05", T("s05", 1.8))
pop("#dm05", T("s05", 3.2), 0.4, "y:60")

frag("s05b", '<div class="big red sm" id="n05b">KOSDAQ -5.92%</div><div class="car" id="car">'
     '<div class="cbody">사이드카</div><div class="clock" id="clk">5:00</div></div><div class="lab" id="l05b">프로그램 매매 5분 멈춤 = 브레이크</div>')
pop("#n05b", T("s05b", 0.1))
pop("#car", T("s05b", 2.2), 0.5, "x:-400")
pop("#l05b", T("s05b", 4.0))

# s06 ~ s07b : 지도
frag("s06", '<div class="q" id="q06">?</div>')
pop("#q06", T("s06", 0.3), 0.5, "scale:3")
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.6}},{T("s06", 1.5)});')
cam(T("s06", 1.5), 1660, 470, 0.52, 0.1)
for k in ("US", "KR"):
    pop(f"#pin{k}", T("s06", 2.2))
J.append(f'tl.to("#hlUS",{{fillOpacity:0.9,duration:0.4}},{T("s07", 0.2)});')
J.append(f'tl.to("#hlKR",{{fillOpacity:1,duration:0.4}},{T("s07", 2.6)});')
frag("s07", '<div class="tag blue" id="tg07a">삼성전자</div><div class="tag blue" id="tg07b">SK하이닉스</div>'
     '<div class="tag red" id="tg07c">AI 서버</div>')
pop("#tg07c", T("s07", 0.6)); pop("#tg07a", T("s07", 3.6)); pop("#tg07b", T("s07", 4.4))
draw("#a_kr_us", T("s07b", 0.2), 1.4)
draw("#a_us_kr", T("s07b", 3.6), 1.2)
frag("s07b", '<div class="tag blue" id="tg07d">메모리 수출 →</div><div class="tag red" id="tg07e">지갑 닫으면 주문 ↓</div>')
pop("#tg07d", T("s07b", 0.6)); pop("#tg07e", T("s07b", 3.8))
J.append(f'tl.to("#a_kr_us",{{opacity:0,duration:0.3}},{E("s07b") + 0.2:.3f});tl.to("#a_us_kr",{{opacity:0,duration:0.3}},{E("s07b") + 0.2:.3f});')
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.4}},{E("s07b") + 0.1:.3f});')

# s08 : 100칸 중 52칸
cells = "".join(f'<i id="c{i}" class="{"sam" if i < 30 else "sk" if i < 52 else ""}"></i>' for i in range(100))
frag("s08", f'<div class="grid">{cells}</div><div class="legend"><span class="sam">■ 삼성전자</span> <span class="sk">■ SK하이닉스</span></div>'
     '<div class="big yel sm" id="n08">절반 넘게</div><div class="src">10월 기준 약 52% (금융투자협회)</div>')
J.append(f'tl.fromTo("#g_s08 .grid i.sam,#g_s08 .grid i.sk",{{scale:0}},{{scale:1,duration:0.25,stagger:0.025,ease:"back.out(2)"}},{T("s08", 0.4)});')
pop("#n08", T("s08", 2.0))
J.append(f'tl.fromTo("#g_s08 .grid",{{rotation:-2}},{{rotation:2,duration:0.08,repeat:7,yoyo:true}},{T("s08", 3.6)});')

# s09 : 고리 3단
frag("s09", '<div class="chain"><div class="card" id="k1">AI가 돈을 못 번다</div><div class="dn" id="k1a">↓</div>'
     '<div class="card" id="k2">반도체를 덜 산다</div><div class="dn" id="k2a">↓</div>'
     '<div class="card red" id="k3">한국 반도체 주가 ↓</div></div>')
for i, off in ((1, 1.6), (2, 3.0), (3, 4.2)):
    pop(f"#k{i}", T("s09", off), 0.4, "y:-40")
pop("#k1a", T("s09", 2.6)); pop("#k2a", T("s09", 3.8))

# s10, s10b : 외국인 매도 (지도)
J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.4}},{T("s10") - 0.1:.3f});')
cam(T("s10"), 1350, 650, 0.45, 0.05)
J.append(f'tl.to("#hlUS",{{fillOpacity:0.25,duration:0.2}},{T("s10"):.3f});')
for i, a in enumerate(("#a_out1", "#a_out2", "#a_out3")):
    J.append(f'tl.set("{a}",{{opacity:1}},{T("s10"):.3f});')
    draw(a, T("s10", 2.4 + i * 0.25), 1.0)
frag("s10", '<div class="big red" id="n10">0조</div><div class="lab" id="l10">외국인 순매도 (11월 첫 주)</div>'
     '<div class="pill red" id="p10">코스피 -11.7%</div>', end=E("s10") + GAP)
count("#n10", T("s10", 2.4), 0, -10.4, 1.4, "jo")
pop("#l10", T("s10", 2.6)); pop("#p10", T("s10", 6.4))
frag("s10b", '<div class="stamp" id="st10">오늘도<br>-9,579억</div>')
pop("#st10", T("s10b", 0.2), 0.35, "scale:2.4,rotation:-15", "power4.out")
J.append(f'tl.to("#a_out2,#a_out3",{{opacity:0,duration:0.3}},{E("s10b"):.3f});')

# s11 : 금리
frag("s11", '<div class="rate" id="rt11"><div class="lab">미국 금리</div><div class="big yel" id="ar11">↑</div></div>'
     '<div class="coins" id="cn11">₩ ₩ ₩ → $</div>')
pop("#rt11", T("s11", 2.4)); pop("#cn11", T("s11", 4.2), 0.5, "x:-300")
J.append(f'tl.fromTo("#ar11",{{y:20}},{{y:-20,duration:0.5,repeat:5,yoyo:true,ease:"sine.inOut"}},{T("s11", 2.6)});')
J.append(f'tl.to("#a_out1",{{opacity:0,duration:0.3}},{E("s11"):.3f});')
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{E("s11"):.3f});')

# s11b : 환율
frag("s11b", '<div class="fx"><div class="fxrow"><span class="won">₩</span><span class="eq">→</span><span class="usd">$</span></div>'
     '<div class="bar"><div id="fxb" class="fill blue"></div></div><div class="lab" id="l11b">원화 값 ↓ = 달러로 바꾸면 더 손해</div></div>')
J.append(f'tl.fromTo("#fxb",{{scaleX:1}},{{scaleX:0.7,duration:1.6,ease:"power2.inOut"}},{T("s11b", 1.0)});')
pop("#l11b", T("s11b", 3.0))

# s12 : 관세 (지도)
J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.4}},{T("s12") - 0.1:.3f});')
cam(T("s12"), 1500, 520, 0.45, 0.05)
pop("#pinCN", T("s12", 0.5))
J.append(f'tl.to("#hlCN",{{fillOpacity:0.9,duration:0.4}},{T("s12", 0.5)});tl.to("#hlUS",{{fillOpacity:0.9,duration:0.4}},{T("s12", 0.5)});')
for a in ("#a_cn_us", "#a_us_cn"):
    J.append(f'tl.set("{a}",{{opacity:1}},{T("s12"):.3f});')
draw("#a_cn_us", T("s12", 1.2), 0.9); draw("#a_us_cn", T("s12", 1.6), 0.9)
frag("s12", '<div class="boom" id="bm12">관세 💥</div><div class="tag blue" id="tg12">수출 한국 = 이중 부담</div>')
pop("#bm12", T("s12", 2.2), 0.35, "scale:2.5", "power4.out")
pop("#tg12", T("s12", 4.0))
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{E("s12"):.3f});')

# s13 : 도미노
doms = "".join(f'<div class="dm" id="dm{i}"></div>' for i in range(6))
frag("s13", f'<div class="dominos">{doms}</div><div class="lab" id="l13">빚투 → 반대매매(강제 매도) → 또 하락</div>')
for i in range(6):
    J.append(f'tl.fromTo("#dm{i}",{{rotation:0}},{{rotation:62,duration:0.35,ease:"power2.in"}},{T("s13", 2.2 + i * 0.22):.3f});')
pop("#l13", T("s13", 3.8))

# s14, s14b : 정부
frag("s14", '<div class="gov" id="gv14"><div class="roof"></div><div class="pil"><i></i><i></i><i></i><i></i></div><div class="lab">정부</div></div>'
     '<div class="chk" id="ck1">✔ 긴급회의</div><div class="chk" id="ck2">✔ 증시안정펀드 준비</div><div class="chk" id="ck3">✔ 강제 매도 줄이기</div>')
pop("#gv14", T("s14", 0.2))
pop("#ck1", T("s14", 1.6), 0.35, "x:200"); pop("#ck2", T("s14", 2.8), 0.35, "x:200"); pop("#ck3", T("s14", 4.2), 0.35, "x:200")
frag("s14b", '<div class="pouch" id="pc14"><div class="knot"></div><div class="pbody">증안펀드</div></div>'
     '<div class="fall" id="fl14">↓</div><div class="pill yel" id="p14">들어가면 18년 만</div>')
pop("#pc14", T("s14b", 0.3))
J.append(f'tl.fromTo("#fl14",{{y:-300,autoAlpha:1}},{{y:120,autoAlpha:0,duration:0.9,ease:"power2.in"}},{T("s14b", 2.6)});')
J.append(f'tl.fromTo("#pc14",{{scaleY:1}},{{scaleY:0.88,duration:0.12,yoyo:true,repeat:1}},{T("s14b", 3.4)});')
pop("#p14", T("s14b", 5.4))

# s15 : 고리 원
ring = ["AI 의심", "반도체 하락", "외국인 매도", "빚투 강제 매도", "또 하락"]
import math
nodes = ""
for i, w in enumerate(ring):
    ang = -math.pi / 2 + i * 2 * math.pi / 5
    x, y = 450 + 300 * math.cos(ang), 400 + 300 * math.sin(ang)
    nodes += f'<div class="node" id="nd{i}" style="left:{x - 130:.0f}px;top:{y - 50:.0f}px">{w}</div>'
frag("s15", f'<div class="ringwrap"><svg viewBox="0 0 900 800" class="ringsvg"><circle id="rc15" cx="450" cy="400" r="300" '
     f'fill="none" stroke="#FF4D5E" stroke-width="8" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/></svg>{nodes}</div>')
cut = cue["s15"][1] - 0.8
for i in range(5):
    pop(f"#nd{i}", T("s15", 0.6 + i * cut / 5), 0.35)
draw("#rc15", T("s15", 0.6), cut)

# s16 : 성적표
frag("s16", '<div class="report" id="rp16"><div class="rh">성적표</div><div class="rl">미국 AI 회사</div>'
     '<div class="rg" id="rg16">?</div></div><div class="quote" id="qt16">코스피는 미국 AI 회사들의<br><b>성적표</b>를 따라간다</div>')
pop("#rp16", T("s16", 0.2), 0.5, "rotation:-12,scale:0.5")
pop("#qt16", T("s16", 1.4), 0.4, "y:60")

# s17 : 다음 편
J.append(f'tl.to("#a_out1,#a_out2,#a_out3,#a_cn_us,#a_us_cn,#a_kr_us,#a_us_kr",{{opacity:0,duration:0.2}},{T("s17"):.3f});')
J.append(f'tl.to("#mapwrap",{{autoAlpha:1,duration:0.4}},{T("s17", 1.8):.3f});')
cam(T("s17", 1.8), US[0], US[1] + 40, 0.9, 1.6)
J.append(f'tl.to("#hlUS",{{fillOpacity:1,duration:0.3}},{T("s17", 1.8)});tl.to("#hlKR,#hlCN",{{fillOpacity:0.15,duration:0.3}},{T("s17", 1.8)});')
frag("s17", '<div class="ballot" id="bl17"><div class="slot"></div><div class="vote" id="vt17">✔</div><div class="btxt">투표함</div></div>'
     '<div class="pill red" id="p17">트럼프 참패?</div><div class="next" id="nx17">다음 편 ▶ 미국 선거</div>')
pop("#bl17", T("s17", 2.4)); J.append(f'tl.fromTo("#vt17",{{y:-160}},{{y:0,duration:0.5,ease:"bounce.out"}},{T("s17", 2.9)});')
pop("#p17", T("s17", 3.6)); pop("#nx17", T("s17", 5.2), 0.4, "x:300")

# s18 : 질문
J.append(f'tl.to("#mapwrap",{{autoAlpha:0,duration:0.3}},{T("s18") - 0.2:.3f});')
frag("s18", '<div class="vs"><div class="btn blue" id="bt1">지금 산다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">기다린다</div></div>'
     '<div class="cm" id="cm18">💬 댓글로!</div><div class="src" id="nb18">투자 권유 아님 · 출처: 머니투데이, 시사저널e, 서울경제, 금융투자협회 등</div>',
     end=TOTAL + 1)
pop("#bt1", T("s18", 0.3)); pop("#bt2", T("s18", 0.7)); pop("#cm18", T("s18", 1.4)); pop("#nb18", T("s18", 2.4))

hlpaths = "".join(f'<path id="hl{k}" d="{d}" fill="{c}" fill-opacity="0.15" stroke="{c}" stroke-width="2"/>'
                  for k, d, c in (("US", MAP["hl"]["US"], "#FF5A6A"), ("CN", MAP["hl"]["CN"], "#FFB020"),
                                  ("JP", MAP["hl"]["JP"], "#3a4670"), ("KR", MAP["hl"]["KR"], "#4DA3FF")))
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
"""

TICK = ("KOSPI 5,241.55 <span class=dn>▼ 5.01%</span> · KOSDAQ 711.39 <span class=dn>▼ 5.92%</span> · 외국인 <span class=dn>-9,579억</span> · " * 6)
J.append(f'tl.fromTo("#tickin",{{x:0}},{{x:-3200,duration:{TOTAL},ease:"none"}},0);')
html = f"""<!doctype html>
<html lang="ko">
<head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1080" data-height="1920">
<div id="grain"></div><div id="gridbg"></div><div id="tick"><div id="tickin">{TICK}</div></div>
<div id="mapwrap">{svg_map}</div>
<div id="top"><span class="badge">지도로 보는 내 돈</span><span class="ttl">1편 · 코스피는 왜 반토막?</span></div>
{''.join(H)}
{''.join(caps_html)}
<audio id="narr" class="clip" src="assets/narration.wav" data-start="0" data-duration="{TOTAL}" data-volume="1"></audio>
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
gsap.set("#map",{{x:{540 - 1660 * 0.52:.1f},y:{450 - 470 * 0.52:.1f},scale:0.52}});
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
