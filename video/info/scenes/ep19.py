KEY5 = ["5% 넘게", "5.36%", "5064", "3.53%", "7분", "사이드카", "5분", "5.89%", "8.12%", "2조 7천억 원", "이유 하나", "AI 데이터센터", "메모리 반도체", "이유 둘", "미국 금리", "9000", "5000대", "거품", "쉬어 가는", "몰빵은 조심", "마지막 정리", "투자 권유"]
TICK_TEXT = "12/11 코스피 5,064.32(-5.36%, -286.77p) · 코스닥 707.88(-3.53%) · 장 초반 매도 사이드카 · 삼성전자 17만 5,900원(-5.89%) · SK하이닉스 116만 5,000원(-8.12%) · 외국인 2조 6,918억 원 순매도 · 6/18 코스피 사상 첫 9,000 돌파(9,063.84) · "
map_over = ""
pins = ""
# s01
frag("s01", C("e19i", "ico", "📉", 400, "font-size:220px") + C("e19n", "big red", "-5.36%", 690, "font-size:170px") + C("e19p", "pill", "코스피 · 하루 만에", 920))
pop("#e19i", T("s01", 0.1), 0.5, "rotation:-20,scale:0.3"); pop("#e19n", T("s01", 1.0), 0.4, "scale:2", "power4.out"); pop("#e19p", T("s01", 0.5))
# s02
frag("s02", C("e19l2", "tag", "12월 11일 마감", 330) + cards("e19k2", [("코스피 5064 · -5.36%", "red"), ("코스닥 708 · -3.53%", "")], 480))
pop("#e19l2", T("s02", 0.1)); popcards("e19k2", 2, T("s02", 1.2), 3.0)
# s03
frag("s03", C("e19i3", "ico", "🚨", 380, "font-size:200px") + C("e19n3", "big yel", "사이드카", 620, "font-size:130px") + C("e19p3", "pill", "컴퓨터 자동 매도 5분 멈춤", 860))
pop("#e19i3", T("s03", 0.1), 0.4, "scale:0.3"); pop("#e19n3", T("s03", 1.6), 0.4, "y:80"); pop("#e19p3", T("s03", 3.0))
# s04
frag("s04", C("e19l4", "tag red", "반도체 두 종목", 330) + bars("e19b4", [("삼성전자", 5.89, "#FF4D5E", "-5.89%"), ("SK하이닉스", 8.12, "#FF4D5E", "-8.12%")], 470, 440, 9))
pop("#e19l4", T("s04", 0.1)); growbars("e19b4", 2, T("s04", 0.3), 1.6)
# s05
frag("s05", C("e19l5", "tag", "외국인 · 하루 순매도", 340) + C("e19n5", "big red", "2조 7천억 원", 500, "font-size:130px") + C("e19i5", "ico", "🏃‍♂️💨", 720, "font-size:160px"))
pop("#e19l5", T("s05", 0.1)); pop("#e19n5", T("s05", 1.2), 0.4, "scale:2", "power4.out"); pop("#e19i5", T("s05", 1.8), 0.4, "x:300")
# s06
frag("s06", C("e19l6", "tag yel", "이유 ① AI 데이터센터", 340) + C("e19i6", "ico", "🏗️", 500, "font-size:200px") + C("e19p6", "pill", "짓는 돈이 모자라 늦어질까", 780))
pop("#e19l6", T("s06", 0.1)); pop("#e19i6", T("s06", 0.8), 0.4, "scale:0.3"); pop("#e19p6", T("s06", 2.4))
# s07
frag("s07", '<div class="duo" style="top:460px"><div class="bx blue" id="e19a7">🏗️<small>데이터센터 ↓</small></div><div class="brk vsx">→</div><div class="bx red" id="e19b7">💾<small>메모리 ↓</small></div></div>' + C("e19p7", "pill red", "삼성·하이닉스가 먼저 맞았다", 820))
pop("#e19a7", T("s07", 0.2), 0.4, "x:-300"); pop("#e19b7", T("s07", 1.6), 0.4, "x:300"); pop("#e19p7", T("s07", 3.2))
# s08
frag("s08", C("e19l8", "tag yel", "이유 ② 미국 금리", 340) + C("e19i8", "ico", "🇺🇸", 500, "font-size:200px") + C("e19p8", "pill", "내년에도 더 올릴까", 780))
pop("#e19l8", T("s08", 0.1)); pop("#e19i8", T("s08", 0.6), 0.4, "scale:0.3"); pop("#e19p8", T("s08", 1.6))
# s09
frag("s09", bars("e19b9", [("6월 18일", 9064, "#FFD23F", "9064"), ("12월 11일", 5064, "#FF4D5E", "5064")], 380, 460, 9064) + C("e19p9", "pill red", "반 년 만에 9000 → 5000대", 1000))
growbars("e19b9", 2, T("s09", 0.3), 2.0); pop("#e19p9", T("s09", 3.0))
# s10
frag("s10", C("e19l10", "tag", "AI, 거품일까?", 330) + cards("e19k10", [("🫧 돈만 쓰고 벌이는 아직", "red"), ("☕ 잠깐 쉬어 가는 것뿐", "")], 480))
pop("#e19l10", T("s10", 0.1)); popcards("e19k10", 2, T("s10", 1.4), 2.2)
# s11
frag("s11", '<div class="report" id="e19rp"><div class="rh">한 줄 요약</div><div class="rl">⬆️ 반도체 ↑</div><div class="rl red">⬇️ 반도체 ↓</div><div class="rl">⚠️ 몰빵 조심</div></div>')
pop("#e19rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
# s12
frag("s12", C("e19i12", "ico", "📊", 340, "font-size:260px") + C("e19p12", "pill yel", "2026년 내 돈 결산", 720) + '<div class="next" id="e19nx">다음 편 ▶ 오른 것 · 떨어진 것</div>')
pop("#e19i12", T("s12", 0.2), 0.5, "scale:0.3"); pop("#e19p12", T("s12", 1.2)); pop("#e19nx", T("s12", 2.4), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn yel2" id="bt1">거품</div><div class="vsx">vs</div><div class="btn blue" id="bt2">아니다</div></div>'
     '<div class="cm" id="e19cm">💬 댓글로!</div>' + src("e19nb", "출처: 서울신문·이데일리·시사저널e·전자신문(12/11), 글로벌이코노믹, 서울신문(6/18 9000 돌파) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e19cm", T("s13", 1.4)); pop("#e19nb", T("s13", 1.8))

hlpaths = ""
