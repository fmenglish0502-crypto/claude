KEY5 = ["스시자로", "28만", "35만", "1만 엔", "8만 원", "25%", "3개월분", "대마도", "3일", "후쿠오카", "전문의약품", "식약처", "1000만 원", "부작용", "비만 치료제"]
TICK_TEXT = "마운자로 한국 1개월 28만~35만 원 · 일본 약 1만 엔 · 해외 처방 최대 3개월분 반입 · 일본 후생노동성 실태 조사 · 대마도행 택배 중단 보도 · "
BU, HI, IZ, FU, NA = P["BUSAN"], P["HITA"], P["IZU"], P["FUK"], P["NAGA"]
MC = (1735, 1030)
ship = arrow("sh1", BU[0] + 8, BU[1] + 8, HI[0] - 6, HI[1] - 6, "#FFD23F", -10, 3)
fuk = arrow("sh2", HI[0] + 10, HI[1] + 12, FU[0] - 10, FU[1] - 8, "#FF4D5E", -30, 3)


def pin(i, p, name, col="#fff"):
    return (f'<g transform="translate({p[0]},{p[1]})"><g id="{i}"><circle r="4.5" fill="{col}"/>'
            f'<text y="-9" text-anchor="middle" class="mlab k">{name}</text></g></g>')


map_over = ship + fuk + f'<text id="boat" class="mlab k" x="{(BU[0] + HI[0]) / 2 + 14}" y="{(BU[1] + HI[1]) / 2 - 4}">🚢</text>' \
    + f'<text id="xts" x="{HI[0]}" y="{HI[1] + 40}" text-anchor="middle" class="xm" style="font-size:44px">✕</text>'
pins = (pin("pBU", BU, "부산") + pin("pHI", HI, "대마도", "#FFD23F") + pin("pFU", FU, "후쿠오카") + pin("pNA", NA, "나가사키"))

# s01 : 지도 · 배
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.3}},{T("s01") - 0.1:.3f});')
cam(T("s01"), MC[0], MC[1], 1.6, 0.05)
cam(T("s01", 0.2), BU[0] + 40, BU[1] + 60, 3.0, 2.2, "power2.out")
J.append(f'tl.set("#xts,#sh2,#pFU,#pNA",{{opacity:0}},0);tl.set("#boat",{{opacity:0}},0);')
pop("#pBU", T("s01", 0.3)); pop("#pHI", T("s01", 0.5)); draw("#sh1", T("s01", 0.8), 1.4)
J.append(f'tl.to("#boat",{{opacity:1,duration:0.3}},{T("s01", 1.2):.3f});')
frag("s01", C("t01", "tag yel", "💉 이름하여 '스시자로'", 1020))
pop("#t01", T("s01", 2.4), 0.35, "scale:2", "power4.out")
mapoff("s01")
# s02
frag("s02", C("i02", "ico", "💉", 380) + C("l02", "pill", "마운자로 · 비만 치료제", 720))
pop("#i02", T("s02", 0.2), 0.5, "rotation:-20,scale:0.4"); pop("#l02", T("s02", 0.8))
# s03~s04 : 가격 막대
frag("s03", C("l03", "lab top", "가장 낮은 용량 · 한 달 치", 300) + bars("bp3", [("🇰🇷 한국", 35, "#FF4D5E", "28만~35만 원")], 420, 460, 35))
growbars("bp3", 1, T("s03", 0.4))
frag("s04", C("l04", "lab top", "가장 낮은 용량 · 한 달 치", 300) + bars("bp4", [("🇰🇷 한국", 35, "#FF4D5E", "28만~35만"), ("🇯🇵 일본", 8, "#4DA3FF", "약 8만 원")], 420, 460, 35)
     + C("p04", "pill yel", "약 1만 엔", 1000))
J.append(f'tl.set("#bp4b0",{{scaleY:1}},{T("s04") - 0.05:.3f});')
growbars("bp4", 0, 0); J.append(f'tl.fromTo("#bp4b1",{{scaleY:0}},{{scaleY:1,duration:0.6}},{T("s04", 0.6):.3f});')
pop("#p04", T("s04", 1.4))
# s05
frag("s05", C("t051", "tag blue", "🇯🇵 8월 약값 -25%", 360) + C("t052", "tag yel", "¥ 엔화까지 쌈", 480) + C("p05", "pill red", "→ 가격 차이 커짐", 760))
pop("#t051", T("s05", 0.3)); pop("#t052", T("s05", 1.8)); pop("#p05", T("s05", 3.2))
# s06
frag("s06", '<div class="paper" id="pp06" style="top:400px"><div class="ph">11월 12일부터 · 한국</div>'
     '<div class="pt">해외 정식 처방 약<br><b style="color:#d4002a">최대 3개월분</b> 들고 입국 OK</div></div>')
pop("#pp06", T("s06", 0.3), 0.5, "rotation:-8,scale:0.6")
# s07~s08 : 대마도
mapon("s07", BU[0] + 40, BU[1] + 60, 3.0)
J.append(f'tl.to("#hlKR",{{fillOpacity:1,fill:"#2F7BFF",duration:0.5}},{T("s07"):.3f});')
frag("s07", C("t07", "tag yel", "부산 ↔ 대마도 · 배로 가까움", 300))
pop("#t07", T("s07", 0.3))
mapoff("s07")
frag("s08", cards("k8", [("📱 일본 비대면 진료", ""), ("📦 대마도 택배소로 배송", ""), ("🙋 섬에서 받아 귀국", "yel2")], 380))
popcards("k8", 3, T("s08", 0.4), 1.4)
# s09~s10 : 일본 정부 조사
mapon("s09", MC[0], MC[1] + 40, 2.2)
J.append(f'tl.set("#pNA",{{opacity:1}},{T("s09"):.3f});')
pop("#pNA", T("s09", 0.4))
J.append(f'tl.to("#hlJP",{{fill:"#FF4D5E",fillOpacity:0.45,duration:0.6}},{T("s09", 0.4):.3f});')
frag("s09", C("t09", "tag red", "12월 3일 · 일본 정부 실태 조사", 300) + C("l09", "lab", "택배 회사 · 나가사키현 대상", 1050, "color:#fff"))
pop("#t09", T("s09", 0.3)); pop("#l09", T("s09", 2.4))
mapoff("s09")
frag("s10", C("i10", "ico", "🇯🇵", 340) + '<div class="quote" id="q10" style="top:640px">"외국인 여행객에게<br><b>너무 긴 처방은 부적절</b>"</div>')
pop("#i10", T("s10", 0.2)); pop("#q10", T("s10", 0.8), 0.4, "y:60")
# s11 : 택배 중단 → 후쿠오카
mapon("s11", MC[0] + 20, MC[1], 2.2)
J.append(f'tl.set("#hlJP",{{fill:"#1a2342",fillOpacity:1}},{T("s11") - 0.1:.3f});')
J.append(f'tl.to("#xts",{{opacity:1,duration:0.2}},{T("s11", 0.6):.3f});tl.set("#pFU",{{opacity:1}},{T("s11", 2.4):.3f});')
pop("#pFU", T("s11", 2.4)); draw("#sh2", T("s11", 2.6), 1.0)
frag("s11", C("t11", "tag red", "대마도행 택배 접수 중단 (보도)", 300) + C("p11", "pill yel", "→ 이번엔 후쿠오카로", 1020))
pop("#t11", T("s11", 0.3)); pop("#p11", T("s11", 3.0))
mapoff("s11")
# s12~s13 : 주의
frag("s12", C("st12", "stampx", "⚠️ 전문의약품", 420) + C("p12", "pill", "의사와 상담하고 써야 합니다", 760))
pop("#st12", T("s12", 0.4), 0.3, "scale:3", "power4.out"); pop("#p12", T("s12", 1.8))
frag("s13", '<div class="chk" id="ck1" style="top:420px">✔ 부작용이 있을 수 있음</div><div class="chk" id="ck2" style="top:540px">✔ 반입엔 정식 처방 필요</div>'
     '<div class="chk" id="ck3" style="top:660px">✔ 식약처 · 관세청 안내 확인</div>')
for k in range(3):
    pop(f"#ck{k + 1}", T("s13", 0.3 + k * 1.6), 0.35, "x:-200")
# s14
frag("s14", '<div class="report" id="rp14"><div class="rh">한 줄 요약</div><div class="rl">💸 약값 차이</div><div class="rl red">🚪 문 닫히는 중</div></div>')
pop("#rp14", T("s14", 0.2), 0.5, "rotation:-12,scale:0.5")
# s15
frag("s15", '<div class="calbig" id="cb15" style="top:340px"><div class="ch">2027</div><div class="cq" style="font-size:200px;line-height:320px">💰</div></div>'
     + C("p15", "pill yel", "아이 태어나면 1000만 원?", 880) + '<div class="next" id="nx15">다음 편 ▶ 내년에 달라지는 내 돈</div>')
pop("#cb15", T("s15", 0.2), 0.5, "rotation:-10,scale:0.5"); pop("#p15", T("s15", 1.6)); pop("#nx15", T("s15", 3.0), 0.4, "x:300")
# s16
frag("s16", '<div class="vs"><div class="btn blue" id="bt1">합리적 선택</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">위험하다</div></div>'
     '<div class="cm" id="cm16">💬 댓글로!</div>' + src("nb16", "출처: 파이낸셜뉴스·부산일보(일본 정부 조사), 세계일보(가격·택배 중단), ㅍㅍㅅㅅ(가격 비교), 뉴스 종합(3개월분 반입 허용) · 의약품은 의사와 상담하세요"),
     end=TOTAL + 1)
pop("#bt1", T("s16", 0.3)); pop("#bt2", T("s16", 0.7)); pop("#cm16", T("s16", 1.4)); pop("#nb16", T("s16", 1.8))

hlpaths = "".join(f'<path id="hl{k}" d="{MAP["hl"][k]}" fill="{c}" fill-opacity="{o}" stroke="{s}" stroke-width="1"/>'
                  for k, c, o, s in (("KR", "#1a2342", 1, "#4DA3FF"), ("JP", "#1a2342", 1, "#FF7A45")))
