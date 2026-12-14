KEY5 = ["2년 8개월", "꺾였습니다", "2주 연속", "0.01%", "0.05%", "강남", "18주째", "14주째", "한강변", "분당", "과천", "첫째, 금리", "둘째, 대출 규제", "셋째, 세금 부담", "KB", "0.04%", "절반", "갈립니다", "어디까지", "5%", "투자 권유"]
TICK_TEXT = "한국부동산원 서울 아파트 매매가 11월 넷째 주 -0.01% → 12월 첫째 주 -0.05% · 강남·서초 18주, 송파 14주 연속 하락 · 마포·성동·동작·분당·과천 하락 · KB 통계는 +0.04%(오름폭 절반 이하) · "
map_over = ""
pins = ""
# s01
frag("s01", C("e18i", "ico", "🏙️", 400, "font-size:220px") + C("e18n", "big red", "꺾였다", 690, "font-size:150px") + C("e18p", "pill", "서울 아파트 · 2년 8개월 만에", 920))
pop("#e18i", T("s01", 0.1), 0.5, "scale:0.3"); pop("#e18p", T("s01", 0.6)); pop("#e18n", T("s01", 2.2), 0.4, "scale:2", "power4.out")
# s02
frag("s02", C("e18l2", "tag", "한국부동산원 · 서울 아파트", 340) + C("e18n2", "big red", "2주 연속 ↓", 520, "font-size:140px"))
pop("#e18l2", T("s02", 0.1)); pop("#e18n2", T("s02", 1.4), 0.4, "y:80")
# s03
frag("s03", C("e18l3", "tag", "11월 마지막 주 → 12월 첫째 주", 340) + '<div class="duo" style="top:500px"><div class="bx blue" id="e18a3" style="font-size:80px">-0.01%</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e18b3" style="font-size:80px">-0.05%</div></div>' + C("e18p3", "pill red", "낙폭 5배", 860))
pop("#e18l3", T("s03", 0.1)); pop("#e18a3", T("s03", 0.6)); pop("#e18b3", T("s03", 2.6), 0.4, "y:-80"); pop("#e18p3", T("s03", 4.0))
# s04
frag("s04", C("e18l4", "tag red", "시작은 강남", 330) + cards("e18k4", [("📉 강남·서초 · 18주째 ↓", "red"), ("📉 송파 · 14주째 ↓", "")], 480))
pop("#e18l4", T("s04", 0.1)); popcards("e18k4", 2, T("s04", 1.2), 1.8)
# s05
frag("s05", C("e18l5", "tag", "번지는 중", 330) + cards("e18k5", [("🌉 한강변 · 마포·성동·동작", ""), ("🏘️ 경기 · 분당·과천도 ↓", "yel2")], 480))
pop("#e18l5", T("s05", 0.1)); popcards("e18k5", 2, T("s05", 0.6), 2.4)
# s06
frag("s06", C("e18l6", "tag yel", "이유 ① 금리", 340) + '<div class="duo" style="top:520px"><div class="bx blue" id="e18a6">🇰🇷<small>금리 ↑</small></div><div class="brk vsx">+</div><div class="bx red" id="e18b6">🇺🇸<small>금리 ↑</small></div></div>')
pop("#e18l6", T("s06", 0.1)); pop("#e18a6", T("s06", 1.4), 0.4, "x:-300"); pop("#e18b6", T("s06", 2.0), 0.4, "x:300")
# s07
frag("s07", C("e18l7", "tag yel", "이유 ② 대출 규제", 340) + C("e18i7", "ico", "🔒", 500, "font-size:200px") + C("e18p7", "pill", "돈 빌려 집 사기 어려워짐", 780))
pop("#e18l7", T("s07", 0.1)); pop("#e18i7", T("s07", 0.6), 0.4, "scale:0.3"); pop("#e18p7", T("s07", 1.4))
# s08
frag("s08", C("e18l8", "tag yel", "이유 ③ 세금 부담", 340) + C("e18i8", "ico", "💸", 500, "font-size:200px") + C("e18p8", "pill", "비싼 집일수록 더 크게", 780))
pop("#e18l8", T("s08", 0.1)); pop("#e18i8", T("s08", 0.6), 0.4, "scale:0.3"); pop("#e18p8", T("s08", 1.4))
# s09
frag("s09", C("e18l9", "tag", "통계마다 다름 · 12월 첫째 주", 340) + '<div class="duo" style="top:500px"><div class="bx red" id="e18a9" style="font-size:72px">-0.05%</div>'
     '<div class="brk vsx">vs</div><div class="bx blue" id="e18b9" style="font-size:72px">+0.04%</div></div>' + C("e18p9", "pill", "한국부동산원 vs KB", 860))
pop("#e18l9", T("s09", 0.1)); pop("#e18a9", T("s09", 0.6)); pop("#e18b9", T("s09", 1.8)); pop("#e18p9", T("s09", 4.0))
# s10
frag("s10", C("e18l10", "tag", "내년 전망", 330) + cards("e18k10", [("📉 더 내린다", "red"), ("🏠 전셋값 ↑ → 폭락은 아니다", "")], 480))
pop("#e18l10", T("s10", 0.1)); popcards("e18k10", 2, T("s10", 1.4), 1.8)
# s11
frag("s11", '<div class="report" id="e18rp"><div class="rh">한 줄 요약</div><div class="rl red">📍 강남발 하락</div><div class="rl">❓ 어디까지?</div></div>')
pop("#e18rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
# s12
frag("s12", C("e18i12", "ico", "📉", 340, "font-size:260px") + C("e18p12", "pill red", "코스피 하루 -5%?", 720) + '<div class="next" id="e18nx">다음 편 ▶ 코스피 폭락의 날</div>')
pop("#e18i12", T("s12", 0.2), 0.5, "scale:0.3"); pop("#e18p12", T("s12", 1.2)); pop("#e18nx", T("s12", 2.4), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">살 때</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">기다릴 때</div></div>'
     '<div class="cm" id="e18cm">💬 댓글로!</div>' + src("e18nb", "출처: 한국부동산원 주간 동향 보도 — 이투데이·서울경제·비즈워치(12/11)·뉴시스, 아시아투데이(12/13) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e18cm", T("s13", 1.4)); pop("#e18nb", T("s13", 1.8))

hlpaths = ""
