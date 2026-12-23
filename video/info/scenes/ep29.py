KEY5 = ["50조 원", "일자리", "서민금융", "주거", "12월 22일", "3대 민생 프로젝트", "3.9%", "6년 만", "4.1%", "2.4%", "35조", "11조 5천억", "3조 7천억 원", "239만 명", "10대 그룹", "207만 명", "251만 가구", "48만 호", "700만 명", "찬성", "반대 의견", "반도체", "한 줄 요약", "1월 1일"]
TICK_TEXT = "12/22 2027 경제정책방향 · 성장률 3.9%(한은 4.1%) · 물가 2.4% · 취업자 +22만 · 3대 민생 50조: 주거 35조(251만 가구)·일자리 11.5조(239만 명)·서민금융 3.7조(207만 명) · 수혜 약 700만 명(중복 포함) · "
map_over = ""
pins = ""
frag("s01", C("e29n", "big yel", "50조", 380, "font-size:180px") + cards("e29k", [("💼 일자리", ""), ("💳 서민금융", ""), ("🏠 주거", "")], 640))
pop("#e29n", T("s01", 0.3), 0.4, "scale:2", "power4.out"); popcards("e29k", 3, T("s01", 2.4), 0.7)
frag("s02", C("e29l2", "tag", "12/22 · 2027 경제정책 방향", 340) + C("e29n2", "big", "3대 민생 프로젝트", 500, "font-size:100px"))
pop("#e29l2", T("s02", 0.1)); pop("#e29n2", T("s02", 2.4), 0.4, "scale:2", "power4.out")
frag("s03", C("e29l3", "tag blue", "내년 성장률", 340) + C("e29n3", "big blue", "3.9%", 480, "font-size:180px") + C("e29p3", "pill", "6년 만에 최고", 780))
pop("#e29l3", T("s03", 0.1)); pop("#e29n3", T("s03", 1.0), 0.4, "scale:2", "power4.out"); pop("#e29p3", T("s03", 3.0))
frag("s04", '<div class="duo" style="top:420px"><div class="bx blue" id="e29a4" style="font-size:56px">한국은행<br>4.1%</div>'
     '<div class="brk vsx"> </div><div class="bx red" id="e29b4" style="font-size:56px">물가<br>2.4%</div></div>')
pop("#e29a4", T("s04", 0.2)); pop("#e29b4", T("s04", 2.0))
frag("s05", bars("e29b5", [("주거", 35, "#ffd23f", "35조"), ("일자리", 11.5, "#4aa3ff", "11.5조"), ("서민금융", 3.7, "#ff8a5a", "3.7조")], 420, 420), end=E("s06") + GAP)
growbars("e29b5", 1, T("s05", 1.0), 1.0)
J.append(f'tl.fromTo("#e29b5b1",{{scaleY:0}},{{scaleY:1,duration:0.6}},{T("s06", 0.1):.3f});')
J.append(f'tl.fromTo("#e29b5b2",{{scaleY:0}},{{scaleY:1,duration:0.6}},{T("s06", 1.8):.3f});')
J.append(f'tl.set(["#e29b5b1","#e29b5b2"],{{scaleY:0}},{T("s05", 0):.3f});')
frag("s07", C("e29l7", "tag blue", "💼 일자리 · 훈련", 340) + C("e29n7", "big blue", "239만 명", 480, "font-size:140px") + C("e29p7", "pill", "10대 그룹: 채용 올해만큼", 760))
pop("#e29l7", T("s07", 0.1)); pop("#e29n7", T("s07", 1.4), 0.4, "scale:2", "power4.out"); pop("#e29p7", T("s07", 3.2))
frag("s08", '<div class="duo" style="top:420px"><div class="bx red" id="e29a8" style="font-size:52px">💳 서민금융<br>207만 명</div>'
     '<div class="brk vsx"> </div><div class="bx blue" id="e29b8" style="font-size:52px">🏠 주거<br>251만 가구</div></div>')
pop("#e29a8", T("s08", 0.2)); pop("#e29b8", T("s08", 2.0))
frag("s09", cards("e29k9", [("🔨 낡은 집 48만 호 고치기", ""), ("🏘️ 전월세 주택 공급", "blue")], 440))
popcards("e29k9", 2, T("s09", 0.6), 2.2)
frag("s10", C("e29i10", "ico", "👥", 380, "font-size:200px") + C("e29n10", "big yel", "약 700만 명", 660, "font-size:110px") + C("e29p10", "pill", "중복 포함", 860))
pop("#e29i10", T("s10", 0.1), 0.4, "scale:0.3"); pop("#e29p10", T("s10", 0.6)); pop("#e29n10", T("s10", 1.8), 0.4, "scale:2", "power4.out")
frag("s11", C("e29l11", "tag blue", "🙂 찬성하는 쪽", 340) + C("e29i11", "ico", "☀️", 470, "font-size:200px") + C("e29p11", "pill blue", "성장의 온기를 서민에게", 760))
pop("#e29l11", T("s11", 0.1)); pop("#e29i11", T("s11", 0.6), 0.4, "scale:0.3"); pop("#e29p11", T("s11", 1.2))
frag("s12", C("e29l12", "tag red", "😟 반대 의견", 340) + C("e29i12", "ico", "🧱", 470, "font-size:200px") + C("e29p12", "pill red", "반도체에만 기댄 경제", 760))
pop("#e29l12", T("s12", 0.1)); pop("#e29i12", T("s12", 0.8), 0.4, "scale:0.3"); pop("#e29p12", T("s12", 1.6))
frag("s13", '<div class="report" id="e29rp"><div class="rh">한 줄 요약</div><div class="rl">📈 성장 3.9%</div><div class="rl red">🏠 주거 35조 최다</div></div>')
pop("#e29rp", T("s13", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s14", C("e29i14", "ico", "📅", 340, "font-size:240px") + '<div class="next" id="e29nx">다음 편 ▶ 1월 1일부터 바뀌는 것</div>')
pop("#e29i14", T("s14", 0.2), 0.5, "scale:0.3"); pop("#e29nx", T("s14", 1.2), 0.4, "x:300")
frag("s15", '<div class="cm" id="e29cm" style="top:520px">💬 일자리 · 금융 · 주거, 나는?</div>' + src("e29nb", "출처: 헤럴드경제·뉴시스·한국경제·서울경제·뉴스1·정책브리핑(12/22 2027 경제정책방향)"),
     end=TOTAL + 1)
pop("#e29cm", T("s15", 0.3)); pop("#e29nb", T("s15", 1.0))
hlpaths = ""
