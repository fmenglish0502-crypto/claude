KEY5 = ["2026년", "떨어진 것", "9000", "5000대", "101만 원", "59만 원", "24%", "31%", "꺾이기", "오른 것", "6%대", "4%대", "9.5%", "10%", "4%", "두 번 아팠습니다", "조금 웃었습니다", "빌린 사람", "모은 사람", "다섯 가지", "제일 아팠던", "투자 권유"]
TICK_TEXT = "코스피 6/18 9,063.84 → 12/11 5,064.32 · 국내 금 한 돈 최고 101만 → 59만 원(올해 -24%) · 비트코인 12/3→12/5 약 -31% · 서울 아파트 2주 연속 하락 · 주담대 변동 4.53~6.67% · 저축은행 1년 평균 3.96% · 국민연금 9.5%→10% · 지역 건보료 +4.0% · "
map_over = ""
pins = ""
# s01
frag("s01", C("e20i", "ico", "💰", 400, "font-size:220px") + C("e20n", "big yel", "2026 결산", 690, "font-size:140px") + C("e20p", "pill", "내 돈, 어떻게 됐나", 920))
pop("#e20i", T("s01", 0.1), 0.5, "rotation:-20,scale:0.3"); pop("#e20n", T("s01", 0.6), 0.4, "scale:2", "power4.out"); pop("#e20p", T("s01", 2.0))
# s02
frag("s02", C("e20l2", "tag red", "📉 떨어진 것 ① 코스피", 340) + '<div class="duo" style="top:500px"><div class="bx" id="e20a2" style="font-size:90px;text-decoration:line-through;color:#8890b0">9000</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e20b2" style="font-size:90px">5000대</div></div>')
pop("#e20l2", T("s02", 0.1)); pop("#e20a2", T("s02", 1.4)); pop("#e20b2", T("s02", 2.8), 0.4, "y:-80")
# s03
frag("s03", C("e20l3", "tag red", "② 국내 금 · 한 돈", 340) + '<div class="duo" style="top:500px"><div class="bx" id="e20a3" style="font-size:80px;text-decoration:line-through;color:#8890b0">101만</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e20b3" style="font-size:80px">59만</div></div>' + C("e20p3", "pill red", "올해 -24%", 820))
pop("#e20l3", T("s03", 0.1)); pop("#e20a3", T("s03", 1.6)); pop("#e20b3", T("s03", 3.0), 0.4, "y:-80"); pop("#e20p3", T("s03", 4.6))
# s04
frag("s04", C("e20l4", "tag red", "③ 비트코인", 340) + C("e20n4", "big red", "-31%", 500, "font-size:170px") + C("e20p4", "pill", "12월 초 · 이틀 만에", 780))
pop("#e20l4", T("s04", 0.1)); pop("#e20n4", T("s04", 1.2), 0.4, "scale:2", "power4.out"); pop("#e20p4", T("s04", 0.6))
# s05
frag("s05", C("e20l5", "tag red", "④ 서울 아파트", 340) + C("e20i5", "ico", "🏙️", 500, "font-size:200px") + C("e20p5", "pill red", "꺾이기 시작", 780))
pop("#e20l5", T("s05", 0.1)); pop("#e20i5", T("s05", 0.4), 0.4, "scale:0.3"); pop("#e20p5", T("s05", 1.2))
# s06
frag("s06", C("e20l6", "tag yel", "📈 오른 것 ① 대출 이자", 340) + C("e20n6", "big yel", "6%대", 500, "font-size:170px") + C("e20p6", "pill", "주담대 변동금리 · 높게는", 780))
pop("#e20l6", T("s06", 0.1)); pop("#e20n6", T("s06", 2.2), 0.4, "scale:2", "power4.out"); pop("#e20p6", T("s06", 1.4))
# s07
frag("s07", C("e20l7", "tag yel", "② 예금 이자", 340) + C("e20n7", "big yel", "4%대", 500, "font-size:170px") + C("e20p7", "pill blue", "저축은행 · 다시 등장", 780))
pop("#e20l7", T("s07", 0.1)); pop("#e20n7", T("s07", 2.0), 0.4, "scale:2", "power4.out"); pop("#e20p7", T("s07", 1.2))
# s08
frag("s08", C("e20l8", "tag yel", "③ 국민연금 · 올해 → 내년", 340) + '<div class="duo" style="top:500px"><div class="bx blue" id="e20a8" style="font-size:80px">9.5%</div>'
     '<div class="brk vsx">→</div><div class="bx red" id="e20b8" style="font-size:80px">10%</div></div>')
pop("#e20l8", T("s08", 0.1)); pop("#e20a8", T("s08", 0.8)); pop("#e20b8", T("s08", 2.0), 0.4, "y:-80")
# s09
frag("s09", C("e20l9", "tag yel", "④ 건보료 · 지역가입자", 340) + C("e20n9", "big red", "+4%", 500, "font-size:170px") + C("e20p9", "pill", "평균", 780))
pop("#e20l9", T("s09", 0.1)); pop("#e20n9", T("s09", 1.2), 0.4, "scale:2", "power4.out"); pop("#e20p9", T("s09", 0.6))
# s10
frag("s10", C("e20l10", "tag red", "💸 빚내서 투자 = 두 번 아픔", 330) + cards("e20k10", [("📉 값은 떨어지고", "red"), ("📈 이자는 오르고", "")], 480))
pop("#e20l10", T("s10", 0.1)); popcards("e20k10", 2, T("s10", 2.4), 1.0)
# s11
frag("s11", C("e20i11", "ico", "😊", 400, "font-size:220px") + C("e20p11", "pill blue", "예금으로 모은 사람", 700))
pop("#e20i11", T("s11", 0.1), 0.4, "scale:0.3"); pop("#e20p11", T("s11", 0.5))
# s12
frag("s12", '<div class="report" id="e20rp"><div class="rh">한 줄 요약</div><div class="rl red">😢 빌린 사람</div><div class="rl">😊 모은 사람</div></div>')
pop("#e20rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
# s13
frag("s13", C("e20i13", "ico", "📝", 340, "font-size:260px") + C("e20p13", "pill yel", "1월 돈 정리 5가지", 720) + '<div class="next" id="e20nx">다음 편 ▶ 새해 첫 달</div>')
pop("#e20i13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e20p13", T("s13", 1.2)); pop("#e20nx", T("s13", 2.4), 0.4, "x:300")
# s14
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">주식·코인</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">이자</div></div>'
     '<div class="cm" id="e20cm">💬 제일 아팠던 건?</div>' + src("e20nb", "출처: 11~19편 출처 종합(서울신문·파이낸셜뉴스·한국경제·이투데이·머니투데이·쿠키뉴스 등), 국민연금 보험료율은 2025년 연금개혁 · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e20cm", T("s14", 1.4)); pop("#e20nb", T("s14", 1.8))

hlpaths = ""
