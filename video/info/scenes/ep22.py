KEY5 = ["마러라고", "12월 18일", "네 번째", "새로 합의한 건 없었습니다", "핵추진 잠수함", "내년 초", "무역 적자", "주둔 비용", "미국산 에너지", "가스와 석유", "가스요금", "방위비", "세금", "조선", "엇갈립니다", "한 줄 요약", "숙제", "1월", "25%", "성과"]
TICK_TEXT = "12/18(현지) 플로리다 마러라고 한미 정상회담 · 취임 후 네 번째 · 새 합의·공동 회견 없음 · 핵잠 실무협의 내년 초 재개 · 트럼프: 무역적자·주한미군 주둔비 거론 · 한국: 반도체 투자 + 미국산 에너지 구매 제안 · "
map_over = ""
pins = ""
frag("s01", C("e22i", "ico", "✈️", 380, "font-size:220px") + C("e22n", "big yel", "마러라고", 680, "font-size:140px") + C("e22p", "pill", "플로리다 · 트럼프 별장", 900))
pop("#e22i", T("s01", 0.1), 0.6, "x:-500"); pop("#e22n", T("s01", 2.4), 0.4, "scale:2", "power4.out"); pop("#e22p", T("s01", 3.0))
frag("s02", C("e22l2", "tag", "12월 18일 · 미국 시간", 340) + C("e22n2", "big yel", "4번째", 500, "font-size:170px") + C("e22p2", "pill blue", "한미 정상회담", 780))
pop("#e22l2", T("s02", 0.1)); pop("#e22n2", T("s02", 2.0), 0.4, "scale:2", "power4.out"); pop("#e22p2", T("s02", 2.6))
frag("s03", '<div class="stampx" id="e22st" style="top:460px">새 합의 없음</div>' + C("e22p3", "pill", "공동 기자회견도 없음", 760))
pop("#e22st", T("s03", 1.0), 0.4, "scale:3,rotation:-15", "power4.out"); pop("#e22p3", T("s03", 2.8))
frag("s04", C("e22l4", "tag yel", "움직인 것 하나", 340) + C("e22i4", "ico", "⚓", 470, "font-size:200px") + C("e22p4", "pill yel", "핵잠 협의 · 내년 초 재개", 760))
pop("#e22l4", T("s04", 0.1)); pop("#e22i4", T("s04", 1.2), 0.4, "scale:0.3"); pop("#e22p4", T("s04", 2.4))
frag("s05", C("e22l5", "tag red", "트럼프가 꺼낸 두 가지", 340) + cards("e22k5", [("📉 무역 적자", "red"), ("🪖 주한미군 비용", "red")], 480))
pop("#e22l5", T("s05", 0.1)); popcards("e22k5", 2, T("s05", 2.0), 1.4)
frag("s06", C("e22l6", "tag blue", "우리 정부 제안", 340) + cards("e22k6", [("💾 반도체 투자", ""), ("⛽ 미국산 에너지", "yel2")], 480))
pop("#e22l6", T("s06", 0.1)); popcards("e22k6", 2, T("s06", 0.8), 1.4)
frag("s07", C("e22l7", "tag yel", "바뀔 것 ① 에너지", 340) + C("e22i7", "ico", "🛢️", 470, "font-size:200px") + C("e22p7", "pill", "미국산 가스·석유 ↑", 760))
pop("#e22l7", T("s07", 0.1)); pop("#e22i7", T("s07", 1.8), 0.4, "scale:0.3"); pop("#e22p7", T("s07", 2.6))
frag("s08", cards("e22k8", [("🔥 가스요금", ""), ("⛽ 기름값", "")], 440) + C("e22p8", "pill yel", "영향 갈 수 있음", 820))
popcards("e22k8", 2, T("s08", 1.0), 0.8); pop("#e22p8", T("s08", 2.6))
frag("s09", C("e22l9", "tag red", "② 방위비", 340) + C("e22i9", "ico", "🪖", 470, "font-size:200px") + C("e22p9", "pill red", "결국 세금", 760))
pop("#e22l9", T("s09", 0.1)); pop("#e22i9", T("s09", 0.6), 0.4, "scale:0.3"); pop("#e22p9", T("s09", 3.6))
frag("s10", C("e22l10", "tag blue", "③ 조선", 340) + C("e22i10", "ico", "🚢", 470, "font-size:200px") + C("e22p10", "pill blue", "일자리 · 주가", 760))
pop("#e22l10", T("s10", 0.1)); pop("#e22i10", T("s10", 0.5), 0.6, "x:-400"); pop("#e22p10", T("s10", 3.0))
frag("s11", '<div class="vs"><div class="btn blue" id="e22b1">신뢰 확인</div><div class="vsx">vs</div><div class="btn yel2" id="e22b2">한 방 없음</div></div>')
pop("#e22b1", T("s11", 1.4)); pop("#e22b2", T("s11", 2.8))
frag("s12", '<div class="report" id="e22rp"><div class="rh">한 줄 요약</div><div class="rl">❌ 합의 없음</div><div class="rl red">📚 숙제 늘어</div></div>')
pop("#e22rp", T("s12", 0.2), 0.5, "rotation:-12,scale:0.5")
frag("s13", C("e22l13", "tag red", "진짜 시험대 · 1월", 340) + C("e22n13", "big red", "관세 25%?", 500, "font-size:150px") + '<div class="next" id="e22nx">다음 편 ▶ 1월 25일</div>')
pop("#e22l13", T("s13", 0.1)); pop("#e22n13", T("s13", 2.6), 0.4, "scale:2", "power4.out"); pop("#e22nx", T("s13", 4.0), 0.4, "x:300")
frag("s14", '<div class="vs"><div class="btn blue" id="bt1">성과 있다</div><div class="vsx">vs</div><div class="btn yel2" id="bt2">없다</div></div>'
     '<div class="cm" id="e22cm">💬 이번 회담은?</div>' + src("e22nb", "출처: 뉴스핌·이투데이·파이낸셜뉴스(12/19 회담 결과), 파이낸셜뉴스·노컷뉴스(12/16 청와대 발표), 전국매일신문(회담 횟수)"),
     end=TOTAL + 1)
pop("#bt1", T("s14", 0.3)); pop("#bt2", T("s14", 0.7)); pop("#e22cm", T("s14", 1.2)); pop("#e22nb", T("s14", 1.6))
hlpaths = ""
