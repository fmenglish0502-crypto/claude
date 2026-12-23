KEY5 = ["1월 1일", "세금", "12월 22일", "새 세법", "월세 세액공제", "1000만 원", "1400만 원", "부양가족", "100만 원", "300만 원", "500만", "750만 원", "군 복무 크레딧", "12개월", "전부", "2009년생", "한 달 치", "6.7%", "음주운전", "징역 3년", "확정이 아닙니다", "한 줄 요약"]
TICK_TEXT = "2026 세제개편 12/2 국회 통과·12/22 공포, 대부분 2027.1.1 시행 · 월세 세액공제 한도 1000만→1400만 · 부양가족 소득 100만→300만(총급여 500만→750만) · 군 복무 크레딧 12개월 상한 폐지 · 2009년생 첫 연금 보험료 1개월 지원 · 기준중위소득 +6.7% · "
map_over = ""
pins = ""
frag("s01", C("e30l", "tag yel", "2027", 340) + C("e30n", "big yel", "1월 1일", 480, "font-size:170px") + C("e30p", "pill red", "놓치면 세금 더 낸다", 780))
pop("#e30l", T("s01", 0.1)); pop("#e30n", T("s01", 0.4), 0.4, "scale:2", "power4.out"); pop("#e30p", T("s01", 1.8))
frag("s02", C("e30i2", "ico", "📜", 380, "font-size:200px") + C("e30p2", "pill", "12/22 새 세법 공포", 680))
pop("#e30i2", T("s02", 0.1), 0.4, "scale:0.3"); pop("#e30p2", T("s02", 0.8))
frag("s03", C("e30l3", "tag", "① 월세 세액공제 한도", 340) + '<div class="duo" style="top:500px"><div class="bx red" id="e30a3" style="font-size:76px">1000만</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="e30b3" style="font-size:76px">1400만</div></div>')
pop("#e30l3", T("s03", 0.1)); pop("#e30a3", T("s03", 1.6)); pop("#e30b3", T("s03", 3.2), 0.4, "y:-80")
frag("s04", C("e30l4", "tag", "② 부양가족 기준", 340) + C("e30i4", "ico", "👵👴", 480, "font-size:180px"))
pop("#e30l4", T("s04", 0.1)); pop("#e30i4", T("s04", 0.8), 0.4, "scale:0.3")
frag("s05", '<div class="duo" style="top:380px"><div class="bx red" id="e30a5" style="font-size:52px">소득<br>100만</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="e30b5" style="font-size:52px">소득<br>300만</div></div>'
     '<div class="duo" style="top:680px"><div class="bx red" id="e30c5" style="font-size:52px">총급여<br>500만</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="e30d5" style="font-size:52px">총급여<br>750만</div></div>')
pop("#e30a5", T("s05", 0.2)); pop("#e30b5", T("s05", 1.6)); pop("#e30c5", T("s05", 3.2)); pop("#e30d5", T("s05", 4.6))
frag("s06", C("e30i6", "ico", "✅", 380, "font-size:200px") + C("e30p6", "pill blue", "부모님 공제, 이제 될 수도", 680))
pop("#e30i6", T("s06", 0.1), 0.4, "scale:0.3"); pop("#e30p6", T("s06", 0.8))
frag("s07", C("e30l7", "tag", "③ 군 복무 크레딧", 340) + '<div class="duo" style="top:500px"><div class="bx red" id="e30a7" style="font-size:66px">12개월</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="e30b7" style="font-size:66px">전부</div></div>' + C("e30p7", "pill", "국민연금 가입 기간 인정", 800))
pop("#e30l7", T("s07", 0.1)); pop("#e30a7", T("s07", 1.4)); pop("#e30b7", T("s07", 3.4), 0.4, "y:-80"); pop("#e30p7", T("s07", 4.4))
frag("s08", C("e30l8", "tag", "④ 2009년생", 340) + C("e30i8", "ico", "🎂", 470, "font-size:200px") + C("e30p8", "pill blue", "첫 연금 보험료 한 달 치 지원", 760))
pop("#e30l8", T("s08", 0.1)); pop("#e30i8", T("s08", 0.8), 0.4, "scale:0.3"); pop("#e30p8", T("s08", 2.2))
frag("s09", C("e30l9", "tag", "⑤ 기준중위소득", 340) + C("e30n9", "big yel", "+6.7%", 480, "font-size:170px") + C("e30p9", "pill", "생계·의료·주거급여 기준 ↑", 780))
pop("#e30l9", T("s09", 0.1)); pop("#e30n9", T("s09", 1.0), 0.4, "scale:2", "power4.out"); pop("#e30p9", T("s09", 2.6))
frag("s10", C("e30l10", "tag red", "🚗 운전자라면", 340) + C("e30i10", "ico", "🍺", 470, "font-size:200px") + C("e30p10", "pill red", "음주운전 부추겨도 최대 징역 3년", 760))
pop("#e30l10", T("s10", 0.1)); pop("#e30i10", T("s10", 0.8), 0.4, "scale:0.3"); pop("#e30p10", T("s10", 2.0))
frag("s11", C("e30i11", "ico", "⚠️", 380, "font-size:200px") + C("e30p11", "pill", "혼인지원금 등은 아직 추진 중", 680))
pop("#e30i11", T("s11", 0.1), 0.4, "scale:0.3"); pop("#e30p11", T("s11", 0.8))
frag("s12", '<div class="report" id="e30rp"><div class="rh">한 줄 요약</div><div class="rl red">🏠 월세 1400</div><div class="rl">👵 부양가족 300</div><div class="rl">🎖️ 군 복무 전부</div></div>')
pop("#e30rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s13", C("e30i13", "ico", "🎍", 340, "font-size:240px") + '<div class="next" id="e30nx">다음 편 ▶ 새해 첫 뉴스</div>')
pop("#e30i13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#e30nx", T("s13", 1.0), 0.4, "x:300")
frag("s14", '<div class="cm" id="e30cm" style="top:520px">💬 나한테 해당되는 건 몇 개?</div>' + src("e30nb", "출처: 수호택스·위키트리·브레이크뉴스·열린정책뉴스(2027 달라지는 제도, 12/22 세법 공포) · 정확한 대상은 국세청·국민연금공단 확인"),
     end=TOTAL + 1)
pop("#e30cm", T("s14", 0.3)); pop("#e30nb", T("s14", 1.0))
hlpaths = ""
