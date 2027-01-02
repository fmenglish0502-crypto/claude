KEY5 = ["결론부터", "230조", "200조", "229조 7천억", "126조", "103조", "100조", "2조 5천억", "90%", "AI", "배당", "자사주", "90조에서 110조", "100조 원", "90조 원", "좋게 보는 쪽", "반대 의견", "전망", "한 줄 요약"]
TICK_TEXT = "2026년 4분기 영업이익 전망(에프앤가이드): 삼성전자 약 126.4조 · SK하이닉스 약 103.3조 · 합산 229.7조(전 분기 대비 +20.4%) · 주주환원 계획 삼성 90~110조 · SK 약 100조 · 남은 재원 삼성 55~75조·SK 35조 · 실적 발표 전 전망치 · "
map_over = ""
pins = ""
hlpaths = ""


def box(i, html, top=470, bg="#fff", fg="#111", fs=62):
    return (f'<div id="{i}" style="position:absolute;left:80px;right:80px;top:{top}px;background:{bg};color:{fg};border-radius:28px;'
            f'padding:40px 36px;font-family:NGX;font-size:{fs}px;line-height:1.35;text-align:center;box-shadow:0 24px 60px #0008">{html}</div>')


# s01
frag("s01", C("yt01", "tag yel", "💡 결론부터", 340) + box("yx01", "삼성·SK, 석 달에 약 230조<br><span style='color:#d4002a'>주주에게 200조 안팎</span>", 470))
pop("#yt01", T("s01", 0.1)); pop("#yx01", T("s01", 0.4), 0.45, "scale:0.6")
# s02
frag("s02", C("yt02", "tag", "2026년 4분기 영업이익 (전망)", 340) + '<div class="big yel" id="yn02" style="top:470px;font-size:190px">0조</div>' + C("yp02", "pill", "두 회사 합계", 760))
pop("#yt02", T("s02", 0.1)); count("#yn02", T("s02", 0.4), 0, 229.7, 1.6, "jop"); pop("#yp02", T("s02", 1.8))
# s03
frag("s03", C("yl03", "lab top", "4분기 영업이익 (조 원, 전망)", 300, "color:#fff") + bars("yb3", [("삼성전자", 126.4, "#4DA3FF", "126조"), ("SK하이닉스", 103.3, "#FF4D5E", "103조")], 420, 420, 130) + C("yp03", "pill yel", "둘 다 처음 100조 돌파", 960))
growbars("yb3", 2, T("s03", 0.3), 1.6); pop("#yp03", T("s03", 3.6), 0.4, "scale:0.5")
# s04
frag("s04", C("yi04", "ico", "⚡", 340, "font-size:200px") + C("yn04", "big yel", "하루 2.5조", 600, "font-size:150px"))
pop("#yi04", T("s04", 0.1), 0.4, "scale:0.3"); pop("#yn04", T("s04", 0.5), 0.4, "scale:2", "power4.out")
# s05
frag("s05", C("yt05", "tag", "1년 동안 번 돈", 340) + C("yn05", "big red", "나라 예산의 90%", 480, "font-size:110px") + C("yp05", "pill", "언론 계산", 700))
pop("#yt05", T("s05", 0.1)); pop("#yn05", T("s05", 1.4), 0.4, "scale:2", "power4.out"); pop("#yp05", T("s05", 2.4))
# s06
frag("s06", C("yi06", "ico", "🤖", 340, "font-size:200px") + cards("yk6", [("AI 서버", ""), ("메모리 반도체", "yel2"), ("없어서 못 팔 정도", "red")], 600))
pop("#yi06", T("s06", 0.1), 0.4, "scale:0.3"); popcards("yk6", 3, T("s06", 1.2), 0.9)
# s07~s08 주주환원
frag("s07", C("yt07", "tag blue", "주주에게 돌려주는 돈", 320) + '<div class="duo" style="top:450px"><div class="bx blue" id="ya07" style="font-size:52px">💵<br>배당</div>'
     '<div class="brk vsx">+</div><div class="bx red" id="yc07" style="font-size:52px">📈<br>자사주</div></div>' + C("yp07", "pill yel", "합치면 200조 안팎", 800))
pop("#yt07", T("s07", 0.1)); pop("#ya07", T("s07", 1.0)); pop("#yc07", T("s07", 1.6)); pop("#yp07", T("s07", 3.0), 0.4, "scale:0.5")
frag("s08", C("yl08", "lab top", "주주환원 계획 (조 원)", 300, "color:#fff") + bars("yb8", [("삼성전자", 110, "#4DA3FF", "90~110조"), ("SK하이닉스", 100, "#FF4D5E", "약 100조")], 420, 440, 110))
growbars("yb8", 2, T("s08", 0.3), 1.8)
# s09
frag("s09", C("yt09", "tag", "아직 안 쓴 돈", 340) + C("yn09", "big yel", "90조+", 460, "font-size:190px") + C("yp09", "pill red", "1월 발표 때 배당 ↑?", 760))
pop("#yt09", T("s09", 0.1)); pop("#yn09", T("s09", 0.5), 0.4, "scale:2", "power4.out"); pop("#yp09", T("s09", 2.8))
# s10~s11 찬반
frag("s10", '<div class="duo" style="top:420px"><div class="bx blue" id="ya10" style="font-size:44px">👍 좋게 보면<br>세금·일자리 ↑<br>주주도 번다</div>'
     '<div class="brk vsx">vs</div><div class="bx red" id="yc10" style="font-size:44px">👎 반대 의견<br>두 회사 쏠림<br>AI 꺾이면?</div></div>' + C("yp10", "pill", "양쪽 의견 함께", 840),
     end=E("s11") + GAP)
pop("#ya10", T("s10", 0.2)); pop("#yp10", T("s10", 0.4)); pop("#yc10", T("s11", 0.3))
# s12
frag("s12", '<div class="report" id="yrp12"><div class="rh">⚠️ 아직 전망</div><div class="rl">📊 증권사 예상치</div><div class="rl">📅 실제는 1월에</div></div>')
pop("#yrp12", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
# s13 한 줄 요약
frag("s13", C("yt13", "tag blue", "📌 한 줄 요약", 340) + box("yx13", "반도체 두 회사 사상 최대<br><span style='color:#d4002a'>1월 발표 때 배당이 관건</span><br><span style='font-size:40px;color:#444'>투자 권유 아님</span>", 470, "#FFD23F", "#111", 60))
pop("#yt13", T("s13", 0.1)); pop("#yx13", T("s13", 0.3), 0.5, "rotation:-6,scale:0.5")
# s14
frag("s14", '<div class="vs"><div class="btn blue" id="ybt1">👍 잘된 일</div><div class="vsx">vs</div><div class="btn red" id="ybt2">😟 쏠림 걱정</div></div>'
     '<div class="cm" id="ycm14">💬 반도체 쏠림, 당신 생각은?</div>' + src("ynb14", "출처: 서울경제·네이트뉴스(1/2 삼전닉스 4분기 영업익 230조·주주환원 200조), 파이낸셜뉴스(12/27·12/30 분기 100조 전망·하루 2.5조), 뉴스클레임(AI 거품 논란) · 실적 발표 전 전망치"),
     end=TOTAL + 1)
pop("#ybt1", T("s14", 0.3)); pop("#ybt2", T("s14", 0.7)); pop("#ycm14", T("s14", 1.2)); pop("#ynb14", T("s14", 1.6))
