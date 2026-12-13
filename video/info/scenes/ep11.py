KEY5 = ["반토막", "내년", "5000", "8500", "4500", "8300", "5200", "8200", "8800", "9200", "다올투자증권", "4710", "6850", "모건스탠리", "7000", "골드만삭스", "7500", "6000", "4000포인트", "범위", "비트코인", "투자 권유"]
TICK_TEXT = "삼성증권 5,000~8,500 · 한국투자증권 4,500~8,300 · 대신증권 5,200~8,200 · SK증권 4,500~8,800 · NH투자증권 목표 9,200 · 다올투자증권 4,710~6,850 · "
map_over = ""
pins = ""


def rrow(i, name, a, b, lo=4000, hi=9500):
    L = (a - lo) / (hi - lo) * 100
    W = (b - a) / (hi - lo) * 100
    return (f'<div class="rrow" style="margin-bottom:50px"><span class="n" style="width:150px;font-size:36px">{name}</span><div class="rbar"><i id="{i}" style="left:{L:.1f}%;width:{W:.1f}%"></i>'
            f'<b style="left:{L:.1f}%">{a}</b><b style="left:{L + W:.1f}%">{b}</b></div></div>')


def grow(i, at):
    J.append(f'tl.fromTo("#{i}",{{scaleX:0}},{{scaleX:1,duration:0.6}},{at:.3f});')


# s01
frag("s01", C("e11y", "big", "2027", 380, "font-size:200px") + C("e11q", "big yel", "코스피 몇?", 640, "font-size:130px"))
pop("#e11y", T("s01", 0.1), 0.5, "scale:2", "power4.out"); pop("#e11q", T("s01", 1.8), 0.4, "y:80")
# s02
frag("s02", C("e11l2", "tag blue", "🇰🇷 국내 증권사 · 내년 예상 범위", 400) + C("e11i2", "ico", "📊", 560, "font-size:240px"))
pop("#e11l2", T("s02", 0.2)); pop("#e11i2", T("s02", 1.2), 0.5, "scale:0.3")
# s03
frag("s03", C("e11l3", "lab", "내년 코스피 예상 범위", 330) + '<div class="range" style="top:470px">' + rrow("e11r1", "삼성", 5000, 8500) + rrow("e11r2", "한투", 4500, 8300) + '</div>')
grow("e11r1", T("s03", 0.4)); grow("e11r2", T("s03", 2.6))
# s04
frag("s04", C("e11l4", "lab", "내년 코스피 예상 범위", 330) + '<div class="range" style="top:470px">' + rrow("e11r3", "대신", 5200, 8200) + rrow("e11r4", "SK", 4500, 8800) + '</div>')
grow("e11r3", T("s04", 0.4)); grow("e11r4", T("s04", 2.6))
# s05
frag("s05", C("e11l5", "tag", "NH투자증권 · 내년 목표", 380) + '<div class="big yel" id="e11n5" style="top:520px;font-size:200px">0</div>')
pop("#e11l5", T("s05", 0.1)); count("#e11n5", T("s05", 0.6), 5000, 9200, 1.4, "comma")
# s06
frag("s06", C("e11l6", "tag red", "가장 조심스러운 곳 · 다올투자증권", 330) + '<div class="range" style="top:520px">' + rrow("e11r6", "다올", 4710, 6850) + '</div>')
pop("#e11l6", T("s06", 0.2)); grow("e11r6", T("s06", 2.0))
# s07
frag("s07", cards("e11k7", [("🤖 AI 투자 속도 ↓", ""), ("🏭 기업 이익 ↓ (하반기)", "red")], 460))
popcards("e11k7", 2, T("s07", 0.3), 2.2)
# s08
frag("s08", C("e11l8", "tag", "🌍 외국계 · 모건스탠리", 340) + '<div class="duo" style="top:520px"><div class="bx" id="e11a8" style="font-size:96px;text-decoration:line-through;color:#8890b0">9000</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e11b8" style="font-size:96px">7000</div></div>')
pop("#e11l8", T("s08", 0.2)); pop("#e11a8", T("s08", 1.6)); pop("#e11b8", T("s08", 2.6), 0.4, "y:-80")
# s09
frag("s09", C("e11l9", "tag", "🌍 외국계 · 골드만삭스", 340) + '<div class="duo" style="top:520px"><div class="bx" id="e11a9" style="font-size:96px;text-decoration:line-through;color:#8890b0">9000</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e11b9" style="font-size:96px">7500</div></div>' + C("e11p9", "pill", "AI 수익성 논란 · 미국 금리", 860))
pop("#e11l9", T("s09", 0.2)); pop("#e11a9", T("s09", 0.8)); pop("#e11b9", T("s09", 1.8), 0.4, "y:-80"); pop("#e11p9", T("s09", 3.6))
# s10 6000 line
LO, HI = 4000, 9500
x6 = (6000 - LO) / (HI - LO) * 100
frag("s10", C("e11l10", "lab", "6000은 어디쯤?", 330) + '<div class="range" style="top:470px;position:absolute">' + rrow("e11s1", "삼성", 5000, 8500) + rrow("e11s2", "SK", 4500, 8800) + rrow("e11s3", "다올", 4710, 6850)
     + f'<div id="e11ln" style="position:absolute;top:-30px;bottom:30px;left:calc(170px + (100% - 170px) * {x6 / 100:.3f});width:8px;background:#5de08a;box-shadow:0 0 20px #5de08a"></div></div>'
     + C("e11p10", "pill", "대부분 범위 안 ✅", 960, "background:#2a8f55"))
J.append(f'tl.fromTo("#e11ln",{{scaleY:0}},{{scaleY:1,duration:0.6}},{T("s10", 1.2):.3f});')
pop("#e11p10", T("s10", 2.4))
# s11
frag("s11", C("e11l11", "lab", "가장 낮은 예상 ↔ 가장 높은 예상", 360) + '<div class="duo" style="top:500px"><div class="bx blue" id="e11a11" style="font-size:90px">4500</div>'
     '<div class="brk vsx">↔</div><div class="bx" id="e11b11" style="font-size:90px;background:#FFD23F;color:#111">8800</div></div>' + C("e11p11", "pill red", "차이 4000포인트 가까이", 820))
pop("#e11a11", T("s11", 0.3), 0.4, "x:-300"); pop("#e11b11", T("s11", 0.6), 0.4, "x:300"); pop("#e11p11", T("s11", 2.0))
# s12
frag("s12", '<div class="report" id="e11rp"><div class="rh">한 줄 요약</div><div class="rl">✅ 6000 가능</div><div class="rl red">⚠️ 폭이 넓다</div></div>')
pop("#e11rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
# s13
frag("s13", C("e11i13", "ico", "₿", 360, "font-size:260px;color:#F7931A;font-family:NGX") + C("e11p13", "pill red", "한 달 만에 반토막?", 720)
     + '<div class="next" id="e11nx">다음 편 ▶ 비트코인 반토막</div>')
pop("#e11i13", T("s13", 0.2), 0.5, "rotation:-30,scale:0.3"); pop("#e11p13", T("s13", 1.2)); pop("#e11nx", T("s13", 2.4), 0.4, "x:300")
# s14
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">6000 위</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">6000 아래</div></div>'
     '<div class="cm" id="e11cm">💬 댓글로!</div>' + src("e11nb", "출처: 국민일보·네이트 뉴스(다올투자증권 12/8, 증권사 밴드), 글로벌이코노믹(모건스탠리·골드만삭스 하향 12/10), 녹색경제신문 · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e11cm", T("s14", 1.4)); pop("#e11nb", T("s14", 1.8))

hlpaths = ""
