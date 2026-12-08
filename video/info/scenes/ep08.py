KEY5 = ["네 가지", "최저임금", "1만 700원", "380원", "223만", "국민연금", "10%", "5%", "13%", "건강보험료율", "동결", "아동기본수당", "20만 원", "60만 원", "1000만 원", "1500만 원", "7월 1일", "확정", "200조"]
TICK_TEXT = "2027년 최저시급 10,700원 · 국민연금 보험료율 9.5%→10% · 건강보험료율 7.19% 동결 · 아동기본수당 월 20만 원(정부안) · 아이맞이지원금 1,000만~1,500만 원(정부안) · "
map_over = ""
pins = ""

# s01
frag("s01", C("e8c1", "ico", "👛", 420, "font-size:260px") + '<div class="icons" style="top:800px"><div class="ic" id="e8i1">💵</div><div class="ic" id="e8i2">🧓</div>'
     '<div class="ic" id="e8i3">🏥</div><div class="ic" id="e8i4">👶</div></div>')
pop("#e8c1", T("s01", 0.1), 0.5, "scale:0.3,rotation:-20")
for k in range(4):
    pop(f"#e8i{k + 1}", T("s01", 1.6 + k * 0.25), 0.35, "y:80")
# s02 최저임금
frag("s02", C("e8l2", "tag yel", "① 최저임금 · 2027년 시급", 340) + f'<div class="big yel" id="e8n2" style="top:470px;font-size:190px">0원</div>'
     + C("e8p2", "pill red", "+380원", 760))
count("#e8n2", T("s02", 0.6), 10320, 10700, 1.4, "won"); pop("#e8p2", T("s02", 2.6))
# s03
frag("s03", C("e8l3", "lab", "주 40시간 · 한 달 월급", 360) + f'<div class="big" id="e8n3" style="top:470px;font-size:150px">0원</div>' + C("e8w3", "ico", "💼", 760, "font-size:160px"))
count("#e8n3", T("s03", 0.3), 2000000, 2236300, 1.6, "won"); pop("#e8w3", T("s03", 1.4))
# s04 국민연금
frag("s04", C("e8l4", "tag blue", "② 국민연금 보험료율", 340) + bars("e8b4", [("올해", 9.5, "#4DA3FF", "9.5%"), ("내년", 10, "#FFD23F", "10%")], 460, 420, 13))
growbars("e8b4", 2, T("s04", 0.8), 1.0)
# s05
frag("s05", '<div class="duo" style="top:330px"><div class="bx blue" id="e8x1">🙋<small>나 5%</small></div><div class="brk vsx">+</div>'
     '<div class="bx" id="e8x2" style="background:#FFD23F;color:#111">🏢<small>회사 5%</small></div></div>'
     + '<div class="steps" style="top:700px;height:300px">' + "".join(
         f'<div class="col"><div class="dn">{v}%</div><div class="b" id="e8s{k}" style="height:{v / 13 * 220:.0f}px"></div><div class="lab">{y}</div></div>'
         for k, (y, v) in enumerate([("26", 9.5), ("27", 10), ("28", 10.5), ("29", 11), ("30", 11.5), ("31", 12), ("32", 12.5), ("33", 13)])) + '</div>')
pop("#e8x1", T("s05", 0.2), 0.4, "x:-300"); pop("#e8x2", T("s05", 0.7), 0.4, "x:300")
for k in range(8):
    J.append(f'tl.fromTo("#e8s{k}",{{scaleY:0}},{{scaleY:1,duration:0.4}},{T("s05", 3.0 + k * 0.18):.3f});')
# s06 건강보험
frag("s06", C("e8l6", "tag blue", "③ 건강보험료율", 340) + f'<div class="big blue" id="e8n6" style="top:470px;font-size:190px">7.19%</div>'
     + C("e8st6", "stampx", "동결", 760))
pop("#e8n6", T("s06", 0.4)); pop("#e8st6", T("s06", 2.4), 0.3, "scale:3", "power4.out")
# s07
frag("s07", C("e8l7", "tag yel", "④ 아이 낳으면 받는 돈", 340) + C("e8i7", "ico", "👶", 500, "font-size:240px") + C("e8p7", "pill", "정부 예산안 기준", 860))
pop("#e8l7", T("s07", 0.1)); pop("#e8i7", T("s07", 0.6), 0.5, "scale:0.3"); pop("#e8p7", T("s07", 2.0))
# s08
frag("s08", cards("e8k8", [("아동수당 → <b>아동기본수당</b>", ""), ("0~12세 · 월 <b>20만 원</b>", "yel2"), ("절반 현금 · 절반 지역상품권", "")], 380))
popcards("e8k8", 3, T("s08", 0.2), 1.6)
# s09
frag("s09", C("e8l9", "lab", "최대 한 달", 340) + bars("e8b9", [("기본", 20, "#4DA3FF", "20만"), ("우대 지역", 30, "#FFD23F", "30만"), ("+0~1세 집", 60, "#5de08a", "60만")], 460, 440, 60))
growbars("e8b9", 3, T("s09", 0.4), 1.6)
# s10
frag("s10", C("e8l10", "lab", "아이맞이지원금 (태어날 때)", 330) + bars("e8b10", [("첫째", 1000, "#4DA3FF", "1000만"), ("둘째", 1200, "#FFD23F", "1200만"), ("셋째~", 1500, "#FF4D5E", "1500만")], 450, 440, 1500))
growbars("e8b10", 3, T("s10", 1.0), 1.0)
# s11
frag("s11", '<div class="calbig" id="e8cb11" style="top:340px"><div class="ch">2027</div><div class="cq" style="font-size:120px;line-height:320px;font-family:NGX">7/1</div></div>'
     + C("e8p11", "pill yel", "이날 이후 출생아부터", 860))
pop("#e8cb11", T("s11", 0.2), 0.5, "rotation:-10,scale:0.5"); pop("#e8p11", T("s11", 1.6))
# s12
frag("s12", C("e8st12", "stampx", "아직 확정 아님", 420, "font-size:96px") + cards("e8k12", [("🏛️ 국회 심의", ""), ("📜 법 개정", ""), ("✏️ 금액 바뀔 수 있음", "red")], 680))
pop("#e8st12", T("s12", 0.2), 0.3, "scale:3", "power4.out"); popcards("e8k12", 3, T("s12", 1.6), 0.9)
# s13
frag("s13", '<div class="report" id="e8rp"><div class="rh">한 줄 요약</div><div class="rl">💵 월급 조금 ↑</div><div class="rl">🧓 연금 조금 더</div><div class="rl red">👶 지원 크게</div></div>')
pop("#e8rp", T("s13", 0.2), 0.5, "rotation:-12,scale:0.5")
# s14
frag("s14", C("e8n14", "big red", "200조", 380, "font-size:220px") + C("e8p14", "pill red", "외국인, 올해 왜 팔았나?", 700)
     + '<div class="next" id="e8nx">다음 편 ▶ 외국인 200조 매도</div>')
pop("#e8n14", T("s14", 1.6), 0.5, "scale:2", "power4.out"); pop("#e8p14", T("s14", 2.6)); pop("#e8nx", T("s14", 4.0), 0.4, "x:300")
# s15
frag("s15", '<div class="vs"><div class="btn blue" id="bt1">최저임금</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">아이 지원금</div></div>'
     '<div class="cm" id="e8cm">💬 댓글로!</div>' + src("e8nb", "출처: 고용노동부 최저임금 고시, 뉴시스(국민연금), SBS Biz(건강보험 동결), 한국일보·보건복지부(아동기본수당·아이맞이지원금, 정부안 · 국회 심의 중)"),
     end=TOTAL + 1)
pop("#bt1", T("s15", 0.3)); pop("#bt2", T("s15", 0.7)); pop("#e8cm", T("s15", 1.4)); pop("#e8nb", T("s15", 1.8))

hlpaths = ""
