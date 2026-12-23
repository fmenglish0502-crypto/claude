KEY5 = ["2%", "5173", "117포인트", "1조 1319억 원", "13거래일", "미국", "반도체", "만장일치", "331 대 0", "서명", "AI 반도체", "장비 수리", "예외", "허가 절차", "반사이익", "한 줄 요약", "174곳"]
TICK_TEXT = "12/22 코스피 5173.41(-2.21%) · 코스닥 744.27(-1.97%) · 외국인 1조 1319억 순매도, 13거래일 연속 · 미 의회 대중 반도체 수출통제 강화법: 상원 만장일치·하원 331대0, 대통령 서명 남음 · 기존 중국 공장 예외 조항 · "
map_over = ""
pins = ""
frag("s01", C("e26l", "tag red", "12월 22일 · 크리스마스 앞", 340) + C("e26n", "big red", "-2.21%", 480, "font-size:170px") + C("e26p", "pill", "코스피 하루 급락", 780))
pop("#e26l", T("s01", 0.1)); pop("#e26n", T("s01", 0.9), 0.4, "scale:2", "power4.out"); pop("#e26p", T("s01", 0.5))
frag("s02", C("e26n2", "big", "5173", 460, "font-size:180px") + C("e26p2", "pill red", "▼ 117포인트", 760))
pop("#e26n2", T("s02", 0.4), 0.4, "scale:2", "power4.out"); pop("#e26p2", T("s02", 2.2))
frag("s03", C("e26l3", "tag", "외국인 · 하루에", 340) + C("e26n3", "big red", "-1조 1319억", 480, "font-size:120px") + C("e26p3", "pill red", "13거래일 연속 매도", 760))
pop("#e26l3", T("s03", 0.1)); pop("#e26n3", T("s03", 0.8), 0.4, "scale:2", "power4.out"); pop("#e26p3", T("s03", 2.6))
frag("s04", C("e26i4", "ico", "🇺🇸", 360, "font-size:200px") + C("e26p4", "pill", "대중국 반도체 수출 통제 강화법", 680))
pop("#e26i4", T("s04", 0.1), 0.4, "scale:0.3"); pop("#e26p4", T("s04", 1.6))
frag("s05", '<div class="duo" style="top:420px"><div class="bx blue" id="e26a5" style="font-size:60px">상원<br>만장일치</div>'
     '<div class="brk vsx">+</div><div class="bx blue" id="e26b5" style="font-size:60px">하원<br>331 : 0</div></div>' + C("e26p5", "pill yel", "✍️ 트럼프 서명만 남음", 780))
pop("#e26a5", T("s05", 0.1)); pop("#e26b5", T("s05", 1.3)); pop("#e26p5", T("s05", 2.8))
frag("s06", cards("e26k6", [("🚫 첨단 AI 칩 → 중국 차단", "red"), ("🔧 장비 수리도 허가 필요", "")], 440))
popcards("e26k6", 2, T("s06", 0.8), 2.4)
frag("s07", C("e26i7", "ico", "🏭", 380, "font-size:200px") + C("e26p7", "pill", "삼성 시안 · SK 우시·다롄", 680) + C("e26q7", "big yel", "?", 800, "font-size:120px"))
pop("#e26i7", T("s07", 0.1), 0.4, "scale:0.3"); pop("#e26p7", T("s07", 0.8)); pop("#e26q7", T("s07", 2.0))
frag("s08", C("e26l8", "tag blue", "이미 돌아가던 공장", 340) + C("e26n8", "big blue", "예외 가능성 ↑", 480, "font-size:110px") + C("e26p8", "pill", "단, 회사 이름이 적힌 건 아님", 760))
pop("#e26l8", T("s08", 0.1)); pop("#e26n8", T("s08", 0.9), 0.4, "scale:2", "power4.out"); pop("#e26p8", T("s08", 3.6))
frag("s09", C("e26i9", "ico", "📋", 380, "font-size:200px") + C("e26p9", "pill red", "해마다 장비 반입 허가는 그대로", 700))
pop("#e26i9", T("s09", 0.1), 0.4, "scale:0.3"); pop("#e26p9", T("s09", 1.4))
frag("s10", C("e26l10", "tag blue", "🙂 좋게 보는 쪽", 340) + cards("e26k10", [("🇨🇳 중국 경쟁사 증설 ✕", ""), ("🇰🇷 우리 회사 반사이익", "blue")], 480))
pop("#e26l10", T("s10", 0.1)); popcards("e26k10", 2, T("s10", 1.2), 2.2)
frag("s11", '<div class="report" id="e26rp"><div class="rh">한 줄 요약</div><div class="rl red">😨 시장은 겁먹음</div><div class="rl">🏭 공장은 예외 쪽</div></div>')
pop("#e26rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s12", C("e26i12", "ico", "🏦", 340, "font-size:240px") + '<div class="next" id="e26nx">다음 편 ▶ 한국은행, 세종으로</div>')
pop("#e26i12", T("s12", 0.2), 0.5, "scale:0.3"); pop("#e26nx", T("s12", 1.2), 0.4, "x:300")
frag("s13", '<div class="vs"><div class="btn yel2" id="bt1">악재</div><div class="vsx">vs</div><div class="btn blue" id="bt2">호재</div></div>'
     '<div class="cm" id="e26cm">💬 당신의 생각은?</div>' + src("e26nb", "출처: 서울신문·아시아경제(12/22 마감시황), VOA·이비엔·아이뉴스24(미 의회 반도체 수출통제법) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e26cm", T("s13", 1.2)); pop("#e26nb", T("s13", 1.6))
hlpaths = ""
