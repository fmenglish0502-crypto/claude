KEY5 = ["1550", "1314", "200원", "5000억", "칩 달러", "19년", "1200원", "반토막", "2년", "세 번", "104", "싸집니다", "덜 받게", "반도체", "엔화", "환율"]
TICK_TEXT = "원/달러 1,314원 (12/7) · 7월 1,550원대 · 칩 달러 · 경상수지 흑자 5,000억 달러 전망 · 달러지수 104~105 · "
KR, US, CN, JP = P["KR"], P["US"], P["CN"], P["JP"]
arw = (arrow("aw1", US[0] - 120, US[1] + 40, KR[0] + 40, KR[1] + 10, "#5de08a", -260, 10)
       + arrow("aw2", CN[0] - 20, CN[1] + 30, KR[0] - 20, KR[1] + 20, "#5de08a", -90, 8)
       + arrow("aw3", JP[0] + 200, JP[1] + 160, KR[0] + 10, KR[1] + 30, "#5de08a", 80, 8))
chips = "".join(f'<text class="chip" x="{x}" y="{y}" text-anchor="middle">💵</text>' for x, y in
                ((1700, 300), (1300, 320), (1050, 380), (700, 560), (900, 640)))
map_over = arw + f'<g id="chips">{chips}</g>'
pins = (f'<g transform="translate({KR[0]},{KR[1]})"><g id="pinKR"><circle r="12" fill="#FFD23F"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">한국</text></g></g>')

# s01
frag("s01", '<div class="duo d01"><div class="bx red" id="b011">📉<small>코스피 반토막</small></div><div class="brk vsx">그런데</div>'
     '<div class="bx blue" id="b012">💪<small>원화 2년 만에 최강</small></div></div>')
pop("#b011", T("s01", 0.1), 0.4, "x:-300"); pop("#b012", T("s01", 1.6), 0.4, "x:300")
# s02
frag("s02", C("l02", "lab", "7월 · 1달러 =", 330) + '<div class="big red" id="n02" style="top:430px;font-size:190px">0원</div>' + C("p02", "pill red", "환율 고점", 720))
count("#n02", T("s02", 0.3), 1000, 1550, 1.2, "won"); pop("#p02", T("s02", 2.0))
# s03
frag("s03", C("l03", "lab", "12월 7일 · 1달러 =", 330) + '<div class="big blue" id="n03" style="top:430px;font-size:190px">1,550원</div>' + C("p03", "pill blue", "200원 넘게 ↓", 720))
count("#n03", T("s03", 0.8), 1550, 1314, 1.4, "won"); pop("#p03", T("s03", 2.6))
# s04
frag("s04", '<div class="fx" style="top:380px"><div class="fxrow"><span class="usd">$1</span><span class="eq">=</span><span class="won">₩↓</span></div></div>'
     + C("l04", "pill blue", "원화가 덜 든다 = 원화 강세", 760))
pop("#l04", T("s04", 2.6))
# s05~s06 : 칩 달러 지도
mapon("s05", 1600, 480, 0.55)
J.append(f'tl.set("#hlKR",{{fill:"#4DA3FF",fillOpacity:0.7}},{T("s05"):.3f});')
pop("#pinKR", T("s05", 0.2))
for k in range(3):
    draw(f"#aw{k + 1}", T("s05", 0.6 + k * 0.3), 1.0)
J.append(f'tl.fromTo("#chips text",{{opacity:0,y:-40}},{{opacity:1,y:0,duration:0.3,stagger:0.15}},{T("s05", 1.2)});')
frag("s05", C("t05", "tag yel", "💾 칩 달러 = 반도체 수출로 번 달러", 300))
pop("#t05", T("s05", 0.3))
mapoff("s05")
frag("s06", cards("k6", [("💾 반도체 수출", ""), ("💵 달러 벌어 옴", ""), ("🔁 원화로 바꿈", ""), ("🌊 시장에 달러 넘침", "yel2")], 330))
popcards("k6", 4, T("s06", 0.2), 0.7)
# s07
frag("s07", C("l07", "lab", "올해 경상수지 흑자 전망", 340) + '<div class="big yel" id="n07" style="top:440px;font-size:150px">0억 달러</div>')
count("#n07", T("s07", 0.4), 0, 5000, 1.6, "eokd")
# s08
frag("s08", '<div class="calbig" id="cb08" style="top:340px"><div class="ch">12월</div><div class="cq" style="font-size:200px;line-height:320px">💵</div></div>'
     + C("p08", "pill yel", "연말 결제용 달러 매도", 900))
pop("#cb08", T("s08", 0.2), 0.5, "rotation:-10,scale:0.5"); pop("#p08", T("s08", 2.0))
# s09
frag("s09", C("l09", "lab", "한국은행 기준금리 (올해)", 330) + '<div class="icons" style="top:470px"><div class="ic" id="i91">⬆️<span>1번</span></div>'
     '<div class="ic" id="i92">⬆️<span>2번</span></div><div class="ic" id="i93">⬆️<span>3번</span></div></div>' + C("p09", "pill blue", "한·미 금리 차 좁혀짐", 880))
for k in range(3):
    pop(f"#i9{k + 1}", T("s09", 1.0 + k * 0.4), 0.35, "y:80")
pop("#p09", T("s09", 3.4))
# s10
frag("s10", C("l10", "lab", "달러 지수 (세계 달러 힘)", 330) + C("n10", "big yel", "104~105", 440, "font-size:170px") + C("p10", "pill red", "세계적으론 달러 강세", 760))
pop("#n10", T("s10", 0.5)); pop("#p10", T("s10", 2.4))
# s11
frag("s11", '<div class="duo d01"><div class="bx red" id="b111">💸<small>외국인 매도</small></div><div class="brk vsx">&lt;</div>'
     '<div class="bx blue" id="b112">💾<small>칩 달러 유입</small></div></div>' + C("p11", "pill", "그래서 원화가 버틴다", 880))
pop("#b111", T("s11", 0.2), 0.4, "x:-300"); pop("#b112", T("s11", 2.0), 0.4, "x:300"); pop("#p11", T("s11", 4.6))
# s12
frag("s12", '<div class="icons" style="top:420px"><div class="ic" id="i121">✈️<span>해외여행</span></div><div class="ic" id="i122">📦<span>수입품</span></div>'
     '<div class="ic" id="i123">🛒<span>해외 직구</span></div></div>' + C("p12", "pill blue", "싸진다 👍", 820))
for k in range(3):
    pop(f"#i12{k + 1}", T("s12", 0.4 + k * 0.4), 0.35, "y:80")
pop("#p12", T("s12", 2.0))
# s13
frag("s13", C("l13", "lab", "수출 기업", 340) + C("c13", "card", "같은 $1 → 원화로는 <b class='red'>덜 받음</b>", 450, "width:820px") + C("i13", "ico", "🏭", 620))
pop("#c13", T("s13", 0.4)); pop("#i13", T("s13", 1.2))
# s14
frag("s14", C("t141", "tag blue", "변수 ① 미국 금리", 340) + C("t142", "tag yel", "변수 ② 반도체 경기", 460)
     + C("p14", "pill red", "반도체 꺾이면 → 환율 ↑", 760))
pop("#t141", T("s14", 0.3)); pop("#t142", T("s14", 1.4)); pop("#p14", T("s14", 3.2))
# s15
frag("s15", '<div class="report" id="rp15"><div class="rh">한 줄 요약</div><div class="rl">원화 지킴이</div><div class="rl red">💾 칩 달러</div></div>')
pop("#rp15", T("s15", 0.2), 0.5, "rotation:-12,scale:0.5")
# s16
frag("s16", C("n16", "big yel", "¥", 330, "font-size:260px") + C("p16", "pill red", "엔화, 19년 만에 가장 쌈", 680)
     + '<div class="next" id="nx16">다음 편 ▶ 대마도 원정 \'스시자로\'</div>')
pop("#n16", T("s16", 0.2), 0.5, "scale:2", "power4.out"); pop("#p16", T("s16", 0.8)); pop("#nx16", T("s16", 3.0), 0.4, "x:300")
# s17
frag("s17", '<div class="vs"><div class="btn blue" id="bt1">1200원대 간다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">다시 오른다</div></div>'
     '<div class="cm" id="cm17">💬 댓글로!</div>' + src("nb17", "출처: 글로벌이코노믹·매일일보·더퍼블릭(환율·원화 강세), 인포스탁데일리(칩 달러·경상수지), 크리스천투데이(엔화)"),
     end=TOTAL + 1)
pop("#bt1", T("s17", 0.3)); pop("#bt2", T("s17", 0.7)); pop("#cm17", T("s17", 1.4)); pop("#nb17", T("s17", 1.8))

hlpaths = "".join(f'<path id="hl{k}" d="{MAP["hl"][k]}" fill="{c}" fill-opacity="{o}" stroke="{s}" stroke-width="1.2"/>'
                  for k, c, o, s in (("US", "#1a2342", 1, "#5de08a"), ("CN", "#1a2342", 1, "#2c3a66"), ("JP", "#1a2342", 1, "#2c3a66"),
                                     ("KR", "#1a2342", 1, "#4DA3FF")))
