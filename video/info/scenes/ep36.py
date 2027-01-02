KEY5 = ["결론부터", "다시", "4일", "1월 1일", "테헤란", "마슈하드", "핵 시설", "9.8톤", "50에서 70%", "확인되지 않았습니다", "전면 보복", "호르무즈", "5분의 1", "90달러", "100달러", "5.9%", "8시", "10시", "43%", "18%", "4%", "한 줄 요약", "230조"]
TICK_TEXT = "1/1 미·이스라엘 이란 공습 재개: 테헤란·마슈하드 군사·핵 시설 · 호르무즈 인근 섬 MOAB(약 9.8t) · 트럼프 '모즈타바 사망 가능성 50~70%'(미확인) · 이란 '전면 보복' 경고 · 브렌트 약 90달러 · 1/4 유가 선물 08시·코스피 10시 개장 · 2026년 3월 이틀 -18.43% · 9월 재공습 -3.99% · "
TEH, MSH, ISL, HOR, IL, KR, IR = P["TEH"], P["MSH"], P["ISL"], P["HORMUZ"], P["IL"], P["KR"], P["IR"]


def pin(i, p, name, col="#fff"):
    return (f'<g transform="translate({p[0]},{p[1]})"><g id="{i}"><circle r="9" fill="{col}"/>'
            f'<text y="-18" text-anchor="middle" class="mlab w">{name}</text></g></g>')


def boom(i, p):
    return f'<text id="{i}" x="{p[0]}" y="{p[1] + 18}" text-anchor="middle" style="font-size:64px">💥</text>'


a1 = arrow("qa1", IL[0] + 20, IL[1] - 20, TEH[0] - 10, TEH[1] + 6, "#FF4D5E", -140, 8)
a2 = arrow("qa2", IL[0] + 20, IL[1] - 20, MSH[0] - 10, MSH[1] + 4, "#FF4D5E", -230, 8)
oil = (f'<path id="qgulf" d="{R["gulf"]}" fill="none" stroke="#FFD23F" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/>'
       f'<path id="qsea" d="{R["sea"]}" fill="none" stroke="#FFD23F" stroke-width="8" stroke-linecap="round" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/>')
map_over = a1 + a2 + oil + boom("qb1", TEH) + boom("qb2", MSH) + boom("qb3", ISL)
pins = pin("qpT", TEH, "테헤란", "#FF4D5E") + pin("qpM", MSH, "마슈하드", "#FF4D5E") + pin("qpI", IL, "이스라엘", "#4DA3FF") + pin("qpK", KR, "한국", "#4DA3FF")
hlpaths = (f'<path id="hlIR" d="{MAP["hl"]["IR"]}" fill="#FF4D5E" fill-opacity="0.45" stroke="#FF8090" stroke-width="1.5"/>'
           f'<path id="hlIL" d="{MAP["hl"]["IL"]}" fill="#2F7BFF" fill-opacity="0.6" stroke="#4DA3FF" stroke-width="1.5"/>'
           f'<path id="hlKR" d="{MAP["hl"]["KR"]}" fill="#2F7BFF" fill-opacity="0.6" stroke="#4DA3FF" stroke-width="1.5"/>')
J.append('tl.set("#qb1,#qb2,#qb3,#qpK,#qpM",{opacity:0},0);')


def box(i, html, top=470, bg="#fff", fg="#111", fs=62):
    return (f'<div id="{i}" style="position:absolute;left:80px;right:80px;top:{top}px;background:{bg};color:{fg};border-radius:28px;'
            f'padding:40px 36px;font-family:NGX;font-size:{fs}px;line-height:1.35;text-align:center;box-shadow:0 24px 60px #0008">{html}</div>')


# s01 결론부터
frag("s01", C("qt01", "tag yel", "💡 결론부터", 340) + box("qx01", "미국·이스라엘, 이란 재공습<br><span style='color:#d4002a'>4일(월) 기름값·주가 흔들릴 수</span>", 470, fs=58))
pop("#qt01", T("s01", 0.1)); pop("#qx01", T("s01", 0.4), 0.45, "scale:0.6")
# s02~s03 지도: 공습
mapon("s02", 760, 580, 1.3)
frag("s02", C("qt02", "tag red", "1월 1일 · 공습 재개", 1020))
pop("#qt02", T("s02", 0.1)); pop("#qt03", T("s03", 0.2)); pop("#qpI", T("s02", 0.3)); draw("#qa1", T("s02", 0.8), 0.9)
J.append(f'tl.to("#qb1",{{opacity:1,duration:0.1}},{T("s02", 1.7):.3f});')
pop("#qb1", T("s02", 1.7), 0.4, "scale:3", "power4.out")
frag("s03", C("qt03", "tag red", "테헤란 · 마슈하드 · 군사·핵 시설", 1020))
J.append(f'tl.to("#qpM",{{opacity:1,duration:0.1}},{T("s03", 1.0):.3f});')
pop("#qpM", T("s03", 1.0)); draw("#qa2", T("s03", 1.2), 0.9)
J.append(f'tl.to("#qb2",{{opacity:1,duration:0.1}},{T("s03", 2.1):.3f});')
pop("#qb2", T("s03", 2.1), 0.4, "scale:3", "power4.out")
# s04 호르무즈 섬 MOAB
cam(T("s04"), ISL[0], ISL[1] - 40, 2.6, 1.0)
J.append(f'tl.to("#qb3",{{opacity:1,duration:0.1}},{T("s04", 2.2):.3f});')
pop("#qb3", T("s04", 2.2), 0.5, "scale:4", "power4.out")
frag("s04", C("qt04", "tag red", "호르무즈 근처 섬", 880) + C("qn04", "big yel", "9.8톤 폭탄", 950, "font-size:90px"))
pop("#qt04", T("s04", 0.2)); pop("#qn04", T("s04", 3.0), 0.4, "scale:2", "power4.out")
mapoff("s04")
# s05 모즈타바
frag("s05", C("qt05", "tag", "트럼프 대통령", 340) + C("qi05", "ico", "🎯", 450, "font-size:150px") + C("qn05", "big red", "50~70%", 640, "font-size:170px") + C("qp05", "pill", "최고지도자 모즈타바 사망 가능성", 860))
pop("#qt05", T("s05", 0.1)); pop("#qi05", T("s05", 0.5), 0.4, "scale:0.3"); pop("#qp05", T("s05", 1.6)); pop("#qn05", T("s05", 3.4), 0.4, "scale:2", "power4.out")
# s06 미확인
frag("s06", C("qi06", "ico", "❓", 380, "font-size:220px") + C("qp06", "pill red", "아직 확인 안 됨 (주장)", 700) + C("qq06", "pill", "⏳ 이틀 안에 확인?", 830))
pop("#qi06", T("s06", 0.1), 0.4, "scale:0.3"); pop("#qp06", T("s06", 0.4)); pop("#qq06", T("s06", 2.0))
# s07 이란 보복 경고
frag("s07", C("qt07", "tag red", "🇮🇷 이란", 340) + C("qn07", "big red", "전면 보복", 470, "font-size:150px") + C("qp07", "pill yel", "가장 걱정: 호르무즈 해협", 760))
pop("#qt07", T("s07", 0.1)); pop("#qn07", T("s07", 0.6), 0.4, "scale:2", "power4.out"); pop("#qp07", T("s07", 2.6))
# s08 원유 길: 호르무즈 → 한국
mapon("s08", 1700, 560, 0.5)
J.append(f'tl.set("#qpK",{{opacity:1}},{T("s08"):.3f});')
draw("#qgulf", T("s08", 0.3), 1.2); draw("#qsea", T("s08", 1.5), 1.6); pop("#qpK", T("s08", 3.0))
frag("s08", C("qt08", "tag yel", "🛢️ 세계 원유의 1/5", 860) + C("qp08", "pill", "우리 원유도 대부분 이 길로", 960))
pop("#qt08", T("s08", 0.2)); pop("#qp08", T("s08", 2.6))
mapoff("s08")
# s09 유가
frag("s09", C("qt09", "tag", "🛢️ 브렌트유 (배럴당)", 340) + '<div class="big yel" id="qn09" style="top:450px;font-size:200px">90</div>' + C("qu09", "lab", "달러", 700, "color:#fff;font-size:56px") + C("qp09", "pill red", "다시 100달러 넘나?", 800))
pop("#qt09", T("s09", 0.1)); count("#qn09", T("s09", 0.3), 60, 90, 1.2); pop("#qp09", T("s09", 2.4))
J.append(f'tl.to("#qn09",{{color:"#FF4D5E",duration:0.2}},{T("s09", 2.4):.3f});')
count("#qn09", T("s09", 2.5), 90, 100, 1.0)
# s10 검토 보도만으로
frag("s10", C("qt10", "tag", "공습 검토 보도만 나왔을 때", 340) + C("qn10", "big red", "+5.9%", 470, "font-size:200px") + C("qp10", "pill", "미국 기름값(WTI) 하루 만에", 760))
pop("#qt10", T("s10", 0.1)); pop("#qn10", T("s10", 1.6), 0.4, "scale:2", "power4.out"); pop("#qp10", T("s10", 2.6))
# s11 4일 일정
frag("s11", C("qt11", "tag blue", "📅 1월 4일(월)", 320) + cards("qk11", [("🛢️ 오전 8시 · 기름값 거래", "yel2"), ("📈 오전 10시 · 코스피 첫 장", ""), ("⏰ 평소보다 1시간 늦게", "red")], 450))
pop("#qt11", T("s11", 0.1)); popcards("qk11", 3, T("s11", 1.4), 1.6)
# s12 반도체 43%
frag("s12", C("qt12", "tag", "코스피 시가총액", 320) + bars("qb12", [("삼성+SK", 43, "#FF4D5E", "43%"), ("나머지", 57, "#4DA3FF", "57%")], 430, 380, 60) + C("qp12", "pill yel", "관건은 반도체", 980))
pop("#qt12", T("s12", 0.1)); growbars("qb12", 2, T("s12", 1.6), 0.5); pop("#qp12", T("s12", 0.4))
# s13~s14 지난해 비교
frag("s13", C("qt13", "lab top", "이란 공습 때 코스피 (2026년)", 300, "color:#fff") + bars("qb13", [("3월 (이틀)", 18.4, "#FF4D5E", "-18.4%"), ("9월 재공습", 4.0, "#FFD23F", "-4.0%")], 420, 460, 18.4) + C("qp14", "pill", "충격은 점점 작아졌어요", 960),
     end=E("s14") + GAP)
J.append(f'tl.fromTo("#qb13b0",{{scaleY:0}},{{scaleY:1,duration:0.8,ease:"power2.out"}},{T("s13", 1.2):.3f});')
J.append(f'tl.fromTo("#qb13b1",{{scaleY:0}},{{scaleY:1,duration:0.6,ease:"power2.out"}},{T("s14", 0.6):.3f});')
pop("#qp14", T("s14", 2.4))
# s15 한 줄 요약
frag("s15", C("qt15", "tag blue", "📌 한 줄 요약", 340) + box("qx15", "전쟁이 다시 커졌다<br><span style='color:#d4002a'>월요일엔 기름값·반도체 보기</span><br><span style='font-size:40px;color:#444'>투자 권유 아님</span>", 470, "#FFD23F", "#111", 60))
pop("#qt15", T("s15", 0.1)); pop("#qx15", T("s15", 0.3), 0.5, "rotation:-6,scale:0.5")
# s16 다음 편
frag("s16", C("qi16", "ico", "💰", 340, "font-size:240px") + '<div class="next" id="qnx16">다음 편 ▶ 삼성·SK 석 달에 230조</div>')
pop("#qi16", T("s16", 0.2), 0.5, "scale:0.3"); pop("#qnx16", T("s16", 0.8), 0.4, "x:300")
# s17
frag("s17", '<div class="vs"><div class="btn red" id="qbt1">😨 걱정된다</div><div class="vsx">vs</div><div class="btn blue" id="qbt2">😐 곧 지나간다</div></div>'
     '<div class="cm" id="qcm17">💬 이번 공습, 어떻게 보세요?</div>' + src("qnb17", "출처: 네이트뉴스·뉴시스·한국일보(1/1 공습 재개·모즈타바 발언), SBS Biz·이투데이(WTI 5.91%), 뉴스클레임·스탁플러스(1/4 개장 일정·시총 비중), 머니투데이·SBS Biz(2026년 3월·9월 코스피) · 사망 여부 미확인"),
     end=TOTAL + 1)
pop("#qbt1", T("s17", 0.3)); pop("#qbt2", T("s17", 0.7)); pop("#qcm17", T("s17", 1.2)); pop("#qnb17", T("s17", 1.6))
