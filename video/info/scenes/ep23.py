KEY5 = ["1월 25일", "공청회", "과잉생산", "15%", "25%", "1월 5일", "확정은 아닙니다", "대미 투자", "3500억 달러", "1500억 달러", "2000억 달러", "15% 틀", "10%p", "자동차", "일자리", "주가", "환율", "한 줄 요약", "15만 원", "투자 권유"]
TICK_TEXT = "USTR 과잉생산 관세안 · 한국 기본안 최대 15% · 합의 이행 미흡 시 최대 25% 대안 · 서면 의견 1/5까지 · 공청회 1/25 · 확정 아님 · 대미 투자 3500억 달러(조선 1500 + 전략 2000) · "
map_over = ""
pins = ""
frag("s01", C("e23l", "tag red", "D-day", 340) + C("e23n", "big yel", "1월 25일", 480, "font-size:150px") + C("e23p", "pill", "수출 기업 운명의 날", 760))
pop("#e23l", T("s01", 0.1)); pop("#e23n", T("s01", 0.4), 0.4, "scale:2", "power4.out"); pop("#e23p", T("s01", 2.0))
frag("s02", C("e23i2", "ico", "🏛️", 400, "font-size:220px") + C("e23p2", "pill blue", "미국 무역대표부 공청회", 720))
pop("#e23i2", T("s02", 0.2), 0.4, "scale:0.3"); pop("#e23p2", T("s02", 0.8))
frag("s03", C("e23l3", "tag", "이유", 340) + C("e23n3", "big red", "과잉생산", 480, "font-size:140px") + C("e23p3", "pill", "많이 만들어 싸게 판다?", 740))
pop("#e23l3", T("s03", 0.1)); pop("#e23n3", T("s03", 0.6), 0.4, "scale:2", "power4.out"); pop("#e23p3", T("s03", 2.0))
frag("s04", C("e23l4", "tag blue", "기본안", 340) + C("e23n4", "big blue", "최대 15%", 500, "font-size:150px"))
pop("#e23l4", T("s04", 0.1)); pop("#e23n4", T("s04", 1.6), 0.4, "scale:2", "power4.out")
frag("s05", C("e23l5", "tag red", "대안 · 약속 안 지키면", 340) + C("e23n5", "big red", "최대 25%", 500, "font-size:150px"))
pop("#e23l5", T("s05", 0.4)); pop("#e23n5", T("s05", 2.6), 0.4, "scale:2", "power4.out")
frag("s06", cards("e23k6", [("1/5 의견 마감", ""), ("1/25 공청회", "yel2"), ("그 뒤 최종 결정", "")], 400) + C("e23p6", "pill red", "아직 확정 아님", 900))
popcards("e23k6", 3, T("s06", 0.2), 1.0); pop("#e23p6", T("s06", 3.8))
frag("s07", C("e23l7", "tag", "약속 = 대미 투자", 340) + C("e23n7", "big yel", "3500억 달러", 500, "font-size:120px"))
pop("#e23l7", T("s07", 0.1)); pop("#e23n7", T("s07", 2.6), 0.4, "scale:2", "power4.out")
frag("s08", bars("e23b8", [("조선", 1500, "#7aa2ff", "1500억"), ("전략 분야", 2000, "#ffd23f", "2000억")], 420, 400))
growbars("e23b8", 2, T("s08", 0.3), 1.6)
frag("s09", C("e23i9", "ico", "🇰🇷", 400, "font-size:200px") + C("e23p9", "pill blue", "정부: 15% 틀 안에서 협의", 700))
pop("#e23i9", T("s09", 0.1), 0.4, "scale:0.3"); pop("#e23p9", T("s09", 0.8))
frag("s10", '<div class="duo" style="top:420px"><div class="bx blue" id="e23a10" style="font-size:80px">15%</div>'
     '<div class="brk vsx">vs</div><div class="bx red" id="e23b10" style="font-size:80px">25%</div></div>' + C("e23i10", "ico", "🚗", 700, "font-size:160px") + C("e23p10", "pill", "값이 그만큼 비싸짐", 920))
pop("#e23a10", T("s10", 0.2)); pop("#e23b10", T("s10", 1.2)); pop("#e23i10", T("s10", 4.2), 0.4, "x:-300"); pop("#e23p10", T("s10", 5.6))
frag("s11", cards("e23k11", [("🏭 공장", ""), ("👷 일자리", ""), ("📉 주가·환율", "red")], 420))
popcards("e23k11", 3, T("s11", 0.6), 1.0)
frag("s12", '<div class="report" id="e23rp"><div class="rh">한 줄 요약</div><div class="rl">🛡️ 15% 막기</div><div class="rl red">⚠️ 25% 가나</div></div>')
pop("#e23rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s13", C("e23i13", "ico", "💸", 340, "font-size:240px") + C("e23p13", "pill yel", "전 국민 15만 원?", 700) + '<div class="next" id="e23nx">다음 편 ▶ K-보너스</div>')
pop("#e23i13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e23p13", T("s13", 2.0)); pop("#e23nx", T("s13", 3.2), 0.4, "x:300")
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">15%</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">25%</div></div>'
     '<div class="cm" id="e23cm">💬 어느 쪽일까?</div>' + src("e23nb", "출처: 법률신문(USTR 과잉생산 관세안), 비즈워치·메트로서울(11/26 의견·공청회 일정), 뉴스웨이(3500억 달러 투자·정부 입장) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e23cm", T("s14", 1.2)); pop("#e23nb", T("s14", 1.6))
hlpaths = ""
