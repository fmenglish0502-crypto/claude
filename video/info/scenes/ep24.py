KEY5 = ["반도체", "세금", "11월 30일", "K-보너스", "국민 배당", "15만 원", "38조 9666억 원", "20%", "15만 2600원", "공식 금액은 아직 없습니다", "찬성", "아직 검토하지 않았다", "추경", "반대 의견", "청구서", "빚부터", "한 줄 요약", "1500조"]
TICK_TEXT = "11/30 김민석 민주당 대표 'K-보너스·국민배당' 제안 · 반도체 호황 초과 세수 · 미래대응기금 38조 9666억 원의 20% = 1인당 약 15만 2600원(언론 계산) · 12/9 기획예산처 '아직 검토 안 해' · 국민의힘 '미래세대 청구서' · "
map_over = ""
pins = ""
frag("s01", C("e24i", "ico", "💾", 380, "font-size:220px") + C("e24n", "big yel", "더 걷힌 세금", 680, "font-size:120px") + C("e24p", "pill", "국민에게 나눠 줄까?", 900))
pop("#e24i", T("s01", 0.1), 0.5, "rotation:-20,scale:0.3"); pop("#e24n", T("s01", 1.4), 0.4, "scale:2", "power4.out"); pop("#e24p", T("s01", 2.8))
frag("s02", C("e24l2", "tag blue", "11월 30일 · 민주당 제안", 340) + C("e24n2", "big yel", "K-보너스", 500, "font-size:150px") + C("e24p2", "pill", "국민 배당", 780))
pop("#e24l2", T("s02", 0.1)); pop("#e24n2", T("s02", 3.0), 0.4, "scale:2", "power4.out"); pop("#e24p2", T("s02", 4.4))
frag("s03", C("e24i3", "ico", "🔁", 400, "font-size:220px") + C("e24p3", "pill blue", "반도체 세금 → 국민", 720))
pop("#e24i3", T("s03", 0.1), 0.4, "rotation:-90,scale:0.3"); pop("#e24p3", T("s03", 0.8))
frag("s04", C("e24l4", "tag", "한 사람에", 340) + C("e24n4", "big yel", "약 15만 원", 500, "font-size:140px"))
pop("#e24l4", T("s04", 0.6)); pop("#e24n4", T("s04", 1.6), 0.4, "scale:2", "power4.out")
frag("s05", cards("e24k5", [("미래대응기금 38.9조", ""), ("× 20% 전부 현금", ""), ("= 1인당 15만 2600원", "yel2")], 400))
popcards("e24k5", 3, T("s05", 0.4), 2.0)
frag("s06", '<div class="stampx" id="e24st" style="top:480px">공식 금액 없음</div>' + C("e24p6", "pill", "언론 계산치", 780))
pop("#e24p6", T("s06", 0.3)); pop("#e24st", T("s06", 1.6), 0.4, "scale:3,rotation:-15", "power4.out")
frag("s07", C("e24l7", "tag blue", "👍 찬성 쪽", 340) + C("e24i7", "ico", "🤝", 470, "font-size:200px") + C("e24p7", "pill blue", "번 돈, 다 같이 나누자", 760))
pop("#e24l7", T("s07", 0.1)); pop("#e24i7", T("s07", 0.8), 0.4, "scale:0.3"); pop("#e24p7", T("s07", 2.4))
frag("s08", C("e24l8", "tag", "12월 9일 · 정부", 340) + C("e24n8", "big", "아직 검토 안 함", 500, "font-size:100px"))
pop("#e24l8", T("s08", 0.1)); pop("#e24n8", T("s08", 2.6), 0.4, "scale:2", "power4.out")
frag("s09", C("e24i9", "ico", "🚪", 400, "font-size:220px") + C("e24p9", "pill yel", "추경 없으면 어렵다", 720))
pop("#e24i9", T("s09", 0.1), 0.4, "scale:0.3"); pop("#e24p9", T("s09", 1.8))
frag("s10", C("e24l10", "tag red", "👎 반대 쪽", 340) + C("e24n10", "big red", "미래 세대 청구서", 500, "font-size:96px") + C("e24p10", "pill", "국민의힘", 740))
pop("#e24l10", T("s10", 0.1)); pop("#e24p10", T("s10", 0.8)); pop("#e24n10", T("s10", 2.2), 0.4, "scale:2", "power4.out")
frag("s11", C("e24i11", "ico", "🧑‍💼", 400, "font-size:200px") + C("e24p11", "pill red", "2030: 빚부터 갚아라", 720))
pop("#e24i11", T("s11", 0.1), 0.4, "scale:0.3"); pop("#e24p11", T("s11", 2.0))
frag("s12", '<div class="report" id="e24rp"><div class="rh">한 줄 요약</div><div class="rl">💡 아직 아이디어</div><div class="rl red">🚪 추경이 관문</div></div>')
pop("#e24rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s13", C("e24i13", "ico", "🏛️", 340, "font-size:240px") + C("e24p13", "pill red", "나랏빚 1500조", 700) + '<div class="next" id="e24nx">다음 편 ▶ 나랏빚</div>')
pop("#e24i13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e24p13", T("s13", 2.6)); pop("#e24nx", T("s13", 3.6), 0.4, "x:300")
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">받고 싶다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">빚부터</div></div>'
     '<div class="cm" id="e24cm">💬 당신의 생각은?</div>' + src("e24nb", "출처: 세계일보(12/4 제안·계산·국민의힘 반응), 한국경제(청와대·추경 분석), 세계일보(12/9 기획예산처 장관), 위키트리(2030 반응)"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e24cm", T("s14", 1.2)); pop("#e24nb", T("s14", 1.6))
hlpaths = ""
