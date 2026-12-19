KEY5 = ["1500조 원", "12월 2일", "1509조 5천억 원", "100조 원", "825조 원", "슈퍼 예산", "1734조 원", "2900만 원", "다음 세대", "이자", "국채 금리", "대출 이자", "반대 의견", "내려갑니다", "51.6%", "48%", "50% 아래", "한 줄 요약", "1500조"]
TICK_TEXT = "2027 예산 국회 통과(12/2) · 국가채무 1509.5조 첫 1500조 돌파 · 총지출 825조 · 2030년 1734.1조 전망 · GDP 대비 51.6% → 48.0% · 1인당 약 2900만 원(인구 약 5170만 명) · "
map_over = ""
pins = ""
frag("s01", C("e25l", "tag red", "내년 · 처음으로", 340) + C("e25n", "big red", "1500조", 480, "font-size:180px") + C("e25p", "pill", "나랏빚", 780))
pop("#e25l", T("s01", 0.1)); pop("#e25n", T("s01", 1.0), 0.4, "scale:2", "power4.out"); pop("#e25p", T("s01", 0.5))
frag("s02", C("e25l2", "tag", "12/2 국회 통과 · 내년 예산", 340) + C("e25n2", "big red", "1509.5조", 500, "font-size:140px"))
pop("#e25l2", T("s02", 0.1)); pop("#e25n2", T("s02", 2.8), 0.4, "scale:2", "power4.out")
frag("s03", C("e25n3", "big red", "+약 100조", 480, "font-size:150px") + C("e25p3", "pill", "올해 예산 대비", 760))
pop("#e25p3", T("s03", 0.2)); pop("#e25n3", T("s03", 1.0), 0.4, "scale:2", "power4.out")
frag("s04", C("e25l4", "tag yel", "역대 최대", 340) + C("e25n4", "big yel", "825조", 500, "font-size:160px") + C("e25p4", "pill yel", "슈퍼 예산", 780))
pop("#e25l4", T("s04", 0.1)); pop("#e25n4", T("s04", 1.2), 0.4, "scale:2", "power4.out"); pop("#e25p4", T("s04", 2.4))
frag("s05", bars("e25b5", [("내년", 1509.5, "#ffd23f", "1509조"), ("2030년", 1734.1, "#ff5a5a", "1734조")], 420, 400))
growbars("e25b5", 2, T("s05", 0.4), 1.8)
frag("s06", C("e25i6", "ico", "🧍", 380, "font-size:200px") + C("e25n6", "big yel", "약 2900만 원", 660, "font-size:110px") + C("e25p6", "pill", "국민 한 사람당", 880))
pop("#e25i6", T("s06", 0.1), 0.4, "scale:0.3"); pop("#e25p6", T("s06", 0.6)); pop("#e25n6", T("s06", 1.8), 0.4, "scale:2", "power4.out")
frag("s07", C("e25l7", "tag red", "😟 걱정하는 쪽", 340) + cards("e25k7", [("👶 다음 세대가 갚는다", "red"), ("💸 이자도 매년 ↑", "")], 480))
pop("#e25l7", T("s07", 0.1)); popcards("e25k7", 2, T("s07", 1.4), 2.0)
frag("s08", cards("e25k8", [("🏛️ 나랏빚 ↑", ""), ("📈 국채 금리 ↑", ""), ("🏠 내 대출 이자 ↑", "red")], 400))
popcards("e25k8", 3, T("s08", 0.2), 1.2)
frag("s09", C("e25l9", "tag blue", "🙂 반대 의견", 340) + C("e25i9", "ico", "📉", 470, "font-size:200px") + C("e25p9", "pill blue", "빚 '비율'은 내려간다", 760))
pop("#e25l9", T("s09", 0.1)); pop("#e25i9", T("s09", 0.8), 0.4, "scale:0.3"); pop("#e25p9", T("s09", 2.0))
frag("s10", C("e25l10", "tag", "GDP 대비 나랏빚", 340) + '<div class="duo" style="top:500px"><div class="bx red" id="e25a10" style="font-size:80px">51.6%</div>'
     '<div class="brk vsx">→</div><div class="bx blue" id="e25b10" style="font-size:80px">48%</div></div>' + C("e25p10", "pill blue", "반도체 세금 덕분", 800))
pop("#e25l10", T("s10", 0.1)); pop("#e25a10", T("s10", 0.4)); pop("#e25b10", T("s10", 1.6), 0.4, "y:-80"); pop("#e25p10", T("s10", 3.0))
frag("s11", '<div class="report" id="e25rp"><div class="rh">한 줄 요약</div><div class="rl red">💰 금액 1500조</div><div class="rl">📊 비율 48%</div></div>')
pop("#e25rp", T("s11", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s12", C("e25i12", "ico", "📰", 340, "font-size:240px") + '<div class="next" id="e25nx">다음 편 ▶ 가장 뜨거운 뉴스</div>')
pop("#e25i12", T("s12", 0.2), 0.5, "scale:0.3"); pop("#e25nx", T("s12", 1.2), 0.4, "x:300")
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">지금 쓰자</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">줄이자</div></div>'
     '<div class="cm" id="e25cm">💬 나랏빚, 당신은?</div>' + src("e25nb", "출처: 이슈온·네이트뉴스(12/2~3 국회 통과 예산), 한국경제(9/1 2027 예산안·2030 전망), 자유기업원(채무 잔액 증가 분석) · 1인당은 인구 약 5170만 명으로 계산"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e25cm", T("s13", 1.2)); pop("#e25nb", T("s13", 1.6))
hlpaths = ""
