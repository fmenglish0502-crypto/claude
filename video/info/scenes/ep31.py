KEY5 = ["쿠바", "폭격", "12월 28일", "아바나", "조선소", "드론", "미사일", "확인되지 않았습니다", "170킬로미터", "1단계", "훨씬 더 세게", "불법", "지지", "1달러", "90달러", "4%", "1340원", "반도체 규제", "환율", "배당락", "확전"]
TICK_TEXT = "12/28 트럼프 '정밀 타격' 발표: 아바나항 군사시설·해군 조선소 · 쿠바 '드론·미사일 주장 사실 아님' · '1단계일 수도' 경고 · 브렌트 90.15달러·WTI 79.89달러 마감 · 크루즈주 -4%대 · 원·달러 장후 1340.5원 · 코스피 5139.09(-2.05%, 반도체 규제 영향) · "
HAV, KW, MIA, DC = P["HAV"], P["KW"], P["MIA"], P["DC"]
MC = (1610, 1130)
strike = arrow("st1", KW[0] + 60, KW[1] - 140, HAV[0] + 6, HAV[1] - 8, "#FF4D5E", -60, 6)
dist = (f'<path id="dl" d="M{HAV[0]},{HAV[1]} L{KW[0]},{KW[1]}" stroke="#FFD23F" stroke-width="4" stroke-dasharray="10 8" fill="none"/>')


def pin(i, p, name, col="#fff"):
    return (f'<g transform="translate({p[0]},{p[1]})"><g id="{i}"><circle r="6" fill="{col}"/>'
            f'<text y="-12" text-anchor="middle" class="mlab k">{name}</text></g></g>')


map_over = strike + dist + f'<text id="boom" x="{HAV[0]}" y="{HAV[1] + 14}" text-anchor="middle" style="font-size:60px">💥</text>'
pins = pin("pHAV", HAV, "아바나", "#FF4D5E") + pin("pKW", KW, "키웨스트", "#4DA3FF") + pin("pMIA", MIA, "마이애미")
hlpaths = (f'<path id="hlUS" d="{MAP["hl"]["US"]}" fill="#2F7BFF" fill-opacity="0.35" stroke="#4DA3FF" stroke-width="1.2"/>'
           f'<path id="hlCU" d="{MAP["hl"]["CU"]}" fill="#FF4D5E" fill-opacity="0.55" stroke="#FF8090" stroke-width="1.2"/>')

# s01~s03 지도
J.append(f'tl.fromTo("#mapwrap",{{autoAlpha:0}},{{autoAlpha:1,duration:0.3}},{T("s01") - 0.1:.3f});')
cam(T("s01"), MC[0], MC[1] - 60, 1.0, 0.05)
cam(T("s01", 0.2), MC[0], MC[1], 1.8, 1.6, "power2.out")
J.append(f'tl.set("#boom,#dl,#pKW,#pMIA",{{opacity:0}},0);')
pop("#pHAV", T("s01", 0.3)); draw("#st1", T("s01", 0.6), 0.8)
J.append(f'tl.to("#boom",{{opacity:1,duration:0.1}},{T("s01", 1.3):.3f});')
pop("#boom", T("s01", 1.3), 0.4, "scale:3", "power4.out")
frag("s01", C("t01", "tag red", "🇺🇸 → 🇨🇺 공습", 1020), end=E("s01") + GAP)
pop("#t01", T("s01", 0.9), 0.35, "scale:2", "power4.out")
frag("s02", C("t02", "tag", "12월 28일 · 트럼프 발표", 1020))
pop("#t02", T("s02", 0.2))
cam(T("s03"), HAV[0], HAV[1], 3.2, 1.2)
frag("s03", C("t03", "tag red", "아바나항 · 군사시설 · 해군 조선소", 1020))
pop("#t03", T("s03", 0.3))
mapoff("s03")
frag("s04", C("t04", "tag yel", "트럼프의 주장", 340) + cards("k4", [("🛩️ 공격용 드론", "red"), ("🚀 미사일", "red")], 480))
pop("#t04", T("s04", 0.1)); popcards("k4", 2, T("s04", 2.0), 0.9)
frag("s05", C("t05", "tag blue", "🇨🇺 쿠바: 사실 아님", 360) + C("i05", "ico", "❓", 480, "font-size:200px") + C("p05", "pill", "아직 확인 안 됨", 760))
pop("#t05", T("s05", 0.1)); pop("#i05", T("s05", 1.2), 0.4, "scale:0.3"); pop("#p05", T("s05", 2.2))
# s06 거리
mapon("s06", (HAV[0] + KW[0]) / 2, (HAV[1] + KW[1]) / 2, 3.0)
J.append(f'tl.set("#boom",{{opacity:0}},{T("s06") - 0.1:.3f});tl.set("#pKW",{{opacity:1}},{T("s06"):.3f});')
pop("#pKW", T("s06", 0.3)); draw("#dl", T("s06", 0.8), 1.0)
J.append(f'tl.fromTo("#dl",{{opacity:0}},{{opacity:1,duration:0.2}},{T("s06", 0.8):.3f});')
frag("s06", C("t06", "big yel", "약 170km", 300, "font-size:110px") + C("p06", "pill", "서울 ↔ 대전보다 조금 멀다", 450))
pop("#t06", T("s06", 2.0), 0.4, "scale:2", "power4.out"); pop("#p06", T("s06", 3.6))
mapoff("s06")
frag("s07", C("t07", "tag red", "트럼프 경고", 340) + C("n07", "big red", "1단계일 수도", 480, "font-size:120px") + C("p07", "pill red", "반격하면 훨씬 더 세게", 760))
pop("#t07", T("s07", 0.1)); pop("#n07", T("s07", 1.0), 0.4, "scale:2", "power4.out"); pop("#p07", T("s07", 3.0))
frag("s08", '<div class="duo" style="top:420px"><div class="bx red" id="a08" style="font-size:54px">공화당 다수<br>지지</div>'
     '<div class="brk vsx">vs</div><div class="bx blue" id="b08" style="font-size:54px">민주당 일부<br>"불법"</div></div>' + C("p08", "pill", "의회 승인 없는 공격 논란", 780))
pop("#a08", T("s08", 1.2)); pop("#b08", T("s08", 2.6)); pop("#p08", T("s08", 4.0))
frag("s09", C("t09", "tag yel", "🛢️ 국제유가", 340) + C("n09", "big yel", "+1달러 → 제자리", 480, "font-size:100px"))
pop("#t09", T("s09", 0.1)); pop("#n09", T("s09", 1.4), 0.4, "scale:2", "power4.out")
frag("s10", C("i10", "ico", "🛢️", 360, "font-size:180px") + C("p10", "pill blue", "쿠바 석유 생산 거의 없음", 620) + C("n10", "big", "브렌트 90달러", 760, "font-size:90px"))
pop("#i10", T("s10", 0.1), 0.4, "scale:0.3"); pop("#p10", T("s10", 0.8)); pop("#n10", T("s10", 4.2))
frag("s11", C("i11", "ico", "🛳️", 380, "font-size:200px") + C("n11", "big red", "-4%", 640, "font-size:150px") + C("p11", "pill", "미국 크루즈 회사 주가", 860))
pop("#i11", T("s11", 0.1), 0.4, "scale:0.3"); pop("#n11", T("s11", 1.6), 0.4, "scale:2", "power4.out"); pop("#p11", T("s11", 1.0))
frag("s12", C("t12", "tag", "원·달러 · 장 마감 뒤", 340) + C("n12", "big red", "1340원 ↑", 480, "font-size:150px"))
pop("#t12", T("s12", 0.1)); pop("#n12", T("s12", 1.6), 0.4, "scale:2", "power4.out")
frag("s13", C("t13", "tag", "12/28 코스피 -2.05%", 340) + cards("k13", [("💥 쿠바 공습 ✕", ""), ("💾 반도체 규제 ○", "red")], 480))
pop("#t13", T("s13", 0.1)); popcards("k13", 2, T("s13", 1.6), 2.2)
frag("s14", '<div class="report" id="rp14"><div class="rh">한 줄 요약</div><div class="rl red">💥 폭격은 큼</div><div class="rl">💱 지갑엔 환율만</div></div>')
pop("#rp14", T("s14", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s15", C("i15", "ico", "⏳", 340, "font-size:240px") + '<div class="next" id="nx15">다음 편 ▶ 올해 마지막 주 돈 일정</div>')
pop("#i15", T("s15", 0.2), 0.5, "scale:0.3"); pop("#nx15", T("s15", 1.0), 0.4, "x:300")
frag("s16", '<div class="vs"><div class="btn blue" id="bt1">정당한 대응</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">위험한 확전</div></div>'
     '<div class="cm" id="cm16">💬 당신의 생각은?</div>' + src("nb16", "출처: 머니투데이·CNBC·NBC·ABC(12/28 공습), 이비엔·네이트뉴스(유가·환율·코스피), 야후파이낸스(크루즈주) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s16", 0.3)); pop("#bt2", T("s16", 0.7)); pop("#cm16", T("s16", 1.2)); pop("#nb16", T("s16", 1.6))
