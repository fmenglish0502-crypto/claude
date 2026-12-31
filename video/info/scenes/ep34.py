KEY5 = ["결론부터", "1월", "거의 모든", "0.25%포인트", "4.00~4.25%", "빅스텝", "기름값", "AI", "관세", "65%", "85%", "2.7%", "3년", "2.9%", "변동금리", "한 줄 요약", "1000만 원"]
TICK_TEXT = "연준 12월 회의록(12/30 공개) · 거의 모든 참석자 추가 인상 적절 · 두세 명 0.5%p 언급 · 기준금리 4.00~4.25% · 다음 회의 1/26~27 · 1월 인상 확률 보도마다 65~85% · 한국 2026년 물가 2.7%(3년 만에 최고) · 12월 2.9% · "
KR, US = P["KR"], P["US"]
fire = arrow("yw1", US[0] - 120, US[1] + 40, KR[0] + 40, KR[1] + 10, "#FFD23F", -260, 10)
map_over = fire + f'<text id="yic" x="{(US[0] + KR[0]) / 2 - 300}" y="{min(US[1], KR[1]) - 150}" text-anchor="middle" style="font-size:90px">💵</text>'
pins = (f'<g transform="translate({KR[0]},{KR[1]})"><g id="ypKR"><circle r="12" fill="#FF4D5E"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">한국</text></g></g>'
        f'<g transform="translate({US[0]},{US[1]})"><g id="ypUS"><circle r="12" fill="#4DA3FF"/>'
        f'<text y="-24" text-anchor="middle" class="mlab w">미국</text></g></g>')
hlpaths = (f'<path id="hlUS" d="{MAP["hl"]["US"]}" fill="#2F7BFF" fill-opacity="0.35" stroke="#4DA3FF" stroke-width="1.2"/>'
           f'<path id="hlKR" d="{MAP["hl"]["KR"]}" fill="#FF4D5E" fill-opacity="0.6" stroke="#FF8090" stroke-width="1.2"/>')


def box(i, html, top=470, bg="#fff", fg="#111", fs=62):
    return (f'<div id="{i}" style="position:absolute;left:80px;right:80px;top:{top}px;background:{bg};color:{fg};border-radius:28px;'
            f'padding:40px 36px;font-family:NGX;font-size:{fs}px;line-height:1.35;text-align:center;box-shadow:0 24px 60px #0008">{html}</div>')


# s01 결론부터
frag("s01", C("yt01", "tag yel", "💡 결론부터", 340) + box("yb01", "미국, 1월에 금리<br><span style='color:#d4002a'>또 올릴 가능성 ↑</span><br><span style='font-size:48px;color:#444'>대출 이자 더 오를 수도</span>"))
pop("#yt01", T("s01", 0.1)); pop("#yb01", T("s01", 0.4), 0.45, "scale:0.6")
# s02
frag("s02", C("yt02", "tag blue", "🇺🇸 미국 연준 12월 회의록", 340) + C("yi02", "ico", "🏛️", 470, "font-size:220px") + C("yp02", "pill", "미국 시간 12월 30일 공개", 780))
pop("#yt02", T("s02", 0.1)); pop("#yi02", T("s02", 0.4), 0.45, "scale:0.3"); pop("#yp02", T("s02", 1.2))
# s03
frag("s03", C("yn03", "big yel", "거의 전원", 460, "font-size:180px") + C("yp03", "pill red", "\"금리 더 올려야\"", 780))
pop("#yn03", T("s03", 0.2), 0.4, "scale:2", "power4.out"); pop("#yp03", T("s03", 1.4))
# s04
frag("s04", C("yl04", "tag", "12월 결정", 340) + C("yn04", "big", "4.00~4.25%", 460, "font-size:150px") + C("yp04", "pill red", "+0.25%p · 만장일치", 760))
pop("#yl04", T("s04", 0.1)); pop("#yn04", T("s04", 0.6), 0.4, "scale:2", "power4.out"); pop("#yp04", T("s04", 3.0))
# s05
frag("s05", cards("yk5", [("👥 두세 명: 빅스텝 거론", "red"), ("✅ 이번엔 결국 0.25%p", "")], 460))
popcards("yk5", 2, T("s05", 0.2), 2.4)
# s06
frag("s06", C("yt06", "tag red", "🔥 물가를 밀어 올리는 3가지", 340) + cards("yk6", [("🛢️ 기름값", ""), ("🤖 AI 투자 붐", "yel2"), ("📦 새 관세", "red")], 470))
pop("#yt06", T("s06", 0.1)); popcards("yk6", 3, T("s06", 1.6), 0.9)
# s07
frag("s07", C("yi07", "ico", "⏳", 340, "font-size:200px") + C("yn07", "big yel", "1월 26~27일", 600, "font-size:150px") + C("yp07", "pill", "다음 연준 회의", 860))
pop("#yi07", T("s07", 0.1), 0.4, "scale:0.3"); pop("#yn07", T("s07", 0.5)); pop("#yp07", T("s07", 1.2))
# s08
frag("s08", C("yl08", "lab top", "1월 금리 인상 확률 (보도마다 다름)", 300, "color:#fff") + bars("yb8", [("보도 ①", 65, "#FFD23F", "65%"), ("보도 ②", 85, "#FF4D5E", "85%")], 420, 400, 100)
     + C("yp08", "pill red", "어느 쪽이든 절반 넘음", 920))
growbars("yb8", 2, T("s08", 0.3), 0.8); pop("#yp08", T("s08", 3.2))
# s09
frag("s09", C("yl09", "tag", "🇰🇷 올해 우리 물가", 340) + '<div class="big red" id="yn09" style="top:460px;font-size:200px">2.1%</div>' + C("yp09", "pill red", "3년 만에 최고", 780))
pop("#yl09", T("s09", 0.1)); count("#yn09", T("s09", 2.6), 2.1, 2.7, 1.0, "p1"); pop("#yp09", T("s09", 3.6))
# s10
frag("s10", C("yt10", "tag yel", "12월만 보면 2.9%", 340) + cards("yk10", [("⛽ 기름값 ↑", "red"), ("💻 컴퓨터값 +24.8%", "")], 480))
pop("#yt10", T("s10", 0.1)); popcards("yk10", 2, T("s10", 1.6), 0.9)
# s11 지도
mapon("s11", 1600, 480, 0.55)
J.append('tl.set("#yic",{opacity:0},0);')
pop("#ypUS", T("s11", 0.1)); draw("#yw1", T("s11", 0.6), 1.8); pop("#ypKR", T("s11", 2.2))
J.append(f'tl.to("#yic",{{opacity:1,duration:0.3}},{T("s11", 1.0):.3f});')
frag("s11", C("yt11", "tag red", "💵 달러 강세 → 우리 대출 금리 ↑", 1020))
pop("#yt11", T("s11", 0.4))
mapoff("s11")
# s12
frag("s12", C("yt12", "tag yel", "👛 내 지갑", 340) + C("yi12", "ico", "🏠", 460, "font-size:200px") + C("yp12", "pill red", "변동금리 대출 → 이자 ↑ 대비", 760))
pop("#yt12", T("s12", 0.1)); pop("#yi12", T("s12", 0.5), 0.4, "scale:0.3"); pop("#yp12", T("s12", 1.4))
# s13 한 줄 요약
frag("s13", C("yt13", "tag blue", "📌 한 줄 요약", 340) + box("yb13", "미국 물가 아직 못 잡음<br><span style='color:#d4002a'>→ 1월 인상 가능성 ↑</span>", 470, "#FFD23F", "#111", 64))
pop("#yt13", T("s13", 0.1)); pop("#yb13", T("s13", 0.3), 0.5, "rotation:-6,scale:0.5")
# s14
frag("s14", C("yi14", "ico", "👶", 340, "font-size:240px") + '<div class="next" id="ynx14">다음 편 ▶ 첫째 1000만 원?</div>')
pop("#yi14", T("s14", 0.2), 0.5, "scale:0.3"); pop("#ynx14", T("s14", 0.8), 0.4, "x:300")
# s15
frag("s15", '<div class="vs"><div class="btn blue" id="ybt1">🔒 고정금리</div><div class="vsx">vs</div><div class="btn yel2" id="ybt2">🎢 변동금리</div></div>'
     '<div class="cm" id="ycm15">💬 내 대출은 어느 쪽?</div>' + src("ynb15", "출처: 미 연준 공식 발표·뉴스1·헤럴드경제·블로터·네이트뉴스(12/30 회의록), 산업종합저널·뉴데일리·전국매일(12/31 소비자물가) · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#ybt1", T("s15", 0.3)); pop("#ybt2", T("s15", 0.7)); pop("#ycm15", T("s15", 1.2)); pop("#ynb15", T("s15", 1.6))
