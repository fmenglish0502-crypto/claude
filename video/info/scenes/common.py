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
