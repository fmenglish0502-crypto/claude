KEY5 = ["1000만 원어치", "국민역량계좌", "12월 22일", "현금이 아닙니다", "수강료", "국민내일배움카드", "평생교육이용권", "취약계층", "500만 크레딧", "300만", "500만 원", "공무원", "대기업", "내년 상반기", "그대로", "AI 시대", "반대 의견", "한 줄 요약", "50조 원"]
TICK_TEXT = "12/22 2027 경제정책방향 · 국민역량계좌(검토안): 내일배움카드+평생교육이용권 통합 · 취약계층 5년 최대 1000만(직무 750+기본 250) · 일반 5년 500만 검토 · 공무원·일부 대기업·고소득 자영업 제외 · 2027 상반기 확정 · "
map_over = ""
pins = ""
frag("s01", C("e28l", "tag yel", "5년마다 · 최대", 340) + C("e28n", "big yel", "1000만", 480, "font-size:180px") + C("e28p", "pill", "정부 새 계좌", 780))
pop("#e28l", T("s01", 0.1)); pop("#e28n", T("s01", 0.9), 0.4, "scale:2", "power4.out"); pop("#e28p", T("s01", 2.2))
frag("s02", C("e28n2", "big", "국민역량계좌", 480, "font-size:120px") + C("e28p2", "pill", "12/22 내년 경제정책", 740))
pop("#e28n2", T("s02", 0.3), 0.4, "scale:2", "power4.out"); pop("#e28p2", T("s02", 1.6))
frag("s03", C("e28i3", "ico", "💵", 360, "font-size:180px") + C("e28x3", "big red", "✕", 380, "font-size:200px;color:#ff5a5a") + C("e28p3", "pill blue", "🎓 교육·훈련 수강료 크레딧", 700))
pop("#e28i3", T("s03", 0.1), 0.4, "scale:0.3"); pop("#e28x3", T("s03", 1.0), 0.3, "scale:3"); pop("#e28p3", T("s03", 2.2))
frag("s04", '<div class="duo" style="top:420px"><div class="bx blue" id="e28a4" style="font-size:50px">내일배움<br>카드</div>'
     '<div class="brk vsx">+</div><div class="bx blue" id="e28b4" style="font-size:50px">평생교육<br>이용권</div></div>' + C("e28p4", "pill yel", "= 하나의 계좌로", 760))
pop("#e28a4", T("s04", 0.3)); pop("#e28b4", T("s04", 1.4)); pop("#e28p4", T("s04", 2.8))
frag("s05", C("e28l5", "tag red", "1000만 = 취약계층 기준", 340) + cards("e28k5", [("기초생활수급자 · 차상위", ""), ("장애인 등", "")], 480))
pop("#e28l5", T("s05", 0.1)); popcards("e28k5", 2, T("s05", 2.0), 1.6)
frag("s06", C("e28l6", "tag blue", "일반 국민 (검토)", 340) + C("e28n6", "big blue", "500만", 480, "font-size:170px") + C("e28p6", "pill", "5년 기준", 760))
pop("#e28l6", T("s06", 0.1)); pop("#e28n6", T("s06", 0.9), 0.4, "scale:2", "power4.out"); pop("#e28p6", T("s06", 1.6))
frag("s07", bars("e28b7", [("지금 카드", 500, "#8899aa", "300~500만"), ("일반(검토)", 500, "#4aa3ff", "500만"), ("취약계층", 1000, "#ffd23f", "1000만")], 420, 400))
growbars("e28b7", 3, T("s07", 0.3), 1.6)
frag("s08", C("e28l8", "tag red", "대상 제외", 340) + cards("e28k8", [("👔 공무원", ""), ("🏢 일부 대기업 직원", ""), ("💰 고소득 자영업자", "")], 470))
pop("#e28l8", T("s08", 0.1)); popcards("e28k8", 3, T("s08", 1.0), 1.0)
frag("s09", C("e28i9", "ico", "📅", 360, "font-size:200px") + C("e28n9", "big yel", "내년 상반기 확정", 640, "font-size:90px") + C("e28p9", "pill red", "1월 1일 바로 ✕", 820))
pop("#e28i9", T("s09", 0.1), 0.4, "scale:0.3"); pop("#e28n9", T("s09", 1.4)); pop("#e28p9", T("s09", 3.6))
frag("s10", C("e28i10", "ico", "💳", 380, "font-size:200px") + C("e28p10", "pill blue", "그 전엔 지금 카드 그대로", 680))
pop("#e28i10", T("s10", 0.1), 0.4, "scale:0.3"); pop("#e28p10", T("s10", 0.8))
frag("s11", C("e28l11", "tag blue", "🙂 찬성하는 쪽", 340) + C("e28i11", "ico", "🤖", 470, "font-size:200px") + C("e28p11", "pill blue", "AI 시대, 누구나 다시 배울 기회", 760))
pop("#e28l11", T("s11", 0.1)); pop("#e28i11", T("s11", 0.8), 0.4, "scale:0.3"); pop("#e28p11", T("s11", 1.6))
frag("s12", C("e28l12", "tag red", "😟 반대 의견", 340) + cards("e28k12", [("💸 나랏돈이 많이 든다", "red"), ("❓ 실제 취업으로 이어질까", "red")], 480))
pop("#e28l12", T("s12", 0.1)); popcards("e28k12", 2, T("s12", 1.0), 2.0)
frag("s13", '<div class="report" id="e28rp"><div class="rh">한 줄 요약</div><div class="rl red">취약계층 1000만</div><div class="rl">일반 500만</div><div class="rl">🎓 교육비 전용</div></div>')
pop("#e28rp", T("s13", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s14", C("e28i14", "ico", "📊", 340, "font-size:240px") + '<div class="next" id="e28nx">다음 편 ▶ 50조 원 어디로?</div>')
pop("#e28i14", T("s14", 0.2), 0.5, "scale:0.3"); pop("#e28nx", T("s14", 1.2), 0.4, "x:300")
frag("s15", '<div class="cm" id="e28cm" style="top:520px">💬 크레딧 받으면 뭘 배울래요?</div>' + src("e28nb", "출처: 한국경제·뉴스1·서플·국제뉴스·위키트리(12/22 2027 경제정책방향 국민역량계좌) · 금액·대상은 2027 상반기 확정"),
     end=TOTAL + 1)
pop("#e28cm", T("s15", 0.3)); pop("#e28nb", T("s15", 1.0))
hlpaths = ""
