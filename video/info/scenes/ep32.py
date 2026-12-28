KEY5 = ["12월 30일", "마지막 장", "1월 4일", "오전 10시", "마지막 주", "28일", "마지막 날", "대주주 양도세", "29일", "배당락일", "1.24%", "삼성전자", "놀라지 마세요", "정상", "봄", "5139", "2%", "17만 8700원", "113만 4000원", "쿠바 공습", "환율과 반도체", "월세 공제", "한 줄 요약", "새해 첫 뉴스", "성적표"]
TICK_TEXT = "2026 증시 일정: 12/28(월) 배당 기준 마지막 매수·대주주 회피 매도 시한 · 12/29(화) 배당락 · 12/30(수) 폐장 · 12/31 휴장 · 2027.1.4(월) 오전 10시 개장 · 코스피200 이론 배당락 약 1.24%(삼성전자 91%) · 12/28 코스피 5139.09 · "
map_over = ""
pins = ""
hlpaths = ""
frag("s01", C("l01", "tag", "12월 30일", 340) + C("n01", "big yel", "폐장", 480, "font-size:200px") + C("p01", "pill", "올해 마지막 장 끝", 800))
pop("#l01", T("s01", 0.1)); pop("#n01", T("s01", 0.8), 0.4, "scale:2", "power4.out"); pop("#p01", T("s01", 1.8))
frag("s02", '<div class="duo" style="top:400px"><div class="bx red" id="a02" style="font-size:56px">12/31<br>휴장</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="b02" style="font-size:56px">1/4(월)<br>첫 장</div></div>' + C("p02", "pill yel", "⏰ 오전 10시 개장 (1시간 늦게)", 760))
pop("#a02", T("s02", 0.2)); pop("#b02", T("s02", 1.6)); pop("#p02", T("s02", 3.6))
frag("s03", C("i03", "ico", "🗓️", 380, "font-size:220px") + C("p03", "pill", "올해 마지막 주 돈 일정", 700))
pop("#i03", T("s03", 0.1), 0.4, "scale:0.3"); pop("#p03", T("s03", 0.6))
frag("s04", C("l04", "tag blue", "28일 (월)", 340) + C("i04", "ico", "💰", 460, "font-size:200px") + C("p04", "pill blue", "배당 받으려면 마지막 날", 760))
pop("#l04", T("s04", 0.1)); pop("#i04", T("s04", 0.6), 0.4, "scale:0.3"); pop("#p04", T("s04", 1.6))
frag("s05", C("l05", "tag red", "28일 (월) · 큰손", 340) + C("i05", "ico", "🧾", 460, "font-size:200px") + C("p05", "pill red", "대주주 양도세 피할 마지막 날", 760))
pop("#l05", T("s05", 0.1)); pop("#i05", T("s05", 0.6), 0.4, "scale:0.3"); pop("#p05", T("s05", 1.6))
frag("s06", C("l06", "tag yel", "29일 (화)", 340) + C("n06", "big yel", "배당락", 480, "font-size:170px") + C("p06", "pill", "배당 권리만큼 지수 ↓", 780))
pop("#l06", T("s06", 0.1)); pop("#n06", T("s06", 0.8), 0.4, "scale:2", "power4.out"); pop("#p06", T("s06", 2.4))
frag("s07", C("l07", "tag", "코스피200 이론 배당락", 340) + C("n07", "big red", "약 1.24%", 480, "font-size:150px") + C("p07", "pill", "그중 90% 넘게 삼성전자", 780))
pop("#l07", T("s07", 0.1)); pop("#n07", T("s07", 1.2), 0.4, "scale:2", "power4.out"); pop("#p07", T("s07", 3.0))
frag("s08", C("i08", "ico", "😌", 380, "font-size:200px") + C("p08", "pill blue", "배당만큼 빠지는 건 정상", 680))
pop("#i08", T("s08", 0.1), 0.4, "scale:0.3"); pop("#p08", T("s08", 1.6))
frag("s09", cards("k09", [("🗳️ 3월 주주총회", ""), ("🌸 봄에 통장으로", "blue")], 440) + C("p09", "pill", "회사마다 다름", 760))
popcards("k09", 2, T("s09", 1.8), 1.4); pop("#p09", T("s09", 1.0))
frag("s10", C("l10", "tag", "28일 코스피", 340) + C("n10", "big", "5139", 480, "font-size:170px") + C("p10", "pill red", "▼ 2% 넘게 · 반도체 규제", 780))
pop("#l10", T("s10", 0.1)); pop("#n10", T("s10", 0.8), 0.4, "scale:2", "power4.out"); pop("#p10", T("s10", 2.6))
frag("s11", '<div class="duo" style="top:420px"><div class="bx blue" id="a11" style="font-size:50px">삼성전자<br>17만 8700원</div>'
     '<div class="brk vsx"> </div><div class="bx red" id="b11" style="font-size:50px">SK하이닉스<br>113만 4000원</div></div>')
pop("#a11", T("s11", 0.2)); pop("#b11", T("s11", 1.8))
frag("s12", C("i12", "ico", "💥", 360, "font-size:180px") + C("p12", "pill red", "그날 밤 미국 쿠바 공습", 620) + cards("k12", [("💱 환율", ""), ("💾 반도체", "")], 760))
pop("#i12", T("s12", 0.1), 0.4, "scale:0.3"); pop("#p12", T("s12", 0.6)); popcards("k12", 2, T("s12", 3.0), 0.6)
frag("s13", C("i13", "ico", "📌", 380, "font-size:200px") + C("p13", "pill yel", "1/1부터 월세 공제·부양가족 → 30편", 680))
pop("#i13", T("s13", 0.1), 0.4, "scale:0.3"); pop("#p13", T("s13", 0.8))
frag("s14", '<div class="report" id="rp14"><div class="rh">한 줄 요약</div><div class="rl">😌 배당락은 정상</div><div class="rl red">⏰ 1/4 10시</div></div>')
pop("#rp14", T("s14", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s15", C("i15", "ico", "🎍", 340, "font-size:240px") + '<div class="next" id="nx15">다음 편 ▶ 새해 첫 뉴스</div>')
pop("#i15", T("s15", 0.2), 0.5, "scale:0.3"); pop("#nx15", T("s15", 1.0), 0.4, "x:300")
frag("s16", '<div class="cm" id="cm16" style="top:520px">💬 올해 내 주식 성적표는?</div>' + src("nb16", "출처: 한국경제·뉴스클레임·마켓잉크·네이트뉴스(연말 증시 일정·배당락), 이비엔·SBS Biz(12/28 마감) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#cm16", T("s16", 0.3)); pop("#nb16", T("s16", 1.0))
