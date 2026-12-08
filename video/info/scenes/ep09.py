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
