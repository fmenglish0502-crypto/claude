KEY5 = ["5%", "5.06%", "5.1%", "0.9%포인트", "5.31%", "2002년", "5.5%", "물가", "기름값", "두 번", "나랏빚", "입찰", "1500조", "반대 의견", "3.688%", "0.06%포인트", "30년물", "고정금리", "예금 금리", "채권", "10월 고점", "연준 회의록"]
TICK_TEXT = "미 10년물 12/29 5.064%(장중 5.118%) · 연초 4.1%대 → 약 +0.9%p · 10/5 5.311%(2002년 이후 최고) · 30년물 약 5.46~5.5% · 연준 올해 2차례 인상(4.00~4.25%) · 국고채 10년물 3.688%(+6.1bp) · 3년물 3.511% · 30년물 3.964% · "
KR, US = P["KR"], P["US"]
fire = arrow("fw1", US[0] - 120, US[1] + 40, KR[0] + 40, KR[1] + 10, "#FF4D5E", -260, 10)
map_over = fire + f'<text id="fireic" x="{(US[0] + KR[0]) / 2 - 300}" y="{min(US[1], KR[1]) - 150}" text-anchor="middle" style="font-size:90px">🔥</text>'
pins = (f'<g transform="translate({KR[0]},{KR[1]})"><g id="pinKR"><circle r="12" fill="#FF4D5E"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">한국</text></g></g>'
        f'<g transform="translate({US[0]},{US[1]})"><g id="pinUS"><circle r="12" fill="#4DA3FF"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">미국</text></g></g>')
hlpaths = (f'<path id="hlUS" d="{MAP["hl"]["US"]}" fill="#2F7BFF" fill-opacity="0.35" stroke="#4DA3FF" stroke-width="1.2"/>'
           f'<path id="hlKR" d="{MAP["hl"]["KR"]}" fill="#FF4D5E" fill-opacity="0.6" stroke="#FF8090" stroke-width="1.2"/>')


def linechart(i, pts, top=380, lo=3.8, hi=5.6):
    W, H, L = 900, 460, 90
    xy = [(L + k * (W - 2 * L) / (len(pts) - 1), H - 60 - (v - lo) / (hi - lo) * (H - 120)) for k, (_, v, _) in enumerate(pts)]
    d = "M" + " L".join(f"{x:.0f},{y:.0f}" for x, y in xy)
    grid = "".join(f'<line x1="{L - 30}" x2="{W - L + 30}" y1="{H - 60 - (g - lo) / (hi - lo) * (H - 120):.0f}" y2="{H - 60 - (g - lo) / (hi - lo) * (H - 120):.0f}" stroke="#ffffff22" stroke-width="2"/>'
                   f'<text x="{L - 40}" y="{H - 50 - (g - lo) / (hi - lo) * (H - 120):.0f}" fill="#8aa0d0" font-size="26" text-anchor="end">{g:.0f}%</text>' for g in (4, 5))
    dots = "".join(f'<g id="{i}d{k}"><circle cx="{x:.0f}" cy="{y:.0f}" r="14" fill="{c}"/>'
                   f'<text x="{x:.0f}" y="{y - 30:.0f}" fill="{c}" font-size="44" font-weight="800" text-anchor="middle">{v:.2f}%</text>'
                   f'<text x="{x:.0f}" y="{H - 10}" fill="#fff" font-size="32" text-anchor="middle">{lb}</text></g>'
                   for k, ((lb, v, c), (x, y)) in enumerate(zip(pts, xy)))
    return (f'<svg id="{i}" width="{W}" height="{H}" style="position:absolute;left:90px;top:{top}px;overflow:visible">{grid}'
            f'<path id="{i}p" d="{d}" fill="none" stroke="#FFD23F" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" '
            f'pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/>{dots}</svg>')


# s01
frag("s01", C("zl01", "tag red", "🇺🇸 미국 10년물 국채 금리", 340) + '<div class="big red" id="zn01" style="top:460px;font-size:220px">4.15%</div>' + C("zp01", "pill red", "다시 5% 돌파", 780))
pop("#zl01", T("s01", 0.1)); count("#zn01", T("s01", 0.2), 4.15, 5.06, 1.4, "p2"); pop("#zp01", T("s01", 1.4))
# s02
frag("s02", C("zl02", "tag", "12월 29일 마감", 340) + C("zn02", "big yel", "5.06%", 460, "font-size:200px") + C("zp02", "pill red", "장중 5.1% ↑ · 4주 만에 최고", 760))
pop("#zl02", T("s02", 0.1)); pop("#zn02", T("s02", 0.5), 0.4, "scale:2", "power4.out"); pop("#zp02", T("s02", 3.0))
# s03~s04 : 꺾은선
frag("s03", C("zl03", "lab top", "미국 10년물 금리 · 2026년", 300, "color:#fff") + linechart("lc", [("연초", 4.15, "#4DA3FF"), ("10월 5일", 5.31, "#FF4D5E"), ("12월 29일", 5.06, "#FFD23F")], 360) + C("zp04", "pill red", "2002년 이후 최고", 850),
     end=E("s04") + GAP)
pop("#lcd0", T("s03", 0.2)); draw("#lcp", T("s03", 1.0), 3.5); pop("#lcd1", T("s04", 0.2), 0.45, "scale:0.3"); pop("#lcd2", T("s04", 2.6))
pop("#zp04", T("s04", 1.2))
# s05
frag("s05", C("zl05", "lab top", "미국 국채 금리 (12/29)", 300, "color:#fff") + bars("b5", [("10년물", 5.06, "#FFD23F", "5.06%"), ("30년물", 5.5, "#FF4D5E", "약 5.5%")], 420, 460, 5.6))
growbars("b5", 2, T("s05", 0.3), 0.6)
# s06
frag("s06", C("zt06", "tag red", "① 물가", 340) + C("zi06", "ico", "🛢️", 470, "font-size:200px") + C("zp06", "pill red", "이란 분쟁 → 기름값 ↑", 760))
pop("#zt06", T("s06", 1.2)); pop("#zi06", T("s06", 1.6), 0.4, "scale:0.3"); pop("#zp06", T("s06", 2.6))
# s07
frag("s07", C("zt07", "tag blue", "② 미국 연준", 340) + cards("k7", [("⬆️ 올해 금리 인상 1번", ""), ("⬆️ 올해 금리 인상 2번", "red"), ("❓ 내년 더 올릴 수도", "yel2")], 470))
pop("#zt07", T("s07", 0.1)); popcards("k7", 3, T("s07", 1.4), 1.0)
# s08
frag("s08", C("zt08", "tag yel", "③ 나랏빚", 340) + C("zi08", "ico", "🏦", 460, "font-size:180px") + cards("k8", [("📄 국채 많이 찍음", ""), ("🙅 사는 사람 ↓ · 입찰 부진", "red")], 700))
pop("#zt08", T("s08", 0.1)); pop("#zi08", T("s08", 0.6), 0.4, "scale:0.3"); popcards("k8", 2, T("s08", 1.8), 2.0)
# s09~s10 : 우리 나랏빚 (찬반)
frag("s09", C("zl09", "tag", "🇰🇷 우리 내년 나랏빚", 340) + C("zn09", "big red", "1500조 ↑", 460, "font-size:170px") + C("zp09", "pill red", "국채 많이 찍으면 → 금리 ↑ 걱정", 760))
pop("#zl09", T("s09", 0.1)); pop("#zn09", T("s09", 0.7), 0.4, "scale:2", "power4.out"); pop("#zp09", T("s09", 2.6))
frag("s10", '<div class="duo" style="top:420px"><div class="bx red" id="za10" style="font-size:48px">걱정<br>빚 총액 ↑</div>'
     '<div class="brk vsx">vs</div><div class="bx blue" id="zb10" style="font-size:48px">정부<br>GDP 대비 ↓</div></div>' + C("zp10", "pill", "반대 의견도 함께", 780))
pop("#za10", T("s10", 0.2)); pop("#zb10", T("s10", 1.4)); pop("#zp10", T("s10", 0.4))
# s11 : 지도 미국 → 한국
mapon("s11", 1600, 480, 0.55)
J.append(f'tl.set("#fireic",{{opacity:0}},0);')
pop("#pinUS", T("s11", 0.1)); draw("#fw1", T("s11", 0.4), 1.6); pop("#pinKR", T("s11", 1.8))
J.append(f'tl.to("#fireic",{{opacity:1,duration:0.3}},{T("s11", 0.8):.3f});')
frag("s11", C("zt11", "tag red", "🔥 미국 금리 → 한국", 1020))
pop("#zt11", T("s11", 0.5))
mapoff("s11")
# s12
frag("s12", C("zl12", "tag", "12/29 🇰🇷 국고채 10년물", 340) + C("zn12", "big yel", "3.688%", 460, "font-size:190px") + C("zp12", "pill red", "하루 +0.061%p", 760))
pop("#zl12", T("s12", 0.1)); pop("#zn12", T("s12", 0.8), 0.4, "scale:2", "power4.out"); pop("#zp12", T("s12", 2.8))
# s13
frag("s13", cards("k13", [("🌏 외국인 국채 선물 매도", "red"), ("📅 다음 주 30년물 입찰 경계", "")], 460))
popcards("k13", 2, T("s13", 0.2), 2.0)
# s14
frag("s14", C("zt14", "tag yel", "👛 내 지갑", 340) + C("zi14", "ico", "🏠", 460, "font-size:190px") + C("zp14", "pill red", "새 고정금리 대출 ↑ 가능", 740))
pop("#zt14", T("s14", 0.1)); pop("#zi14", T("s14", 0.8), 0.4, "scale:0.3"); pop("#zp14", T("s14", 2.0))
# s15
frag("s15", '<div class="duo" style="top:420px"><div class="bx blue" id="za15" style="font-size:48px">예금 금리<br>높게 유지</div>'
     '<div class="brk vsx"> </div><div class="bx red" id="zb15" style="font-size:48px">가진 채권<br>값 ↓</div></div>')
pop("#za15", T("s15", 0.2)); pop("#zb15", T("s15", 2.6))
# s16
frag("s16", '<div class="report" id="zrp16"><div class="rh">하지만</div><div class="rl">📉 10월보다 ↓</div><div class="rl">😌 겁먹긴 일러요</div></div>')
pop("#zrp16", T("s16", 0.2), 0.5, "rotation:-12,scale:0.5")
# s17
frag("s17", C("zi17", "ico", "🏛️", 340, "font-size:240px") + '<div class="next" id="znx17">다음 편 ▶ 연준 회의록, 1월 또 올리나?</div>')
pop("#zi17", T("s17", 0.2), 0.5, "scale:0.3"); pop("#znx17", T("s17", 1.0), 0.4, "x:300")
# s18
frag("s18", '<div class="vs"><div class="btn blue" id="zbt1">🏠 대출 있음</div><div class="vsx">vs</div><div class="btn yel2" id="zbt2">💰 예금 있음</div></div>'
     '<div class="cm" id="zcm18">💬 당신은 어느 쪽?</div>' + src("znb18", "출처: CNBC·뉴스핌·파이낸셜뉴스·뉴스1(12/29 미 국채), 전국매일·네이트뉴스(12/29 국고채), US Bank(연준 인상), 이슈온·한국경제(나랏빚) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#zbt1", T("s18", 0.3)); pop("#zbt2", T("s18", 0.7)); pop("#zcm18", T("s18", 1.2)); pop("#znb18", T("s18", 1.6))
