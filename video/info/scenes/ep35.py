KEY5 = ["결론부터", "1000만 원", "아이맞이지원금", "1200만 원", "1500만 원", "500만 원", "2000만 원", "현금", "네 번", "12월 31일", "1월 1일", "소급", "국회", "찬성", "반대", "한 줄 요약"]
TICK_TEXT = "아이맞이지원금(부모급여+첫만남이용권 통합) · 2027년 1월 1일 출생아부터 · 첫째 1000만·둘째 1200만·셋째 이상 1500만 원 · 우대지역 +500만(최대 2000만) · 현금 분기별 4회 · 1~6월생 소급 정산 · 예산 확정, 아동수당법 개정은 국회 절차 중 · "
map_over = ""
pins = ""
hlpaths = ""


def box(i, html, top=470, bg="#fff", fg="#111", fs=62):
    return (f'<div id="{i}" style="position:absolute;left:80px;right:80px;top:{top}px;background:{bg};color:{fg};border-radius:28px;'
            f'padding:40px 36px;font-family:NGX;font-size:{fs}px;line-height:1.35;text-align:center;box-shadow:0 24px 60px #0008">{html}</div>')


# s01
frag("s01", C("wt01", "tag yel", "💡 결론부터", 340) + box("wb01", "1월 1일생부터<br><span style='color:#d4002a'>첫째도 1000만 원</span><br><span style='font-size:48px;color:#444'>단, 법 통과 전</span>"))
pop("#wt01", T("s01", 0.1)); pop("#wb01", T("s01", 0.4), 0.45, "scale:0.6")
# s02
frag("s02", '<div class="duo" style="top:400px"><div class="bx blue" id="wa02" style="font-size:46px">부모<br>급여</div>'
     '<div class="brk vsx">+</div><div class="bx red" id="wc02" style="font-size:46px">첫만남<br>이용권</div></div>' + C("wp02", "pill yel", "= 👶 아이맞이지원금", 760))
pop("#wa02", T("s02", 0.2)); pop("#wc02", T("s02", 0.8)); pop("#wp02", T("s02", 1.4), 0.4, "scale:0.5")
# s03
frag("s03", C("wl03", "lab top", "아이맞이지원금 (만 원)", 300, "color:#fff") + bars("wb3", [("첫째", 1000, "#4DA3FF", "1000만"), ("둘째", 1200, "#FFD23F", "1200만"), ("셋째~", 1500, "#FF4D5E", "1500만")], 420, 440, 1600))
growbars("wb3", 3, T("s03", 0.2), 1.0)
# s04
frag("s04", C("wl04", "tag", "📍 우대지역", 340) + C("wn04", "big yel", "최대 2000만", 460, "font-size:160px") + C("wp04", "pill red", "+500만 원 더", 760))
pop("#wl04", T("s04", 0.1)); pop("#wp04", T("s04", 0.6)); pop("#wn04", T("s04", 2.0), 0.4, "scale:2", "power4.out")
# s05
frag("s05", cards("wk5", [("💵 현금으로", ""), ("📆 석 달마다", "yel2"), ("4️⃣ 네 번 나눠서", "red")], 460))
popcards("wk5", 3, T("s05", 0.2), 0.8)
# s06
frag("s06", '<div class="duo" style="top:420px"><div class="bx blue" id="wa06" style="font-size:44px">12월 31일생<br>지금 제도</div>'
     '<div class="brk vsx">vs</div><div class="bx red" id="wc06" style="font-size:44px">1월 1일생<br>새 제도</div></div>' + C("wp06", "pill", "하루 차이로 갈려요", 780))
pop("#wa06", T("s06", 0.2)); pop("#wc06", T("s06", 2.0)); pop("#wp06", T("s06", 3.0))
# s07
frag("s07", cards("wk7", [("↩️ 1~6월생은 소급", ""), ("➖ 이미 받은 돈은 빼고 정산", "yel2")], 460))
popcards("wk7", 2, T("s07", 0.2), 2.0)
# s08
frag("s08", '<div class="report" id="wrp08"><div class="rh">⚠️ 주의</div><div class="rl">✅ 예산 확정</div><div class="rl">⏳ 법은 국회에</div><div class="rl">🔄 바뀔 수 있음</div></div>')
pop("#wrp08", T("s08", 0.2), 0.5, "rotation:-12,scale:0.5")
# s09~s10 찬반
frag("s09", '<div class="duo" style="top:420px"><div class="bx blue" id="wa09" style="font-size:42px">👍 찬성<br>첫해 부담 ↓</div>'
     '<div class="brk vsx">vs</div><div class="bx red" id="wc09" style="font-size:42px">👎 반대<br>출산율 효과?<br>나랏빚 ↑</div></div>' + C("wp09", "pill", "양쪽 의견 함께", 820),
     end=E("s10") + GAP)
pop("#wa09", T("s09", 0.2)); pop("#wp09", T("s09", 0.4)); pop("#wc09", T("s10", 0.2))
# s11
frag("s11", C("wi11", "ico", "🏢", 340, "font-size:220px") + C("wp11", "pill yel", "주민센터 · 복지로에서 확인", 680))
pop("#wi11", T("s11", 0.2), 0.4, "scale:0.3"); pop("#wp11", T("s11", 1.0))
# s12 한 줄 요약
frag("s12", C("wt12", "tag blue", "📌 한 줄 요약", 340) + box("wb12", "1월생부터 첫째 1000만 원<br><span style='color:#d4002a'>단, 법 통과 지켜보기</span>", 470, "#FFD23F", "#111", 62))
pop("#wt12", T("s12", 0.1)); pop("#wb12", T("s12", 0.3), 0.5, "rotation:-6,scale:0.5")
# s13
frag("s13", C("wi13", "ico", "📰", 340, "font-size:240px") + '<div class="next" id="wnx13">다음 편 ▶ 새해 가장 뜨거운 뉴스</div>')
pop("#wi13", T("s13", 0.2), 0.5, "scale:0.3"); pop("#wnx13", T("s13", 0.8), 0.4, "x:300")
# s14
frag("s14", '<div class="vs"><div class="btn blue" id="wbt1">👍 찬성</div><div class="vsx">vs</div><div class="btn yel2" id="wbt2">👎 반대</div></div>'
     '<div class="cm" id="wcm14">💬 현금 지원, 당신은?</div>' + src("wnb14", "출처: 국제뉴스·쿠키뉴스·간호사신문·네이트뉴스(복지부 2027 예산·아이맞이지원금), 서플(새해 달라지는 것) · 세부 내용은 법 개정 뒤 확정"),
     end=TOTAL + 1)
pop("#wbt1", T("s14", 0.3)); pop("#wbt2", T("s14", 0.7)); pop("#wcm14", T("s14", 1.2)); pop("#wnb14", T("s14", 1.6))
