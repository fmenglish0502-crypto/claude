"""[정보] 롱폼(가로 16:9) 영상 만들기.

장면 파일(long/xxx.py)에 META와 S(장면 목록)를 쓴다. 장면 = dict(v=그림, L=[대사…], m=달(선택), src=출처(선택), tag=(글자, 색)(선택)).
  대사: "글자" 또는 ("자막 글자", "읽는 글자(숫자를 한글로)")
  그림 v:
    ("chap", 위 작은 글자, 큰 제목, 아래 글자)
    ("big", 큰 글자, 설명, 색)               색: yel/red/blue/wh
    ("count", 시작값, 끝값, 형식, 설명, 색)    형식: n(1,234) p1(1.2%) d2(1.23)  끝값 뒤에 붙일 글자는 형식 'n:원'처럼
    ("duo", (머리, 몸, 색), (머리, 몸, 색))   색: blue/red/a/b/wh
    ("list", [(글자, 색)…])
    ("bars", 제목, [(이름, 값, 색, 값 글자)…])
    ("path", 지금, 갈림길A, 갈림길B, 영향)     네 칸이 대사마다 하나씩 나타남
    ("text", 큰 글자, 작은 글자)
  그림 속 칸은 장면의 대사 순서대로 하나씩 나타난다.

사용법:
  python3 long/build_long.py lines <장면파일> <lines.json>      # 대사만 뽑기(tts_lines.py 입력)
  python3 long/build_long.py build <장면파일> <작업폴더> <gsap.min.js>
"""
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys

mode, scene_file = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("sc", scene_file)
sc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sc)
META, S = sc.META, sc.S

D = "영일이삼사오육칠팔구"


def sino(n):
    n = int(n)
    if n == 0:
        return "영"
    out = ""
    for unit, name in ((10 ** 12, "조"), (10 ** 8, "억"), (10 ** 4, "만"), (1, "")):
        q, n = divmod(n, unit)
        if not q:
            continue
        part = ""
        for u, nm in ((1000, "천"), (100, "백"), (10, "십"), (1, "")):
            d, q = divmod(q, u)
            if d:
                part += ("" if d == 1 and nm else D[d]) + nm
        if name == "만" and part == "일":
            part = ""
        out += part + name
    return out


SPELL = {"G20": "지 이십", "HMM": "에이치엠엠", "S&P": "에스앤피", "AI": "에이아이", "AGI": "에이지아이", "ETF": "이티에프",
         "KB": "케이비", "SK": "에스케이", "NH": "엔에이치", "JP모건": "제이피모건", "BTS": "비티에스", "CIA": "씨아이에이", "KIET": "산업연구원"}


def ko(text):
    for k, v in SPELL.items():
        text = text.replace(k, v)
    text = re.sub(r"(?<![A-Za-z])A(?![A-Za-z])", "에이", text)
    text = re.sub(r"(?<![A-Za-z])B(?![A-Za-z])", "비", text)
    text = re.sub(r"\b6월", "유월", text)
    text = re.sub(r"\b10월", "시월", text)
    text = re.sub(r"(\d+)\.(\d+)", lambda m: sino(m.group(1)) + " 점 " + " ".join(D[int(c)] for c in m.group(2)), text)
    text = re.sub(r"(\d[\d,]*)", lambda m: sino(m.group(1).replace(",", "")), text)
    return text.replace("%", " 퍼센트")


# 대사에 번호 붙이기
LINES = []
for si, scn in enumerate(S):
    scn["ids"] = []
    for ln in scn["L"]:
        text, say = (ln, ln) if isinstance(ln, str) else ln
        lid = f"c{len(LINES) + 1:03d}"
        LINES.append({"id": lid, "text": text, "say": ko(say)})
        scn["ids"].append(lid)

if mode == "lines":
    json.dump(LINES, open(sys.argv[3], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("lines", len(LINES), "chars", sum(len(x["say"]) for x in LINES))
    sys.exit()

WORK, GSAP = sys.argv[3], sys.argv[4]
PROJ = os.path.join(WORK, "proj")
os.makedirs(os.path.join(PROJ, "assets", "fonts"), exist_ok=True)
for f in ("NanumGothicBold.ttf", "NanumGothicExtraBold.ttf"):
    shutil.copy(os.path.join(WORK, "fonts", f), os.path.join(PROJ, "assets", "fonts", f))
shutil.copy(GSAP, os.path.join(PROJ, "assets", "gsap.min.js"))

timing = {x["id"]: x for x in json.load(open(os.path.join(WORK, "voice", "timing.json"), encoding="utf-8"))}
GAP, LEAD, TAIL, SCENE_GAP = 0.14, 0.3, 2.0, 0.35
t = LEAD
cue, parts = {}, []
for scn in S:
    for lid in scn["ids"]:
        d = timing[lid]["dur"]
        cue[lid] = (round(t, 3), d)
        parts.append((t, os.path.join(WORK, "voice", lid + ".wav")))
        t += d + GAP
    t += SCENE_GAP
TOTAL = round(t + TAIL, 2)
# 해설 이어 붙이기(많아서 30개씩 묶음)
chunk_files = []
for ci in range(0, len(parts), 30):
    grp = parts[ci:ci + 30]
    inputs, filt = [], []
    for k, (st, p) in enumerate(grp):
        inputs += ["-i", p]
        filt.append(f"[{k}]adelay={int(st * 1000)}|{int(st * 1000)}[a{k}]")
    out = os.path.join(WORK, f"narr_{ci // 30:02d}.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                    ";".join(filt) + ";" + "".join(f"[a{k}]" for k in range(len(grp))) +
                    f"amix=inputs={len(grp)}:normalize=0,apad,atrim=0:{TOTAL}", "-ac", "1", "-ar", "44100", out], check=True)
    chunk_files.append(out)
inputs = sum((["-i", f] for f in chunk_files), [])
subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex",
                "".join(f"[{k}]" for k in range(len(chunk_files))) + f"amix=inputs={len(chunk_files)}:normalize=0,atrim=0:{TOTAL}",
                "-ac", "1", "-ar", "44100", os.path.join(WORK, "narration.wav")], check=True)
for f in chunk_files:
    os.remove(f)
SNAPS = [round(cue[scn["ids"][-1]][0] + cue[scn["ids"][-1]][1] * 0.9, 2) for scn in S]
json.dump({"total": TOTAL, "cue": cue, "snaps": SNAPS}, open(os.path.join(WORK, "cues.json"), "w"), indent=1)

# ── 자막 ──
KEY = META.get("key", [])
CAPLEN = 26


def chunks(text):
    bits = [b.strip() for b in re.split(r"(?<=[.,?!])\s+", text) if b.strip()]
    out = []
    for b in bits:
        n = -(-len(b) // CAPLEN)
        while n > 1:
            sp = [i for i, ch in enumerate(b) if ch == " "]
            if not sp:
                break
            cut = min(sp, key=lambda i: abs(i - len(b) / n))
            if cut < 5 or len(b) - cut < 5:
                break
            out.append(b[:cut].strip())
            b = b[cut:].strip()
            n -= 1
        out.append(b)
    res = []
    for c in out:
        if res and len(c) <= 6 and len(res[-1]) + len(c) <= CAPLEN + 4 and res[-1][-1] not in ".,?!":
            res[-1] = res[-1] + " " + c
        else:
            res.append(c)
    return res


def esc(s):
    return str(s).replace("&", "&amp;").replace("<", "&lt;").replace("\n", "<br>")


def hl(s):
    s = esc(s)
    for k in sorted(KEY, key=len, reverse=True):
        if k in s:
            return s.replace(k, f"<b>{k}</b>", 1)
    return s


H, J, CAPH, WHOOSH = [], [], [], []
n = 0
for lid, (st, du) in cue.items():
    cs = chunks(timing[lid]["text"])
    tot = sum(len(c) for c in cs)
    tt = st
    for c in cs:
        d = du * len(c) / tot
        n += 1
        CAPH.append(f'<div id="k{n}" class="cap">{hl(c)}</div>')
        J.append(f'tl.fromTo("#k{n}",{{autoAlpha:0,y:14}},{{autoAlpha:1,y:0,duration:0.12}},{tt:.3f});tl.set("#k{n}",{{autoAlpha:0}},{tt + d - 0.02:.3f});')
        tt += d


def pop(sel, at, frm="y:40,scale:0.92"):
    J.append(f'tl.fromTo("{sel}",{{autoAlpha:0,{frm}}},{{autoAlpha:1,x:0,y:0,scale:1,duration:0.4,ease:"back.out(1.6)"}},{at:.3f});')


def box(cls, head, body, i):
    return f'<div class="bx {cls}" id="{i}"><div class="bh">{esc(head)}</div><div class="bb">{esc(body)}</div></div>'


month_now = None
for si, scn in enumerate(S):
    sid = f"g{si:03d}"
    ids = scn["ids"]
    a = cue[ids[0]][0] - 0.1
    b = cue[ids[-1]][0] + cue[ids[-1]][1] + GAP + SCENE_GAP - 0.05
    if si == len(S) - 1:
        b = TOTAL
    starts = [cue[x][0] for x in ids]

    def at(k):
        return starts[k] + 0.1 if k < len(starts) else starts[-1] + 0.7 * (k - len(starts) + 1)

    v = scn["v"]
    kind = v[0]
    inner = ""
    reveals = []
    if kind == "chap":
        inner = (f'<div class="wm">{esc(v[1])}</div><div class="kick" id="{sid}a">{esc(v[1])}</div><div class="ctitle" id="{sid}b">{esc(v[2])}</div>'
                 f'<div class="csub" id="{sid}c">{esc(v[3])}</div>')
        reveals = [(f"#{sid}a", 0, "y:-40"), (f"#{sid}b", 0.25, "scale:0.8"), (f"#{sid}c", 0.5, "y:30")]
        reveals = [(s, starts[0] + o, f) for s, o, f in reveals]
    elif kind == "big":
        inner = f'<div class="bigv {v[3]}" id="{sid}a">{esc(v[1])}</div><div class="bigl" id="{sid}b">{esc(v[2])}</div>'
        reveals = [(f"#{sid}a", at(0), "scale:0.6"), (f"#{sid}b", at(0) + 0.3, "y:30")]
    elif kind == "count":
        fmt, _, suf = v[3].partition(":")
        inner = f'<div class="bigv {v[5]}" id="{sid}a">0</div><div class="bigl" id="{sid}b">{esc(v[4])}</div>'
        reveals = [(f"#{sid}a", at(0), "scale:0.8"), (f"#{sid}b", at(0) + 0.3, "y:30")]
        J.append(f'(function(){{var o={{v:{v[1]}}},el=document.querySelector("#{sid}a");'
                 f'tl.fromTo(o,{{v:{v[1]}}},{{v:{v[2]},duration:1.6,ease:"power2.out",onUpdate:function(){{el.textContent=F_{fmt}(o.v)+"{suf}"}}}},{at(0):.3f});}})();')
    elif kind == "duo":
        inner = '<div class="duo">' + box(v[1][2], v[1][0], v[1][1], f"{sid}a") + ('<div class="vs">VS</div>' if {v[1][2], v[2][2]} in ({"blue", "red"}, {"a", "b"}) else '<div class="vs"> </div>') + \
                box(v[2][2], v[2][0], v[2][1], f"{sid}b") + "</div>"
        reveals = [(f"#{sid}a", at(0), "x:-80"), (f"#{sid}b", at(1), "x:80")]
    elif kind == "list":
        items = v[1]
        inner = '<div class="lst">' + "".join(f'<div class="li {c}" id="{sid}{k}">{esc(tx)}</div>' for k, (tx, c) in enumerate(items)) + "</div>"
        reveals = [(f"#{sid}{k}", at(k), "x:-80") for k in range(len(items))]
    elif kind == "bars":
        items = v[2]
        mx = max(x[1] for x in items)
        rows = "".join(f'<div class="br" id="{sid}r{k}"><div class="bn">{esc(nm)}</div><div class="bt"><i id="{sid}i{k}" '
                       f'style="width:{max(val / mx * 100, 2):.1f}%;background:var(--{c})"></i></div><div class="bvv {c}">{esc(vt)}</div></div>'
                       for k, (nm, val, c, vt) in enumerate(items))
        inner = f'<div class="bars"><div class="btitle">{esc(v[1])}</div>{rows}</div>'
        for k in range(len(items)):
            reveals.append((f"#{sid}r{k}", at(k), "x:-60"))
            J.append(f'tl.fromTo("#{sid}i{k}",{{scaleX:0}},{{scaleX:1,duration:0.8,ease:"power2.out"}},{at(k) + 0.15:.3f});')
    elif kind == "path":
        inner = (f'<div class="path"><div class="pnow" id="{sid}a"><span>지금</span>{esc(v[1])}</div>'
                 f'<div class="pbr">{box("a", "갈림길 A", v[2], f"{sid}b")}{box("b", "갈림길 B", v[3], f"{sid}c")}</div>'
                 f'<div class="pimp" id="{sid}d"><span>내 돈·한국은?</span>{esc(v[4])}</div></div>')
        reveals = [(f"#{sid}a", at(0), "y:-40"), (f"#{sid}b", at(1), "x:-80"), (f"#{sid}c", at(2), "x:80"), (f"#{sid}d", at(3), "y:40")]
    elif kind == "grid":
        items = v[2]
        inner = f'<div class="gtitle">{esc(v[1])}</div><div class="grid g{len(items)}">' + "".join(
            f'<div class="gt" id="{sid}{k}"><div class="gv {c}">{esc(val)}</div><div class="gl">{esc(lb)}</div></div>'
            for k, (val, lb, c) in enumerate(items)) + "</div>"
        reveals = [(f"#{sid}{k}", at(k), "scale:0.7") for k in range(len(items))]
    elif kind == "text":
        inner = f'<div class="qt" id="{sid}a">{esc(v[1])}</div><div class="qs" id="{sid}b">{esc(v[2])}</div>'
        reveals = [(f"#{sid}a", at(0), "scale:0.85"), (f"#{sid}b", at(0) + 0.4, "y:30")]
    if scn.get("tag"):
        tx, c = scn["tag"]
        inner = f'<div class="tagp {c}" id="{sid}t">{esc(tx)}</div>' + inner
        reveals.append((f"#{sid}t", starts[0], "y:-30"))
    if scn.get("src"):
        inner += f'<div class="src">출처: {esc(scn["src"])}</div>'
    H.append(f'<div id="{sid}" class="grp">{inner}</div>')
    J.append(f'tl.fromTo("#{sid}",{{autoAlpha:0}},{{autoAlpha:1,duration:0.2}},{a:.3f});tl.to("#{sid}",{{autoAlpha:0,duration:0.15}},{b - 0.15:.3f});')
    WHOOSH.append(round(max(a, 0), 3))
    for sel, tm, frm in reveals:
        pop(sel, tm, frm)
    # 위쪽 달 표시줄 / 장 이름
    if "m" in scn and scn["m"] != month_now:
        month_now = scn["m"]
        idx = META["months"].index(month_now)
        for k in range(len(META["months"])):
            c = "on" if k == idx else ("done" if k < idx else "")
            J.append(f'tl.set("#ms{k}",{{attr:{{class:"{c}"}}}},{a:.3f});')

MONTHS = META.get("months")
if MONTHS:
    strip = '<div id="mstrip">' + "".join(f'<i id="ms{k}">{esc(m)}</i>' for k, m in enumerate(MONTHS)) + "</div>"
else:
    strip = ""
stamp = f'<div id="stamp">{esc(META["stamp"])}</div>' if META.get("stamp") else ""

CSS = """
@font-face{font-family:NG;src:url('assets/fonts/NanumGothicBold.ttf');font-weight:700}
@font-face{font-family:NGX;src:url('assets/fonts/NanumGothicExtraBold.ttf');font-weight:800}
:root{--yel:#FFD23F;--red:#FF4D5E;--blue:#4DA3FF;--dim:#8b95b5;--wh:#F4F6FB;--a:#5de08a;--b:#ff9f43}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1920px;height:1080px;overflow:hidden;background:#0a0f1f}
#root{position:absolute;inset:0;font-family:NG,sans-serif;color:#F4F6FB;background:radial-gradient(ellipse at 50% 40%,#17224f 0%,#0a0f1f 70%)}
#gridbg{position:absolute;inset:0;background-image:linear-gradient(#ffffff07 1px,transparent 1px),linear-gradient(90deg,#ffffff07 1px,transparent 1px);background-size:80px 80px}
#topbar{position:absolute;left:50px;top:34px;display:flex;align-items:center;gap:18px}
#topbar .badge{background:var(--yel);color:#111;font-family:NGX;font-size:30px;padding:8px 18px;border-radius:10px}
#topbar .ttl{font-family:NGX;font-size:30px;color:#cfd6ee}
#mstrip{position:absolute;right:50px;top:36px;display:flex;gap:8px}
#mstrip i{font-style:normal;font-family:NGX;font-size:22px;color:#55608a;background:#141c3a;border-radius:8px;padding:8px 10px;transition:none}
#mstrip i.on{background:var(--yel);color:#111}
#mstrip i.done{color:#a9b3d6}
#mstrip ~ #stamp{top:100px;font-size:28px}
#stamp{position:absolute;right:50px;top:30px;border:5px solid var(--red);color:var(--red);font-family:NGX;font-size:34px;padding:4px 18px;border-radius:12px;transform:rotate(-4deg);background:#0a0f1fcc}
.grp{position:absolute;inset:0;opacity:0;visibility:hidden}
.kick{position:absolute;left:0;right:0;top:250px;text-align:center;font-family:NGX;font-size:64px;color:var(--yel)}
.ctitle{position:absolute;left:100px;right:100px;top:350px;text-align:center;font-family:NGX;font-size:110px;line-height:1.15;letter-spacing:-2px}
.csub{position:absolute;left:150px;right:150px;top:640px;text-align:center;font-size:44px;color:var(--dim)}
.bigv{position:absolute;left:0;right:0;top:250px;text-align:center;font-family:NGX;font-size:200px;letter-spacing:-4px;font-variant-numeric:tabular-nums}
.bigl{position:absolute;left:150px;right:150px;top:560px;text-align:center;font-size:52px;color:#dfe4f5;line-height:1.3}
.yel{color:var(--yel)}.red{color:var(--red)}.blue{color:var(--blue)}.wh{color:#fff}.a{color:var(--a)}.b{color:var(--b)}
.duo{position:absolute;left:110px;right:110px;top:230px;min-height:470px;display:flex;gap:40px;align-items:stretch}
.vs{align-self:center;font-family:NGX;font-size:56px;color:var(--dim)}
.bx{flex:1;border-radius:26px;padding:44px 46px;background:#151d3d;border:4px solid #2a3566}
.bx .bh{font-family:NGX;font-size:54px;margin-bottom:24px}
.bx .bb{font-size:50px;line-height:1.45;color:#e6eaf7}
.bx.blue{border-color:var(--blue)}.bx.blue .bh{color:var(--blue)}
.bx.red{border-color:var(--red)}.bx.red .bh{color:var(--red)}
.bx.a{border-color:var(--a)}.bx.a .bh{color:var(--a)}
.bx.b{border-color:var(--b)}.bx.b .bh{color:var(--b)}
.bx.wh .bh{color:var(--yel)}
.lst{position:absolute;left:200px;right:200px;top:220px;display:flex;flex-direction:column;gap:22px}
.li{font-family:NGX;font-size:52px;padding:28px 38px;border-radius:20px;background:#151d3d;border-left:14px solid var(--yel)}
.li.blue{border-left-color:var(--blue)}.li.red{border-left-color:var(--red)}.li.a{border-left-color:var(--a)}.li.b{border-left-color:var(--b)}
.li.dim{border-left-color:#55608a;color:#c2c9e3}
.bars{position:absolute;left:170px;right:170px;top:250px}
.btitle{font-family:NGX;font-size:46px;color:var(--yel);margin-bottom:34px;text-align:center}
.br{display:flex;align-items:center;gap:26px;margin-bottom:44px}
.bn{width:360px;text-align:right;font-family:NGX;font-size:48px}
.bt{flex:1;height:80px;background:#141c3a;border-radius:31px;overflow:hidden}
.bt i{display:block;height:100%;border-radius:31px;transform-origin:0 50%}
.bvv{width:260px;font-family:NGX;font-size:54px}
.path{position:absolute;left:110px;right:110px;top:175px}
.pnow,.pimp{font-family:NGX;font-size:46px;text-align:center;padding:24px 30px;border-radius:20px;background:#151d3d;line-height:1.35}
.pnow span,.pimp span{display:inline-block;background:var(--yel);color:#111;border-radius:10px;font-size:32px;padding:4px 14px;margin-right:16px;vertical-align:middle}
.pimp span{background:#fff}
.pbr{display:flex;gap:40px;margin:30px 0}
.pbr .bx{padding:28px 34px}.pbr .bx .bh{font-size:44px;margin-bottom:12px}.pbr .bx .bb{font-size:44px}
.qt{position:absolute;left:150px;right:150px;top:260px;text-align:center;font-family:NGX;font-size:84px;line-height:1.3}
.qs{position:absolute;left:150px;right:150px;top:630px;text-align:center;font-family:NGX;font-size:46px;color:var(--yel);line-height:1.4}
.tagp{position:absolute;left:0;right:0;margin:0 auto;width:fit-content;top:110px;font-family:NGX;font-size:34px;padding:8px 24px;border-radius:40px;background:#fff;color:#111}
.tagp.blue{background:var(--blue);color:#fff}.tagp.red{background:var(--red);color:#fff}.tagp.yel{background:var(--yel)}
.src{position:absolute;right:50px;bottom:24px;font-size:24px;color:#6f7aa0}

.wm{position:absolute;left:0;right:0;top:120px;text-align:center;font-family:NGX;font-size:560px;line-height:1;color:#ffffff08;letter-spacing:-20px;white-space:nowrap}
.gtitle{position:absolute;left:0;right:0;top:150px;text-align:center;font-family:NGX;font-size:50px;color:var(--yel)}
.grid{position:absolute;left:160px;right:160px;top:260px;display:grid;gap:34px;grid-template-columns:1fr 1fr}
.grid.g3{grid-template-columns:1fr 1fr 1fr}
.gt{background:#151d3d;border-radius:28px;padding:34px 20px;text-align:center;border:3px solid #2a3566}
.gv{font-family:NGX;font-size:110px;letter-spacing:-2px;line-height:1.05}
.gl{font-size:40px;color:#dfe4f5;margin-top:12px}
.cap{position:absolute;left:160px;right:160px;top:880px;text-align:center;font-family:NGX;font-size:54px;line-height:1.2;color:#fff;
  text-shadow:0 0 6px #000,3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000,0 4px 14px #000;opacity:0;visibility:hidden}
.cap b{color:var(--yel)}
"""
FMT = """
function F_n(v){return Math.round(v).toLocaleString('en-US')}
function F_p1(v){return v.toFixed(1)}
function F_d2(v){return v.toFixed(2)}
var MS=%s;
function setMonth(m){var on=false,els=document.querySelectorAll('#mstrip i');var idx=MS.indexOf(m);
 els.forEach(function(e,k){e.className=k===idx?'on':(idx>=0&&k<idx?'done':'')});}
""" % json.dumps(MONTHS or [], ensure_ascii=False)

html = f"""<!doctype html>
<html lang="ko"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1920, height=1080"/>
<script src="assets/gsap.min.js"></script><style>{CSS}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
<div id="gridbg"></div>
<div id="topbar"><span class="badge">{esc(META['badge'])}</span><span class="ttl">{esc(META['title'])}</span></div>
{strip}{stamp}
{''.join(H)}
{''.join(CAPH)}
</div>
<script>{FMT}
const tl = gsap.timeline({{paused:true}});
{chr(10).join(J)}
tl.to({{}},{{duration:0.01}},{TOTAL - 0.02});
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
tl.seek(0);
</script></body></html>"""
open(os.path.join(PROJ, "index.html"), "w", encoding="utf-8").write(html)
json.dump({"total": TOTAL, "whoosh": sorted(set(WHOOSH))}, open(os.path.join(WORK, "sfx.json"), "w"))
print("total", TOTAL, "scenes", len(S), "lines", len(LINES), "captions", n)
