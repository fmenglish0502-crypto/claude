KEY5 = ["놀라셨나요", "세 집 중 한 집", "288만 세대", "30.7%", "221만", "427만", "9만 5860원", "4%", "작년 소득", "올해 재산", "내년 10월", "26만 7천 원", "조정 신청", "보증금", "거절", "말만으로는", "내년 5월", "작년의 나", "지금", "내년 여름", "서울 집값", "1577-1000"]
TICK_TEXT = "지역가입자 936만 세대 중 288만(30.7%) 인상·221만 인하·427만 그대로 · 11월분 세대당 평균 9만 5,860원(+4.0%) · 2025년 소득 + 2026년 재산 반영, 2027년 10월까지 적용 · 조정 신청: 휴·폐업, 소득 증감, 재산 매각, 보증금 변경(증빙 필요) · "
map_over = ""
pins = ""
# s01
frag("s01", C("e17i", "ico", "🧾", 400, "font-size:220px") + C("e17n", "big red", "세 집 중 한 집 ↑", 690, "font-size:110px") + C("e17p", "pill", "11월 건보료 고지서", 900))
pop("#e17i", T("s01", 0.1), 0.5, "rotation:-20,scale:0.3"); pop("#e17p", T("s01", 0.8)); pop("#e17n", T("s01", 2.4), 0.4, "scale:2", "power4.out")
# s02
frag("s02", C("e17l2", "tag", "지역가입자 936만 세대 중", 340) + '<div class="big red" id="e17n2" style="top:480px;font-size:170px">0</div>' + C("e17p2", "pill red", "288만 세대 올랐다", 760))
pop("#e17l2", T("s02", 0.1)); count("#e17n2", T("s02", 1.6), 0, 30.7, 1.3, "p1"); pop("#e17p2", T("s02", 3.2))
# s03
frag("s03", bars("e17b3", [("올랐다", 288, "#FF4D5E", "288만"), ("내렸다", 221, "#4DA3FF", "221만"), ("그대로", 427, "#5b6690", "427만")], 400, 460, 440) + C("e17p3", "pill", "단위: 세대", 1000))
growbars("e17b3", 3, T("s03", 0.2), 1.0); pop("#e17p3", T("s03", 0.4))
# s04
frag("s04", C("e17l4", "tag yel", "세대당 한 달 평균", 340) + '<div class="big yel" id="e17n4" style="top:480px;font-size:140px">0</div>' + C("e17p4", "pill red", "작년보다 +4%", 740))
pop("#e17l4", T("s04", 0.1)); count("#e17n4", T("s04", 0.5), 80000, 95860, 1.4, "won"); pop("#e17p4", T("s04", 2.6))
# s05
frag("s05", C("e17l5", "tag yel", "📅 매년 11월 다시 계산", 330) + cards("e17k5", [("💼 작년 소득", ""), ("🏠 올해 재산", "yel2")], 480))
pop("#e17l5", T("s05", 0.1)); popcards("e17k5", 2, T("s05", 2.4), 1.0)
# s06
frag("s06", cards("e17k6", [("2025년 소득 + 2026년 재산", ""), ("→ 2027년 10월까지 이 금액", "yel2")], 440))
popcards("e17k6", 2, T("s06", 0.3), 2.4)
# s07
frag("s07", C("e17l7", "tag red", "실제 사례 · 부산 한 가입자", 340) + '<div class="duo" style="top:500px"><div class="bx" id="e17a7" style="font-size:72px;text-decoration:line-through;color:#8890b0">17만 9천</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e17b7" style="font-size:72px">26만 7천</div></div>' + C("e17p7", "pill", "한 달 보험료", 820))
pop("#e17l7", T("s07", 0.1)); pop("#e17a7", T("s07", 0.8)); pop("#e17b7", T("s07", 2.2), 0.4, "y:-80"); pop("#e17p7", T("s07", 2.8))
# s08
frag("s08", C("e17l8", "tag yel", "줄이는 법 · 조정 신청", 330) + cards("e17k8", [("🏪 가게를 접었다", ""), ("💼 일을 그만뒀다", ""), ("🏠 집·땅을 팔았다", "yel2")], 460))
pop("#e17l8", T("s08", 0.1)); popcards("e17k8", 3, T("s08", 1.4), 1.0)
# s09
frag("s09", cards("e17k9", [("📄 전월세 보증금이 바뀌었다", "")], 460) + C("e17p9", "pill red", "증빙 서류가 있어야 함", 700))
popcards("e17k9", 1, T("s09", 0.2)); pop("#e17p9", T("s09", 1.6))
# s10
frag("s10", C("e17i10", "ico", "🙅", 380, "font-size:200px") + C("e17st10", "stampx", "거절", 640, "font-size:110px") + C("e17p10", "pill", "\"올해 벌이가 줄었어요\" 말만으로는", 900))
pop("#e17i10", T("s10", 0.1), 0.4, "scale:0.3"); pop("#e17st10", T("s10", 1.2), 0.3, "scale:3", "power4.out"); pop("#e17p10", T("s10", 2.4))
# s11
frag("s11", C("e17l11", "tag", "왜?", 330) + cards("e17k11", [("📝 올해 소득 = 내년 5월", ""), ("☀️ 그 뒤에 반영 (내년 여름)", "yel2")], 460))
pop("#e17l11", T("s11", 0.1)); popcards("e17k11", 2, T("s11", 0.6), 2.6)
# s12
frag("s12", '<div class="report" id="e17rp"><div class="rh">한 줄 요약</div><div class="rl">🧾 작년 기준</div><div class="rl">📄 서류 = 지금</div><div class="rl red">☀️ 아니면 여름</div></div>')
pop("#e17rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
# s13
frag("s13", C("e17i13", "ico", "🏙️", 340, "font-size:260px") + C("e17p13", "pill red", "2년 8개월 만에 꺾였다", 720) + '<div class="next" id="e17nx">다음 편 ▶ 서울 집값</div>')
pop("#e17i13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e17p13", T("s13", 1.2)); pop("#e17nx", T("s13", 2.0), 0.4, "x:300")
# s14
frag("s14", '<div class="vs"><div class="btn yel2" id="bt1">올랐다</div><div class="vsx">vs</div><div class="btn blue" id="bt2">내렸다</div></div>'
     '<div class="cm" id="e17cm">💬 댓글로!</div>' + src("e17nb", "출처: 국민건강보험공단 발표(11/26) 보도 — 쿠키뉴스·서울경제TV·간호사신문·톱스타뉴스 · 자세한 건 건강보험공단 1577-1000"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e17cm", T("s14", 1.4)); pop("#e17nb", T("s14", 1.8))

hlpaths = ""
