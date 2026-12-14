KEY5 = ["30%", "더 아픕니다", "101만 원", "59만 원", "24%", "5594달러", "31그램", "3600달러", "14개월", "첫째", "이자가 없습니다", "둘째", "달러 강세", "0.25%p", "4.25%", "3720달러", "3726달러", "1.2%", "신중", "힘이 빠집니다", "대출 이자", "투자 권유"]
TICK_TEXT = "국내 금 한 돈 최고 101만 원 → 59만 원 안팎 · KRX 금 올해 -24%(2014년 개설 후 최대) · 금 현물 1월 사상 최고 온스당 5,594달러 · 11월 말 3,600달러대(14개월 최저) · 12/12 3,726.90달러(+1.2%) · 미국 기준금리 4.00~4.25% · "
map_over = ""
pins = ""
# s01
frag("s01", C("e13i", "ico", "🥇", 420, "font-size:220px") + C("e13n", "big red", "-30%", 720, "font-size:180px") + C("e13p", "pill", "안전자산이라더니?", 940))
pop("#e13i", T("s01", 0.1), 0.5, "rotation:-30,scale:0.3"); pop("#e13n", T("s01", 1.4), 0.4, "scale:2", "power4.out"); pop("#e13p", T("s01", 0.6))
# s02
frag("s02", C("e13l2", "tag yel", "1월 · 사상 최고 (1온스)", 360) + '<div class="big yel" id="e13n2" style="top:500px;font-size:150px">0</div>' + C("e13p2", "pill", "1온스 ≈ 31그램", 760))
pop("#e13l2", T("s02", 0.1)); count("#e13n2", T("s02", 0.8), 4000, 5594, 1.3, "usd"); pop("#e13p2", T("s02", 4.0))
# s03
frag("s03", bars("e13b3", [("1월 최고", 5594, "#FFD23F", "5594달러"), ("11월 말", 3600, "#FF4D5E", "3600달러대")], 380, 460, 5594) + C("e13p3", "pill red", "14개월 만에 최저", 1000))
growbars("e13b3", 2, T("s03", 0.2), 1.2); pop("#e13p3", T("s03", 2.6))
# s04 국내 금
frag("s04", C("e13l4k", "tag red", "🇰🇷 국내 금 · 한 돈(3.75g)", 340) + '<div class="duo" style="top:500px"><div class="bx" id="e13a4k" style="font-size:80px;text-decoration:line-through;color:#8890b0">101만</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e13b4k" style="font-size:80px">59만</div></div>' + C("e13p4k", "pill red", "올해 -24% · 시장 생긴 뒤 최대", 820))
pop("#e13l4k", T("s04", 0.1)); pop("#e13a4k", T("s04", 1.6)); pop("#e13b4k", T("s04", 3.6), 0.4, "y:-80"); pop("#e13p4k", T("s04", 5.6))
# s05
frag("s05", C("e13l4", "tag yel", "이유 ① 금은 이자가 없다", 340) + cards("e13k4", [("🥇 금 · 이자 0원", "yel2"), ("🏦 예금 · 이자 있음", "")], 480))
pop("#e13l4", T("s05", 0.1)); popcards("e13k4", 2, T("s05", 1.2), 0.8)
# s06
frag("s06", cards("e13k5", [("📈 금리 ↑ → 예금 이자 쏠쏠", "yel2"), ("🥇 이자 없는 금 → 덜 찾음", "red")], 460))
popcards("e13k5", 2, T("s06", 0.3), 2.6)
# s07
frag("s07", C("e13l6", "tag yel", "이유 ② 달러 강세", 340) + '<div class="duo" style="top:520px"><div class="bx blue" id="e13a6">💵<small>달러 ↑</small></div><div class="brk vsx">→</div><div class="bx red" id="e13b6">🥇<small>금값 ↓</small></div></div>')
pop("#e13l6", T("s07", 0.1)); pop("#e13a6", T("s07", 1.4), 0.4, "y:-80"); pop("#e13b6", T("s07", 3.0), 0.4, "y:80")
# s08
frag("s08", C("e13l7", "tag blue", "🇺🇸 12월 9일 · 미국 기준금리", 340) + C("e13p7", "pill red", "+0.25%p", 470) + '<div class="big blue" id="e13n7" style="top:580px;font-size:130px">4.00~4.25%</div>')
pop("#e13l7", T("s08", 0.1)); pop("#e13p7", T("s08", 1.6), 0.4, "scale:2", "power4.out"); pop("#e13n7", T("s08", 3.2), 0.4, "y:80")
# s09
frag("s09", C("e13l8", "lab", "발표 직후 금값", 380) + C("e13n8", "big red", "3720달러 ↓", 500, "font-size:130px"))
pop("#e13n8", T("s09", 0.8), 0.4, "y:-80")
# s10
frag("s10", C("e13l9", "tag", "12월 12일", 340) + '<div class="big" id="e13n9" style="top:480px;font-size:140px;color:#5de08a">0</div>' + C("e13p9", "pill", "+1.2% 반등", 720)
     + cards("e13k9", [("💵 달러 ↓ · 국채 금리 ↓", "")], 860))
pop("#e13l9", T("s10", 0.1)); count("#e13n9", T("s10", 0.6), 3680, 3726, 1.2, "usd"); pop("#e13p9", T("s10", 2.0)); popcards("e13k9", 1, T("s10", 4.0))
# s11
frag("s11", C("e13q10", "big", "지금 살까?", 360, "font-size:130px") + cards("e13k10", [("🇺🇸 내년 금리 더 ↑ 가능", "red"), ("🤔 신중하자는 의견 많음", "")], 620))
pop("#e13q10", T("s11", 0.1), 0.4, "scale:2", "power4.out"); popcards("e13k10", 2, T("s11", 2.4), 2.4)
# s12
frag("s12", '<div class="report" id="e13rp"><div class="rh">한 줄 요약</div><div class="rl">📈 금리 ↑</div><div class="rl red">🥇 금 힘 빠짐</div></div>')
pop("#e13rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
# s13
frag("s13", C("e13i12", "ico", "🏠", 340, "font-size:260px") + C("e13p12", "pill red", "대출 이자 15년 만에 최고?", 720) + '<div class="next" id="e13nx">다음 편 ▶ 내 대출 이자</div>')
pop("#e13i12", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e13p12", T("s13", 1.2)); pop("#e13nx", T("s13", 2.4), 0.4, "x:300")
# s14
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">지금 산다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">기다린다</div></div>'
     '<div class="cm" id="e13cm">💬 댓글로!</div>' + src("e13nb", "출처: 파이낸셜뉴스·네이트(12/14 국내 금값), 이투데이(14개월 최저), MTN(1월 최고 5,594달러), 토큰포스트(FOMC 뒤 3,720달러), 글로벌이코노믹(12/12 3,726.90달러) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e13cm", T("s14", 1.4)); pop("#e13nb", T("s14", 1.8))

hlpaths = ""
