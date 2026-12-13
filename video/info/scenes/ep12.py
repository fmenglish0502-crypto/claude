KEY5 = ["이틀", "30%", "5만 9640달러", "4만 900달러", "31%", "2024년 1월", "이유 하나", "양자컴퓨터", "확인되지", "이유 둘", "강제 청산", "이유 셋", "미국 금리", "4만 7000달러", "20만 달러", "10만 달러", "세 가지", "금값", "투자 권유"]
TICK_TEXT = "비트코인 12/3 고점 59,640달러 → 12/5 약 40,900달러 (-31%) · 12/11 약 47,000달러 · 스탠다드차타드 내년 전망 20만→10만 달러 · "
map_over = ""
pins = ""
# s01
frag("s01", C("e12i", "ico", "₿", 420, "font-size:240px;color:#F7931A;font-family:NGX") + C("e12n", "big red", "-30%", 740, "font-size:170px") + C("e12p", "pill", "이틀 만에", 960))
pop("#e12i", T("s01", 0.1), 0.5, "rotation:-30,scale:0.3"); pop("#e12n", T("s01", 1.0), 0.4, "scale:2", "power4.out"); pop("#e12p", T("s01", 1.8))
# s02
frag("s02", C("e12l2", "tag", "12월 3일 · 고점", 380) + '<div class="big" id="e12n2" style="top:520px;font-size:150px;color:#5de08a">0</div>')
pop("#e12l2", T("s02", 0.1)); count("#e12n2", T("s02", 0.8), 50000, 59640, 1.2, "usd")
# s03
frag("s03", C("e12l3", "tag red", "12월 5일 · 저점", 330) + '<div class="big red" id="e12n3" style="top:460px;font-size:150px">0</div>' + bars("e12b3", [("12/3", 59640, "#5de08a", "5.96만"), ("12/5", 40900, "#FF4D5E", "4.09만")], 680, 300, 59640))
pop("#e12l3", T("s03", 0.1)); count("#e12n3", T("s03", 0.6), 59640, 40900, 1.4, "usd"); growbars("e12b3", 2, T("s03", 1.2), 0.6)
# s04
frag("s04", '<div class="calbig" id="e12cb" style="top:340px"><div class="ch">최저</div><div class="cq" style="font-size:96px;line-height:320px;font-family:NGX">2024.1</div></div>' + C("e12p4", "pill", "이후 가장 낮은 값", 860))
pop("#e12cb", T("s04", 0.1), 0.5, "rotation:-10,scale:0.5"); pop("#e12p4", T("s04", 1.2))
# s05
frag("s05", C("e12l5", "tag yel", "이유 ① 양자컴퓨터 공포", 340) + C("e12i5", "ico", "⚛️", 500, "font-size:220px") + C("e12k5", "pill red", "🔐 암호가 깨질 수도?", 860))
pop("#e12l5", T("s05", 0.1)); pop("#e12i5", T("s05", 1.0), 0.5, "rotation:180,scale:0.3"); pop("#e12k5", T("s05", 2.6))
# s06
frag("s06", cards("e12k6", [("🇺🇸 \"새 암호로 서둘러 바꿔라\" 권고 (보도)", ""), ("❌ 실제로 뚫린 일은 확인 안 됨", "yel2")], 460))
popcards("e12k6", 2, T("s06", 0.3), 3.0)
# s07
frag("s07", C("e12l7", "tag yel", "이유 ② 강제 청산", 340) + cards("e12k7", [("💸 빚내서 투자", ""), ("📉 한꺼번에 팔림", "red")], 480))
pop("#e12l7", T("s07", 0.1)); popcards("e12k7", 2, T("s07", 1.2), 1.6)
# s08
frag("s08", C("e12l8", "tag yel", "이유 ③ 미국 금리", 340) + '<div class="big red" id="e12n8" style="top:480px;font-size:110px">12/9 금리 ↑</div>' + C("e12p8", "pill", "위험한 자산 인기 ↓", 760))
pop("#e12l8", T("s08", 0.1)); pop("#e12n8", T("s08", 1.4), 0.4, "y:80"); pop("#e12p8", T("s08", 3.4))
# s09
frag("s09", C("e12l9", "tag", "12월 11일", 380) + '<div class="big yel" id="e12n9" style="top:520px;font-size:150px">0</div>' + C("e12p9", "pill", "조금 회복 · 여전히 불안", 780))
pop("#e12l9", T("s09", 0.1)); count("#e12n9", T("s09", 0.6), 40900, 47000, 1.2, "usd"); pop("#e12p9", T("s09", 2.4))
# s10
frag("s10", C("e12l10", "tag", "스탠다드차타드 · 내년 전망 (절반 ↓)", 340) + bars("e12b10", [("전", 20, "#4DA3FF", "20만 달러"), ("지금", 10, "#FF4D5E", "10만 달러")], 470, 420, 20))
pop("#e12l10", T("s10", 0.8)); growbars("e12b10", 2, T("s10", 2.6), 1.2)
# s11
frag("s11", '<div class="report" id="e12rp"><div class="rh">한 줄 요약</div><div class="rl">⚛️ 양자 공포</div><div class="rl">💸 강제 청산</div><div class="rl red">🇺🇸 금리 인상</div></div>')
pop("#e12rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
# s12
frag("s12", C("e12i12", "ico", "🥇", 340, "font-size:260px") + C("e12p12", "pill red", "금도 -30%?", 720) + '<div class="next" id="e12nx">다음 편 ▶ 금값에 무슨 일이?</div>')
pop("#e12i12", T("s12", 0.2), 0.5, "rotation:-30,scale:0.3"); pop("#e12p12", T("s12", 1.2)); pop("#e12nx", T("s12", 2.2), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">바닥이다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">아직이다</div></div>'
     '<div class="cm" id="e12cm">💬 댓글로!</div>' + src("e12nb", "출처: 한국경제(12/6), 이투데이, 글로벌이코노믹(12/9), 인베스팅닷컴(12/11), 한국경제TV · 시세는 거래소마다 다름 · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e12cm", T("s13", 1.4)); pop("#e12nb", T("s13", 1.8))

hlpaths = ""
