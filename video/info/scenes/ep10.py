KEY5 = ["반토막", "다섯 개", "신호 하나", "외국인", "신호 둘", "미국 금리", "6000", "5138", "신호 셋", "AI", "신호 넷", "환율", "1310원", "신호 다섯", "증안펀드", "10조 7600억", "4300", "6200", "4600", "아무도 모른다", "투자 권유"]
TICK_TEXT = "증안펀드 10조 7,600억 원 투입 시작 · KB증권 12월 코스피 4,300~6,200 · 키움증권 4,600~6,000 · 원/달러 1,310원대 · "
KR, US = P["KR"], P["US"]
map_over = ""
pins = ""
LIT = "background:#FFD23F;color:#111;border-color:#fff;box-shadow:0 0 40px #FFD23F"
NAMES = ["외국인", "금리", "AI", "환율", "증안"]


def lights(sid, on, top=300):
    """on개 켜진 상태로 시작, on번째(0부터)를 장면 시작에 켬."""
    h = "".join(f'<i id="{sid}L{k}" style="{LIT if k < on else ""}">{k + 1}</i>' for k in range(5))
    lab = "".join(f'<span style="width:120px;text-align:center;font-family:NGX;font-size:28px;color:#aab">{n}</span>' for n in NAMES)
    return (f'<div id="lights" style="opacity:1;visibility:inherit;top:{top}px">{h}</div>'
            f'<div style="position:absolute;left:0;right:0;top:{top + 132}px;display:flex;justify-content:center;gap:26px">{lab}</div>')


def turn(sid, k, at):
    J.append(f'tl.to("#{sid}L{k}",{{backgroundColor:"#FFD23F",color:"#111",borderColor:"#fff",boxShadow:"0 0 40px #FFD23F",scale:1.25,duration:0.25}},{at:.3f});'
             f'tl.to("#{sid}L{k}",{{scale:1,duration:0.25}},{at + 0.25:.3f});')


# s01
frag("s01", lights("s01", 0) + C("e10q", "big", "바닥?", 560, "font-size:220px"))
pop("#e10q", T("s01", 0.2), 0.5, "scale:2", "power4.out")
J.append(f'tl.fromTo("#s01L0,#s01L1,#s01L2,#s01L3,#s01L4",{{scale:0}},{{scale:1,duration:0.3,stagger:0.12}},{T("s01", 4.1):.3f});')
# s02 외국인
frag("s02", lights("s02", 0) + C("e10l2", "lab", "외국인 · 몇 주 연속 순매수?", 560)
     + '<div class="weeks" style="top:680px">' + "".join(f'<i id="e10w{k}">{k + 1}주</i>' for k in range(5)) + '</div>')
turn("s02", 0, T("s02", 0.3))
for k in range(5):
    J.append(f'tl.to("#e10w{k}",{{backgroundColor:"#2a8f55",duration:0.2}},{T("s02", 1.6 + k * 0.4):.3f});')
# s03 금리 끝
frag("s03", lights("s03", 1) + C("e10t3", "tag blue", "🇺🇸 금리 인상 끝 신호", 560) + C("e10n3", "big", "6000", 680, "font-size:170px;color:#5de08a") + C("e10p3", "pill", "회복 시도 가능 (분석)", 900))
turn("s03", 1, T("s03", 0.3)); pop("#e10t3", T("s03", 0.8)); pop("#e10n3", T("s03", 2.4), 0.4, "y:80"); pop("#e10p3", T("s03", 3.4))
# s04 더 올리면
frag("s04", lights("s04", 2) + C("e10t4", "tag red", "🇺🇸 금리 더 올리면", 560) + C("e10n4", "big red", "5138", 680, "font-size:170px") + C("e10p4", "pill red", "까지 밀릴 수도 (분석)", 900))
pop("#e10t4", T("s04", 0.3)); pop("#e10n4", T("s04", 1.2), 0.4, "y:-80"); pop("#e10p4", T("s04", 2.2))
# s05 AI
frag("s05", lights("s05", 2) + cards("e10k5", [("🟩 엔비디아 실적", ""), ("🤖 오픈AI 매출", ""), ("💾 반도체 다시 좋아지나?", "yel2")], 560))
turn("s05", 2, T("s05", 0.3)); popcards("e10k5", 3, T("s05", 1.6), 1.4)
# s06 환율
frag("s06", lights("s06", 3) + C("e10l6", "lab", "12월 초 · 1달러 =", 560) + C("e10n6", "big blue", "1310원대", 660, "font-size:160px") + C("e10p6", "pill blue", "안정적 👍", 880))
turn("s06", 3, T("s06", 0.3)); pop("#e10n6", T("s06", 3.0)); pop("#e10p6", T("s06", 4.0))
# s07 증안펀드
frag("s07", lights("s07", 4) + C("e10l7", "lab", "증시안정펀드 투입 시작", 560) + C("e10n7", "big yel", "10조 7600억", 660, "font-size:140px") + C("e10p7", "pill yel", "더 늘릴 수도", 880))
turn("s07", 4, T("s07", 0.3)); pop("#e10n7", T("s07", 1.6), 0.4, "scale:2", "power4.out"); pop("#e10p7", T("s07", 3.6))
# s08 크기 비교
frag("s08", '<div class="circs" style="top:330px"><div id="e10c1" style="width:520px;height:520px;background:#1c2546;border:6px solid #4DA3FF;font-size:52px">시장 전체</div>'
     '<div id="e10c2" style="width:110px;height:110px;background:#FFD23F;color:#111;font-size:26px">증안</div></div>'
     + C("e10p8", "pill", "떠받치기보다 → 불안 달래기", 900))
pop("#e10c1", T("s08", 0.2), 0.5, "scale:0.3"); pop("#e10c2", T("s08", 1.2), 0.4, "scale:3"); pop("#e10p8", T("s08", 2.6))
# s09 증권사 범위
def rrow(i, name, a, b, lo=4000, hi=6500):
    L = (a - lo) / (hi - lo) * 100
    W = (b - a) / (hi - lo) * 100
    return (f'<div class="rrow"><span class="n">{name}</span><div class="rbar"><i id="{i}" style="left:{L:.1f}%;width:{W:.1f}%"></i>'
            f'<b style="left:{L:.1f}%">{a}</b><b style="left:{L + W:.1f}%">{b}</b></div></div>')


frag("s09", C("e10l9", "lab", "12월 코스피 예상 범위", 330) + '<div class="range" style="top:480px">' + rrow("e10r1", "KB", 4300, 6200) + rrow("e10r2", "키움", 4600, 6000) + '</div>')
J.append(f'tl.fromTo("#e10r1",{{scaleX:0}},{{scaleX:1,duration:0.6}},{T("s09", 1.0):.3f});tl.fromTo("#e10r2",{{scaleX:0}},{{scaleX:1,duration:0.6}},{T("s09", 3.4):.3f});')
# s10
frag("s10", C("e10q10", "big", "?", 380, "font-size:320px") + C("e10p10", "pill", "아직 아무도 모른다", 820))
pop("#e10q10", T("s10", 0.1), 0.4, "rotation:-30,scale:0.3"); pop("#e10p10", T("s10", 0.8))
# s11 요약
frag("s11", lights("s11", 0, 380) + C("e10p11", "pill yel", "하나씩 켜질 때 → 바닥", 720))
J.append(f'tl.to("#s11L0,#s11L1,#s11L2,#s11L3,#s11L4",{{backgroundColor:"#FFD23F",color:"#111",boxShadow:"0 0 40px #FFD23F",duration:0.2,stagger:0.35}},{T("s11", 1.0):.3f});')
pop("#e10p11", T("s11", 2.8))
# s12 다음 편
frag("s12", '<div class="calbig" id="e10cb" style="top:340px"><div class="ch">2027</div><div class="cq" style="font-size:110px;line-height:320px;font-family:NGX">6000?</div></div>'
     + '<div class="next" id="e10nx">다음 편 ▶ 내년 코스피 6000?</div>')
pop("#e10cb", T("s12", 0.2), 0.5, "rotation:-10,scale:0.5"); pop("#e10nx", T("s12", 1.6), 0.4, "x:300")
# s13
frag("s13", '<div class="vs"><div class="btn blue" id="bt1">0~1개</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">3개 이상</div></div>'
     '<div class="cm" id="e10cm">💬 댓글로!</div>' + src("e10nb", "출처: EBN·아주경제(증안펀드 10조 7,600억), 대신증권(금리 시나리오 6000·5138), KB증권·키움증권(12월 밴드), 오피니언뉴스·네이트 뉴스 · 투자 권유 아님"),
     end=TOTAL + 1)
pop("#bt1", T("s13", 0.3)); pop("#bt2", T("s13", 0.7)); pop("#e10cm", T("s13", 1.4)); pop("#e10nb", T("s13", 1.8))

hlpaths = ""
