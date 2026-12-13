KEY5 = ["놓치는 게", "하나", "카드 공제 한도", "350만 원", "400만 원", "275만 원", "300만 원", "둘", "예체능", "15%", "셋", "대학생", "900만 원", "넷", "주말부부", "1000만 원", "8세 이하", "마지막", "1월 중순", "2월 중순", "꼭 다시", "예금", "국세청"]
TICK_TEXT = "카드 공제 한도: 총급여 7천만 원 이하 자녀 1명 350만·2명+ 400만 · 초2 이하 예체능 학원비 교육비 공제 · 대학생 자녀 소득요건 폐지 · 주말부부 월세 각각 공제 · "
map_over = ""
pins = ""
# s01
frag("s01", C("e15i", "ico", "🧾", 420, "font-size:220px") + C("e15n", "big yel", "1월 연말정산", 700, "font-size:120px") + C("e15p", "pill red", "작년처럼 하면 놓친다", 900))
pop("#e15i", T("s01", 0.1), 0.5, "rotation:-20,scale:0.3"); pop("#e15n", T("s01", 0.6), 0.4, "y:80"); pop("#e15p", T("s01", 2.2))
# s02
frag("s02", C("e15l2", "tag yel", "① 카드 공제 한도 · 총급여 7천만 원 이하", 330) + bars("e15b2", [("자녀 1명", 350, "#4DA3FF", "350만"), ("2명 이상", 400, "#FFD23F", "400만")], 470, 420, 400))
pop("#e15l2", T("s02", 0.1)); growbars("e15b2", 2, T("s02", 4.0), 1.4)
# s03
frag("s03", C("e15l3", "tag", "총급여 7천만 원 초과", 330) + bars("e15b3", [("자녀 1명", 275, "#4DA3FF", "275만"), ("2명 이상", 300, "#FFD23F", "300만")], 470, 420, 400))
pop("#e15l3", T("s03", 0.1)); growbars("e15b3", 2, T("s03", 1.4), 1.2)
# s04
frag("s04", C("e15l4", "tag yel", "② 초등 2학년 이하 · 예체능", 340) + '<div class="icons" style="top:520px"><div class="ic" id="e15i1">🎹</div><div class="ic" id="e15i2">🎨</div><div class="ic" id="e15i3">🏊</div><div class="ic" id="e15i4">⚽</div></div>'
     + C("e15p4", "pill", "교육비 공제 대상", 800))
pop("#e15l4", T("s04", 0.1))
for k in range(4):
    pop(f"#e15i{k + 1}", T("s04", 2.0 + k * 0.3), 0.35, "y:80")
pop("#e15p4", T("s04", 5.0))
# s05
frag("s05", C("e15l5", "lab", "한 명당 1년", 360) + C("e15n5", "big yel", "300만 원까지", 480, "font-size:120px") + C("e15p5", "pill blue", "15% 돌려받음", 700))
pop("#e15n5", T("s05", 0.3), 0.4, "y:80"); pop("#e15p5", T("s05", 1.8), 0.4, "scale:2", "power4.out")
# s06
frag("s06", C("e15l6", "tag yel", "③ 대학생 자녀", 340) + cards("e15k6", [("❌ 자녀 소득 요건 폐지", "yel2"), ("🎓 900만 원까지 · 15%", "")], 500))
pop("#e15l6", T("s06", 0.1)); popcards("e15k6", 2, T("s06", 1.4), 2.4)
# s07
frag("s07", C("e15l7", "tag yel", "④ 무주택 주말부부 월세", 340) + '<div class="duo" style="top:520px"><div class="bx blue" id="e15a7">🙋‍♂️<small>각각 공제</small></div><div class="brk vsx">+</div><div class="bx blue" id="e15b7">🙋‍♀️<small>각각 공제</small></div></div>'
     + C("e15p7", "pill", "합쳐서 1년 1000만 원까지", 860))
pop("#e15l7", T("s07", 0.1)); pop("#e15a7", T("s07", 1.8), 0.4, "x:-300"); pop("#e15b7", T("s07", 2.2), 0.4, "x:300"); pop("#e15p7", T("s07", 4.6))
# s08
frag("s08", C("e15l8", "tag red", "줄어든 것 · 자녀 세액공제", 340) + C("e15i8", "ico", "👶", 500, "font-size:200px") + C("e15st8", "stampx", "8세 이하 제외", 760, "font-size:84px"))
pop("#e15l8", T("s08", 0.1)); pop("#e15i8", T("s08", 1.0), 0.4, "scale:0.3"); pop("#e15st8", T("s08", 2.4), 0.3, "scale:3", "power4.out")
# s09
frag("s09", C("e15i9", "ico", "💍", 360, "font-size:220px") + C("e15p9", "pill red", "결혼 세액공제 · 올해가 마지막", 700))
pop("#e15i9", T("s09", 0.1), 0.4, "scale:0.3"); pop("#e15p9", T("s09", 1.2))
# s10
frag("s10", cards("e15k10", [("📂 간소화 자료 · 1월 중순", ""), ("🏢 회사 제출 · 보통 2월 중순", "yel2")], 460))
popcards("e15k10", 2, T("s10", 0.3), 2.0)
# s11
frag("s11", '<div class="report" id="e15rp"><div class="rh">한 줄 요약</div><div class="rl">👨‍👧 자녀 있는 집</div><div class="rl red">🏠 주말부부</div><div class="rl">→ 꼭 다시 보기</div></div>')
pop("#e15rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
# s12
frag("s12", C("e15i12", "ico", "🏦", 340, "font-size:260px") + C("e15p12", "pill yel", "금리 ↑ = 예금엔 좋은 소식?", 720) + '<div class="next" id="e15nx">다음 편 ▶ 내 예금·적금</div>')
pop("#e15i12", T("s12", 0.2), 0.5, "scale:0.3"); pop("#e15p12", T("s12", 1.2)); pop("#e15nx", T("s12", 2.4), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">돌려받음</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">토해냄</div></div>'
     '<div class="cm" id="e15cm">💬 댓글로!</div>' + src("e15nb", "출처: 한국경제(11/13·12/2·12/11 연말정산 기사), 정책브리핑(2026년부터 달라지는 것) · 자세한 조건은 국세청 안내 확인"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e15cm", T("s13", 1.4)); pop("#e15nb", T("s13", 1.8))

hlpaths = ""
