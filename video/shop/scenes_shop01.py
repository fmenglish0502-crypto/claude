KEY5 = ["8만 원", "56개", "국물", "빨아들여요", "고장", "봉투값", "4만 원대", "귀찮아서", "세 가지", "반쯤 얼린", "물받이", "진공 용기", "돈 버는", "댓글"]
TICK_TEXT = "블로그 후기 56개 분석(12/19) · 1위 국물·물기 음식 실패·고장 · 2위 꺼내기·세척 귀찮음 · 3위 전용 봉투값 · 그다음 고장·AS, 소음, 진공 풀림 · "
map_over = ""
pins = ""
# s01 훅
frag("s01", C("v1i", "ico", "✋", 360, "font-size:240px") + C("v1n", "big red", "-8만 원", 690, "font-size:160px") + C("v1p", "pill yel", "진공포장기 사기 전에!", 940))
pop("#v1i", T("s01", 0.05), 0.4, "rotation:-25,scale:0.3"); pop("#v1n", T("s01", 2.2), 0.4, "scale:2", "power4.out"); pop("#v1p", T("s01", 0.9))
# s02
frag("s02", C("v1l2", "tag blue", "📝 블로그 후기", 340) + C("v1n2", "big yel", "56개", 480, "font-size:190px") + C("v1p2", "pill", "제일 많이 나온 불만은?", 800))
pop("#v1l2", T("s02", 0.1)); pop("#v1n2", T("s02", 0.6), 0.4, "scale:2", "power4.out"); pop("#v1p2", T("s02", 2.0))
# s03
frag("s03", C("v1l3", "tag red", "불만 1위", 340) + C("v1i3", "ico", "🍲", 470, "font-size:240px") + C("v1p3", "pill red", "국물 음식", 790)
     + '<div class="row" id="v1r3" style="top:950px"><div class="card" id="v1c30">국</div><div class="card" id="v1c31">찌개</div><div class="card" id="v1c32">양념고기</div></div>')
pop("#v1l3", T("s03", 0.05)); pop("#v1i3", T("s03", 0.2), 0.4, "scale:0.3"); pop("#v1p3", T("s03", 0.5)); popcards("v1c3", 3, T("s03", 1.1), 0.35, "y:80")
# s04
frag("s04", C("v1l4", "tag yel", "봉투식 진공포장기", 340) + C("v1i4", "ico", "🌀", 480, "font-size:230px") + C("v1p4", "pill", "국물까지 쭈욱 💧", 800))
pop("#v1l4", T("s04", 0.05)); pop("#v1i4", T("s04", 0.3), 0.6, "rotation:-360,scale:0.3"); pop("#v1p4", T("s04", 1.4))
# s05
frag("s05", C("v1i5", "ico", "💧➡️⚙️", 360, "font-size:150px") + '<div class="stampx ctr" id="v1s5" style="top:580px">고장!</div>' + C("v1p5", "pill red", "수리비 8만 원 (후기)", 900))
pop("#v1i5", T("s05", 0.05)); pop("#v1s5", T("s05", 1.3), 0.35, "scale:3", "power4.out"); pop("#v1p5", T("s05", 2.3))
# s06
frag("s06", C("v1l6", "tag red", "불만 2위 · 봉투값", 340) + '<div class="duo" style="top:500px"><div class="bx blue" id="v1a6"><div>본체<br><small>4만 원대</small></div></div>'
     '<div class="brk vsx">+</div><div class="bx red" id="v1b6"><div>봉투<br><small>계속 💸</small></div></div></div>')
pop("#v1l6", T("s06", 0.05)); pop("#v1a6", T("s06", 1.2)); pop("#v1b6", T("s06", 2.6), 0.4, "y:-80")
# s07
frag("s07", C("v1l7", "tag red", "불만 3위", 340) + C("v1i7", "ico", "🗄️", 480, "font-size:230px") + C("v1p7", "pill", "귀찮아서 서랍 속으로", 800))
pop("#v1l7", T("s07", 0.05)); pop("#v1i7", T("s07", 0.3), 0.4, "y:200"); pop("#v1p7", T("s07", 1.4))
# s08
frag("s08", C("v1n8", "big yel", "해결법 3", 480, "font-size:170px") + C("v1p8", "pill yel", "실패 없는 방법", 780))
pop("#v1n8", T("s08", 0.05), 0.4, "scale:2", "power4.out"); pop("#v1p8", T("s08", 0.8))
# s09
frag("s09", C("v1l9", "tag blue", "① 국물은", 340) + C("v1i9", "ico", "🧊", 480, "font-size:230px") + C("v1p9", "pill blue", "반쯤 얼린 뒤 포장", 800))
pop("#v1l9", T("s09", 0.05)); pop("#v1i9", T("s09", 0.5), 0.4, "scale:0.3"); pop("#v1p9", T("s09", 1.0))
# s10
frag("s10", C("v1l10", "tag blue", "② 살 때 확인", 340) + C("v1i10", "ico", "🔍", 480, "font-size:230px") + C("v1p10", "pill blue", "물받이 있는 모델", 800))
pop("#v1l10", T("s10", 0.05)); pop("#v1i10", T("s10", 0.3), 0.4, "x:-300"); pop("#v1p10", T("s10", 0.9))
# s11
frag("s11", C("v1l11", "tag blue", "③ 국물 반찬은", 340) + C("v1i11", "ico", "🫙", 480, "font-size:230px") + C("v1p11", "pill blue", "진공 용기 + 펌프", 790)
     + C("v1q11", "pill yel", "봉투값 0원", 920))
pop("#v1l11", T("s11", 0.05)); pop("#v1i11", T("s11", 1.0), 0.4, "scale:0.3"); pop("#v1p11", T("s11", 1.4)); pop("#v1q11", T("s11", 3.4), 0.4, "scale:2", "power4.out")
# s12
frag("s12", C("v1i12", "ico", "🥬➡️💰", 420, "font-size:170px") + C("v1p12", "pill yel", "안 버리면 = 돈 버는 것", 760))
pop("#v1i12", T("s12", 0.05), 0.4, "scale:0.3"); pop("#v1p12", T("s12", 0.5))
# s13
frag("s13", C("v1i13", "ico", "❄️", 380, "font-size:230px") + '<div class="cm" id="v1cm" style="top:720px">💬 내 냉동실 1위는?</div>'
     + src("v1nb", "출처: 네이버 블로그 진공포장기 후기 56개 분석(2026-12-19) · 특정 상품 광고 아님"), end=TOTAL + 1)
pop("#v1i13", T("s13", 0.1), 0.4, "scale:0.3"); pop("#v1cm", T("s13", 0.6)); pop("#v1nb", T("s13", 1.2))

hlpaths = ""
