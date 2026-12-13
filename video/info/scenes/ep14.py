KEY5 = ["15년", "3.00%", "3.25%", "4.53", "6.67%", "모두 올랐습니다", "보금자리론", "동결", "5.20%", "3억 원", "1%p", "300만 원", "25만 원", "변동금리", "65.6%", "60.5%", "바로", "미국", "0.25%p", "연말정산"]
TICK_TEXT = "한국은행 기준금리 3.00%→3.25% (11/26) · 5대 은행 주담대 변동 연 4.53~6.67% (12/7) · 보금자리론 30년 5.20% 동결 · 고정금리 비중 65.6%→60.5% · "
map_over = ""
pins = ""
# s01
frag("s01", C("e14i", "ico", "🏠", 340, "font-size:260px") + C("e14n", "big red", "15년 만에 최고", 680, "font-size:120px") + C("e14p", "pill", "내 이자는?", 900))
pop("#e14i", T("s01", 0.1), 0.5, "scale:0.3"); pop("#e14n", T("s01", 0.8), 0.4, "scale:2", "power4.out"); pop("#e14p", T("s01", 3.6))
# s02
frag("s02", C("e14l2", "tag blue", "🇰🇷 11월 26일 · 한국은행 기준금리", 340) + bars("e14b2", [("전", 3.0, "#4DA3FF", "3.00%"), ("후", 3.25, "#FF4D5E", "3.25%")], 470, 420, 3.25))
pop("#e14l2", T("s02", 0.1)); growbars("e14b2", 2, T("s02", 2.6), 1.0)
# s03
frag("s03", C("e14l3", "lab", "12월 7일 · 5대 은행 주담대 (변동)", 360) + C("e14n3", "big red", "연 4.53~6.67%", 500, "font-size:120px"))
pop("#e14n3", T("s03", 3.6), 0.4, "y:80")
# s04
frag("s04", cards("e14k4", [("⬆️ 아래쪽 금리도 ↑", "red"), ("⬆️ 위쪽 금리도 ↑", "red")], 460) + C("e14p4", "pill", "12월 1일보다", 380))
pop("#e14p4", T("s04", 0.1)); popcards("e14k4", 2, T("s04", 0.8), 0.8)
# s05
frag("s05", C("e14l5", "tag", "보금자리론 · 30년 만기", 340) + C("e14n5", "big blue", "5.20%", 480, "font-size:170px") + C("e14st5", "stampx", "동결", 760))
pop("#e14l5", T("s05", 0.1)); pop("#e14n5", T("s05", 2.4)); pop("#e14st5", T("s05", 1.4), 0.3, "scale:3", "power4.out")
# s06
frag("s06", C("e14l6", "tag yel", "3억 원 빌렸다면", 340) + C("e14p6", "pill red", "금리 +1%p", 470) + '<div class="big yel" id="e14n6" style="top:600px;font-size:130px">0원</div>' + C("e14q6", "lab", "1년 이자 더 (대략)", 800))
pop("#e14l6", T("s06", 0.8)); pop("#e14p6", T("s06", 2.4)); count("#e14n6", T("s06", 3.8), 0, 3000000, 1.2, "won"); pop("#e14q6", T("s06", 4.6))
# s07
frag("s07", C("e14i7", "ico", "💸", 360, "font-size:200px") + C("e14n7", "big red", "한 달 +25만 원", 640, "font-size:120px"))
pop("#e14i7", T("s07", 0.1), 0.4, "scale:0.3"); pop("#e14n7", T("s07", 0.8), 0.4, "y:80")
# s08
frag("s08", C("e14l8", "lab", "고정금리 비중 (잔액)", 330) + bars("e14b8", [("작년 12월", 65.6, "#4DA3FF", "65.6%"), ("올해 10월", 60.5, "#FF4D5E", "60.5%")], 440, 360, 65.6) + C("e14p8", "pill", "변동금리 고르는 사람 ↑", 960))
pop("#e14p8", T("s08", 0.3)); growbars("e14b8", 2, T("s08", 4.0), 1.6)
# s09
frag("s09", '<div class="duo" style="top:420px"><div class="bx blue" id="e14a9">📈<small>금리 ↑</small></div><div class="brk vsx">→</div><div class="bx red" id="e14b9">💸<small>내 이자 바로 ↑</small></div></div>' + C("e14p9", "pill yel", "변동금리", 760))
pop("#e14p9", T("s09", 0.1)); pop("#e14a9", T("s09", 1.2), 0.4, "x:-300"); pop("#e14b9", T("s09", 2.2), 0.4, "x:300")
# s10
frag("s10", C("e14l10", "tag blue", "🇺🇸 미국도 12월 인상", 380) + C("e14p10", "pill red", "내년 더 올릴 수도", 560))
pop("#e14l10", T("s10", 0.1)); pop("#e14p10", T("s10", 2.0))
# s11
frag("s11", '<div class="report" id="e14rp"><div class="rh">한 줄 요약</div><div class="rl">0.25%p = 작아 보여도</div><div class="rl red">💸 통장엔 크게</div></div>')
pop("#e14rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
# s12
frag("s12", C("e14i12", "ico", "🧾", 340, "font-size:260px") + C("e14p12", "pill yel", "올해 바뀌는 것만", 720) + '<div class="next" id="e14nx">다음 편 ▶ 1월 연말정산</div>')
pop("#e14i12", T("s12", 0.2), 0.5, "rotation:-20,scale:0.3"); pop("#e14p12", T("s12", 1.2)); pop("#e14nx", T("s12", 2.4), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">고정금리</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">변동금리</div></div>'
     '<div class="cm" id="e14cm">💬 댓글로!</div>' + src("e14nb", "출처: 머니투데이(11/26 기준금리), 은행 주담대 금리 보도(12/7), 한국주택금융공사(보금자리론 12월), 비즈워치(고정금리 비중) · 계산은 단순 예시"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e14cm", T("s13", 1.4)); pop("#e14nb", T("s13", 1.8))

hlpaths = ""
