# 학부모 주간 리포트 예시 3장: 우리(선생님 확인형) / AI 관리형 솔루션(일반형) / 비교표
# 사용: python3 blog/make_weekly_report.py <Pretendard 폰트폴더> <출력폴더>
# 학생 이름·숫자는 모두 예시. AI 버전은 특정 업체 화면이 아니라 흔히 제공하는 항목을 모은 것.
import sys, os, json, subprocess
from PIL import Image
FD, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)
W = 1080

CSS = f"""
@font-face {{ font-family:P; font-weight:400; src:url(file://{FD}/Pretendard-Regular.otf); }}
@font-face {{ font-family:P; font-weight:500; src:url(file://{FD}/Pretendard-Medium.otf); }}
@font-face {{ font-family:P; font-weight:600; src:url(file://{FD}/Pretendard-SemiBold.otf); }}
@font-face {{ font-family:P; font-weight:700; src:url(file://{FD}/Pretendard-Bold.otf); }}
@font-face {{ font-family:P; font-weight:800; src:url(file://{FD}/Pretendard-ExtraBold.otf); }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
body {{ font-family:P; background:#888; word-break:keep-all; }}
.sheet {{ width:{W}px; padding:56px 56px 48px; position:relative; }}
.ours {{ background:#FBF7F0; color:#1B2437; }}
.ai {{ background:#0F1420; color:#E8ECF4; }}
.cmp {{ background:#F6F7F9; color:#1B2437; }}
.tag {{ display:inline-block; font-size:19px; font-weight:700; letter-spacing:2px; padding:8px 16px; border-radius:30px; }}
h1 {{ font-size:50px; font-weight:800; letter-spacing:-1px; margin-top:18px; line-height:1.2; }}
.meta {{ font-size:22px; margin-top:12px; opacity:.75; }}
.row {{ display:flex; gap:16px; }}
.tile {{ flex:1; border-radius:18px; padding:22px 20px; }}
.tile .k {{ font-size:19px; font-weight:600; opacity:.7; }}
.tile .v {{ font-size:40px; font-weight:800; margin-top:6px; letter-spacing:-1px; }}
.tile .s {{ font-size:17px; margin-top:4px; opacity:.7; }}
.box {{ border-radius:20px; padding:26px 28px; margin-top:20px; }}
.bt {{ font-size:25px; font-weight:800; display:flex; align-items:center; gap:10px; }}
.bt .n {{ font-size:15px; font-weight:700; padding:4px 10px; border-radius:8px; }}
table {{ width:100%; border-collapse:collapse; margin-top:14px; font-size:19px; }}
th {{ font-weight:700; padding:10px 6px; text-align:center; font-size:17px; }}
td {{ padding:11px 6px; text-align:center; }}
.note {{ font-size:16px; opacity:.6; margin-top:22px; line-height:1.5; }}
.bar {{ height:14px; border-radius:7px; }}
"""

def shot(name, html):
    hp = os.path.join(OUT, f"_{name}.html")
    open(hp, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{html}</body></html>")
    js = f"""const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage({{ viewport: {{ width: {W}, height: 1000 }}, deviceScaleFactor: 2 }});
await p.goto('file://{hp}'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
await (await p.$('.sheet')).screenshot({{ path: {json.dumps(OUT)} + '/_raw.png' }}); await b.close(); }})();"""
    jp = os.path.join(OUT, "_s.js"); open(jp, "w").write(js)
    subprocess.run(["node", jp], check=True)
    im = Image.open(os.path.join(OUT, "_raw.png")).convert("RGB")
    im.resize((W, round(im.height * W / im.width)), Image.LANCZOS).save(os.path.join(OUT, f"{name}.png"), optimize=True)
    for f in ("_raw.png", "_s.js", f"_{name}.html"): os.remove(os.path.join(OUT, f))

# ───────── 1) 우리 버전: 선생님 확인형 ─────────
NAVY, GOLD, CORAL, LINE, GRAY = "#14213D", "#C9A46A", "#E8664A", "#E5DccB", "#6E7383"
days = [("월 1/4", "13:00", "18:10", "4:40", "○", "영·수"), ("화 1/5", "13:05", "18:00", "4:25", "○", "영·수"),
        ("수 1/6", "13:20", "17:30", "3:40", "△", "수"), ("목 1/7", "13:00", "18:05", "4:35", "○", "영·수"),
        ("금 1/8", "13:00", "17:00", "3:30", "○", "영"), ("토 1/9", "10:00", "12:40", "2:40", "○", "수")]
def mk(ok): return {"○": f"<b style='color:#2E8B57'>○</b>", "△": f"<b style='color:{GOLD}'>△</b>", "×": f"<b style='color:{CORAL}'>×</b>"}[ok]
eng_words = [("1/4", 18), ("1/5", 20), ("1/6", 15), ("1/7", 19), ("1/8", 20), ("1/9", 17)]
ours = f"""<div class='sheet ours'>
<div style='display:flex;justify-content:space-between;align-items:center'>
 <span class='tag' style='background:{NAVY};color:#fff'>퍼펙트 학습관 · 주간 리포트</span>
 <span style='font-size:19px;color:{GRAY};font-weight:600'>2027.01.04(월) ~ 01.09(토) · 1주차</span></div>
<h1>김OO 학생 <span style='color:{GOLD}'>(중2)</span></h1>
<div class='meta'>영어 담당 OOO 선생님 · 수학 담당 OOO 선생님 · 겨울방학 학습관</div>

<div class='row' style='margin-top:30px'>
 <div class='tile' style='background:{NAVY};color:#fff'><div class='k'>출석</div><div class='v'>6 / 6일</div><div class='s'>지각 1회 (수 13:20)</div></div>
 <div class='tile' style='background:#fff;border:1.5px solid {LINE}'><div class='k'>자습 시간</div><div class='v'>23시간 30분</div><div class='s'>목표 24시간 · 98%</div></div>
 <div class='tile' style='background:#fff;border:1.5px solid {LINE}'><div class='k'>숙제 완료</div><div class='v' style='color:#2E8B57'>11 / 12</div><div class='s'>선생님 직접 확인</div></div>
 <div class='tile' style='background:#fff;border:1.5px solid {LINE}'><div class='k'>단어 통과</div><div class='v'>5 / 6회</div><div class='s'>통과 기준 18/20</div></div>
</div>

<div class='box' style='background:#fff;border:1.5px solid {LINE}'>
 <div class='bt'>① 요일별 기록 <span class='n' style='background:#F3EBDD;color:{GRAY}'>입·퇴실은 카톡으로 매일 안내</span></div>
 <table><tr style='border-bottom:2px solid {NAVY}'><th>요일</th><th>입실</th><th>퇴실</th><th>자습</th><th>계획 달성</th><th>확인 과목</th><th>휴대폰 제출</th></tr>
 {''.join(f"<tr style='border-bottom:1px solid {LINE}'><td><b>{d}</b></td><td>{a}</td><td>{b}</td><td>{c}</td><td>{mk(o)}</td><td>{s}</td><td>{mk('○')}</td></tr>" for d,a,b,c,o,s in days)}
 </table>
 <div style='font-size:17px;color:{GRAY};margin-top:10px'>계획 달성 ○ 다 함 · △ 절반 이상 · × 절반 미만 &nbsp;|&nbsp; 자습 시간은 학생 플래너 + 선생님 확인 기준</div>
</div>

<div class='row'>
 <div class='box' style='flex:1;background:#fff;border:1.5px solid {LINE}'>
  <div class='bt'><span style='color:{CORAL}'>●</span> 영어</div>
  <div style='font-size:19px;line-height:1.75;margin-top:12px'>
   <b>수업 진도</b> 기출적중 영문법 2.5 · Ch1 관계사<br>
   <b>숙제</b> 5 / 5 완료 (영작 10문장 포함)<br>
   <b>개념 빈칸 시험</b> 2회 응시 · 2회차 통과<br>
   <b>오답 클리닉</b> 질문 3개 해결<br>
   <span style='color:{GRAY};font-size:17px'>→ what / that 구분, 전치사 + 관계대명사, 계속적 용법</span>
  </div>
  <div style='font-size:17px;font-weight:700;margin-top:14px'>단어 시험 (20문항)</div>
  <div style='display:flex;gap:8px;margin-top:8px;align-items:flex-end;height:90px'>
   {''.join(f"<div style='flex:1;text-align:center'><div style='font-size:14px;font-weight:700'>{s}</div><div style='height:{s*3.3}px;background:{CORAL if s<18 else NAVY};border-radius:6px 6px 0 0'></div><div style='font-size:13px;color:{GRAY}'>{d}</div></div>" for d,s in eng_words)}
  </div>
 </div>
 <div class='box' style='flex:1;background:#fff;border:1.5px solid {LINE}'>
  <div class='bt'><span style='color:{NAVY}'>●</span> 수학</div>
  <div style='font-size:19px;line-height:1.75;margin-top:12px'>
   <b>수업 진도</b> 중2-2 · 삼각형의 성질<br>
   <b>숙제</b> 6 / 7 완료 <span style='color:{CORAL}'>(1/6 1개 미완)</span><br>
   <b>단원 확인 테스트</b> 82점 (지난 단원 74점)<br>
   <b>오답 노트</b> 12문항 중 다시 풀어 9문항 해결<br>
   <span style='color:{GRAY};font-size:17px'>→ 남은 3문항: 이등변삼각형 증명 서술형</span>
  </div>
  <div style='font-size:17px;font-weight:700;margin-top:14px'>오답 해결</div>
  <div style='margin-top:10px;background:#EEE6D6;border-radius:8px;height:22px;overflow:hidden'><div style='width:75%;height:100%;background:{NAVY};color:#fff;font-size:14px;font-weight:700;padding-left:10px;line-height:22px'>9 / 12 해결</div></div>
  <div style='font-size:15px;color:{GRAY};margin-top:8px'>다음 주 클리닉에서 남은 3문항 다시 확인</div>
 </div>
</div>

<div class='box' style='background:#fff;border:1.5px solid {LINE}'>
 <div class='bt'>② 선생님 한마디 <span class='n' style='background:#F3EBDD;color:{GRAY}'>담당 선생님이 직접 작성</span></div>
 <div style='display:flex;gap:18px;margin-top:14px'>
  <div style='flex:1;background:#FBF7F0;border-left:5px solid {CORAL};padding:16px 18px;border-radius:8px;font-size:19px;line-height:1.6'><b>영어</b><br>관계대명사 what과 that을 구분하는 데 처음엔 헷갈려했는데, 금요일 시험에서는 다 맞혔어요. 수요일 단어 시험만 15점이라 다음 주 월요일에 다시 봅니다.</div>
  <div style='flex:1;background:#FBF7F0;border-left:5px solid {NAVY};padding:16px 18px;border-radius:8px;font-size:19px;line-height:1.6'><b>수학</b><br>계산은 빨라졌고 증명 서술형에서 근거를 빠뜨리는 습관이 있어요. 다음 주는 '근거 한 줄 쓰기'를 매일 연습합니다.</div>
 </div>
</div>

<div class='row'>
 <div class='box' style='flex:1.2;background:{NAVY};color:#fff'>
  <div class='bt'>③ 다음 주 목표</div>
  <div style='font-size:19px;line-height:1.9;margin-top:10px'>
   <span style='color:{GOLD};font-weight:800'>01</span> 영어 Ch2 to부정사 · 단어 시험 6회 모두 통과<br>
   <span style='color:{GOLD};font-weight:800'>02</span> 수학 오답 3문항 해결 + 증명 서술형 매일 1문항<br>
   <span style='color:{GOLD};font-weight:800'>03</span> 자습 24시간 · 지각 0회</div>
 </div>
 <div class='box' style='flex:1;background:#fff;border:1.5px solid {LINE}'>
  <div class='bt'>④ 생활</div>
  <div style='font-size:19px;line-height:1.9;margin-top:10px'>휴대폰 제출 6 / 6일<br>상점 +3 (단어 만점 2회, 숙제 완료)<br>벌점 −1 (지각)</div>
 </div>
</div>

<div class='box' style='background:#F3EBDD'>
 <div style='font-size:19px;line-height:1.6'><b>학부모님께</b> &nbsp;수요일 단어 재시험이 있어요. 집에서 단어장 10분만 같이 봐 주시면 큰 도움이 됩니다. 궁금하신 점은 언제든 연락 주세요.</div>
</div>
<div style='display:flex;justify-content:space-between;margin-top:26px;font-size:18px;color:{GRAY};font-weight:600'><span>퍼펙트 학습관 · 에프엠영어독한수학학원</span><span>매주 토요일 발송</span></div>
<div class='note' style='color:{GRAY}'>※ 학생 이름·점수는 예시입니다.</div>
</div>"""
shot("report-ours", ours)

# ───────── 2) AI 관리형 솔루션 (일반형 예시) ─────────
C1, C2, C3, BG2 = "#2EE6D6", "#4C8DFF", "#FFB547", "#182033"
daily = [("월", 5.2, 4.1), ("화", 5.0, 4.2), ("수", 4.6, 3.1), ("목", 5.1, 4.3), ("금", 4.4, 3.4), ("토", 3.0, 2.4)]
heat = [[.8, .9, .7, .5, .6, .8], [.9, .8, .4, .3, .7, .9], [.6, .5, .3, .2, .4, .5], [.9, .9, .8, .7, .8, .0], [.8, .7, .6, .5, .6, .0], [.0, .0, .0, .0, .0, .7]]
hours = ["13시", "14시", "15시", "16시", "17시", "10시*"]
def hc(v): return "#1E2638" if v == 0 else f"rgba(46,230,214,{0.15+v*0.85:.2f})"
ai = f"""<div class='sheet ai'>
<div style='display:flex;justify-content:space-between;align-items:center'>
 <span class='tag' style='background:{BG2};color:{C1};border:1px solid {C1}'>AI 학습관리 · WEEKLY REPORT</span>
 <span style='font-size:19px;opacity:.6;font-weight:600'>2027.01.04 ~ 01.09 · 자동 생성</span></div>
<h1>김OO <span style='color:{C1}'>Lv.6</span> <span style='font-size:26px;opacity:.7;font-weight:600'>지난주보다 레벨 UP!</span></h1>
<div class='meta'>좌석 12번 · 태블릿 + 카메라 기록 기준</div>

<div class='row' style='margin-top:30px'>
 {''.join(f"<div class='tile' style='background:{BG2};border:1px solid #26314A'><div class='k'>{k}</div><div class='v' style='color:{c}'>{v}</div><div class='s'>{s}</div></div>" for k,v,s,c in [
   ('순공시간','23h 12m','지난주 대비 ▲7%',C1), ('몰입도 (OTR)','82%','센터 평균 74%',C2), ('효과적 학습시간','19h 04m','EST 지표',C1), ('계획 달성률','76%','26개 중 20개',C3)])}
</div>

<div class='box' style='background:{BG2};border:1px solid #26314A'>
 <div class='bt'>요일별 체류 vs 순공 <span class='n' style='background:#26314A;color:#9AA6BF'>시간</span></div>
 <div style='display:flex;gap:22px;align-items:flex-end;height:200px;margin-top:18px'>
 {''.join(f"<div style='flex:1;display:flex;flex-direction:column;align-items:center'><div style='display:flex;gap:6px;align-items:flex-end;height:170px'><div style='width:30px;height:{a*30}px;background:#34405C;border-radius:6px 6px 0 0'></div><div style='width:30px;height:{b*30}px;background:{C1};border-radius:6px 6px 0 0'></div></div><div style='font-size:16px;margin-top:6px;opacity:.7'>{d}</div></div>" for d,a,b in daily)}
 </div>
 <div style='font-size:16px;opacity:.6;margin-top:8px'>■ 회색 체류시간 &nbsp; ■ 청록 순공시간 (졸음·자리비움 제외)</div>
</div>

<div class='row'>
 <div class='box' style='flex:1.25;background:{BG2};border:1px solid #26314A'>
  <div class='bt'>시간대별 집중도</div>
  <table style='margin-top:12px'><tr><th></th>{''.join(f"<th style='opacity:.6'>{d}</th>" for d,_,_ in daily)}</tr>
  {''.join(f"<tr><td style='font-size:14px;opacity:.6'>{hours[i]}</td>" + ''.join(f"<td style='padding:3px'><div style='height:30px;border-radius:6px;background:{hc(heat[i][j])}'></div></td>" for j in range(6)) + "</tr>" for i in range(6))}
  </table>
  <div style='font-size:15px;opacity:.6;margin-top:6px'>* 토요일 오전 · 진할수록 집중</div>
 </div>
 <div class='box' style='flex:1;background:{BG2};border:1px solid #26314A'>
  <div class='bt'>과목별 비중</div>
  <div style='display:flex;align-items:center;gap:20px;margin-top:16px'>
   <div style='width:150px;height:150px;border-radius:50%;background:conic-gradient({C1} 0 42%, {C2} 42% 73%, {C3} 73% 88%, #4A5570 88% 100%);display:flex;align-items:center;justify-content:center'><div style='width:84px;height:84px;border-radius:50%;background:{BG2};display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:800'>23h</div></div>
   <div style='font-size:18px;line-height:1.9'><span style='color:{C1}'>●</span> 수학 42%<br><span style='color:{C2}'>●</span> 영어 31%<br><span style='color:{C3}'>●</span> 국어 15%<br><span style='color:#8A94AD'>●</span> 기타 12%</div>
  </div>
 </div>
</div>

<div class='box' style='background:{BG2};border:1px solid #26314A'>
 <div class='bt'>이탈 감지 <span class='n' style='background:#3A2430;color:#FF8A8A'>카메라 자동</span></div>
 <div class='row' style='margin-top:14px'>
  {''.join(f"<div style='flex:1;background:#121A2A;border-radius:14px;padding:16px 18px'><div style='font-size:17px;opacity:.7'>{k}</div><div style='font-size:32px;font-weight:800;color:{c};margin-top:4px'>{v}</div><div style='font-size:15px;opacity:.6'>{s}</div></div>" for k,v,s,c in [
    ('자리 비움','14회','평균 6분','#FF8A8A'), ('졸음 감지','5회','수 15시대 집중','#FFB547'), ('자세 흐트러짐','9회','알림 후 복귀','#9AA6BF'), ('휴대폰 사용','0회','방해 차단 ON',C1)])}
 </div>
</div>

<div class='row'>
 <div class='box' style='flex:1;background:{BG2};border:1px solid #26314A'>
  <div class='bt'>순공 랭킹</div>
  <div style='font-size:54px;font-weight:800;color:{C3};margin-top:8px'>4<span style='font-size:24px;opacity:.7'> / 23명</span></div>
  <div style='font-size:16px;opacity:.6'>지난주 7위 → 3계단 상승</div>
 </div>
 <div class='box' style='flex:1.6;background:linear-gradient(135deg,#123A44,#18243C);border:1px solid {C1}'>
  <div class='bt' style='color:{C1}'>AI 코멘트 <span class='n' style='background:#0F2A33;color:{C1}'>자동 생성</span></div>
  <div style='font-size:18px;line-height:1.65;margin-top:10px'>이번 주 순공시간이 7% 늘었어요. 수요일 오후 3~4시 집중도가 떨어지는 패턴이 반복되니 이 시간에 쉬운 과목을 배치해 보세요.</div>
  <div style='font-size:16px;margin-top:10px;color:#FFB547'>⚠ 주의 신호: 수요일 오후 저집중 2주 연속</div>
 </div>
</div>
<div style='display:flex;justify-content:space-between;margin-top:26px;font-size:18px;opacity:.55;font-weight:600'><span>AI 관리형 학습관 · 매주 자동 발송</span><span>학부모 앱 알림</span></div>
<div class='note'>※ 특정 업체 화면이 아니라, AI 관리형 솔루션들이 흔히 제공하는 항목을 모아 만든 예시입니다. 학생 이름·숫자는 예시.</div>
</div>"""
shot("report-ai", ai)

# ───────── 3) 비교표 ─────────
Y, N, P = "<b style='color:#2E8B57'>○</b>", "<b style='color:#C0392B'>×</b>", "<b style='color:#C9A46A'>△</b>"
rows = [
 ("기록 방식", "학생 플래너 + 선생님 확인 (손으로)", "태블릿·카메라 자동"),
 ("출결 알림", f"{Y} 카톡 (직접 발송)", f"{Y} 자동"),
 ("공부 시간", f"{P} 자습 시간 (자기 기록 + 확인)", f"{Y} 순공시간 자동 측정"),
 ("집중도 · 졸음 · 자리 비움", f"{N} 측정 불가", f"{Y} 카메라 자동 감지"),
 ("시간대별 · 과목별 그래프", f"{N}", f"{Y}"),
 ("계획 달성", f"{Y} 선생님이 ○△× 확인", f"{Y} 체크 수로 자동 계산"),
 ("숙제 완료 확인", f"{Y} 수업 선생님이 직접", f"{N} 내용은 모름"),
 ("단어 · 개념 시험 점수", f"{Y} 매일 시험 · 통과 기준", f"{N}"),
 ("오답 해결 · 질문", f"{Y} 바로 옆 선생님에게", f"{N}"),
 ("학교 시험 · 진도 연계", f"{Y} 학교별 분석 · 적중 자료", f"{N}"),
 ("선생님 코멘트", f"{Y} 담당 선생님이 직접 작성", f"{P} AI 자동 문장"),
 ("랭킹 · 동기 부여", f"{P} 벽 게시판 · 상벌점", f"{Y} 화면 리더보드"),
 ("필요한 것", "학원 태블릿 · 상주 책임자 · 매일 기록 담당자", "기기 · 카메라 · 모니터 + 이용료"),
]
cmp = f"""<div class='sheet cmp'>
<span class='tag' style='background:#14213D;color:#fff'>주간 리포트 비교</span>
<h1>무엇을 보여 줄 수 있나</h1>
<div class='meta'>왼쪽: 우리가 지금 바로 할 수 있는 것 · 오른쪽: AI 관리형 솔루션(유료)</div>
<div class='box' style='background:#fff;border:1.5px solid #E2E5EA;padding:12px 24px'>
<table style='font-size:20px'><tr style='border-bottom:2px solid #14213D'><th style='text-align:left;width:30%'>항목</th><th style='color:#E8664A'>우리 (선생님 확인형)</th><th style='color:#2B7FD9'>AI 관리형 솔루션</th></tr>
{''.join(f"<tr style='border-bottom:1px solid #E9ECF0'><td style='text-align:left;font-weight:700'>{a}</td><td>{b}</td><td>{c}</td></tr>" for a,b,c in rows)}
</table></div>
<div class='row' style='margin-top:6px'>
 <div class='box' style='flex:1;background:#14213D;color:#fff'><div style='font-size:19px;color:#E3CA9A;font-weight:700'>AI 솔루션이 보여 주는 것</div><div style='font-size:30px;font-weight:800;margin-top:8px;line-height:1.3'>"얼마나 집중해서<br>앉아 있었나"</div></div>
 <div class='box' style='flex:1;background:#E8664A;color:#fff'><div style='font-size:19px;font-weight:700;opacity:.9'>우리가 보여 줄 수 있는 것</div><div style='font-size:30px;font-weight:800;margin-top:8px;line-height:1.3'>"무엇을 해냈고<br>무엇이 남았나"</div></div>
</div>
<div class='box' style='background:#fff;border:1.5px solid #E2E5EA'>
 <div class='bt'>우리 버전을 제대로 하려면</div>
 <div style='font-size:19px;line-height:1.85;margin-top:8px'>
 1. 운영 시간 내내 <b>책임자 상주</b> · 기록 담당자 따로 (수업 중인 강사에게 맡기지 않기)<br>
 2. 입·퇴실 카톡은 <b>그날 바로</b> (몰아서 보내면 신뢰가 떨어져요)<br>
 3. 숙제·단어·오답은 <b>매일 같은 칸</b>에 기록 → 토요일에 옮기기만<br>
 4. 선생님 한마디는 <b>과목 담당이 직접</b>, 2~3문장 · 구체적인 장면 하나<br>
 5. 매주 <b>토요일 같은 시간</b> 발송 · 빠지는 주가 없게<br>
 6. 홍보에서 '집중도 측정·AI 감지'는 쓰지 않기 (없는 기능)</div>
</div>
<div class='note' style='color:#6E7383'>※ AI 쪽 항목은 공개된 솔루션 소개를 바탕으로 일반화한 것입니다.</div>
</div>"""
shot("report-compare", cmp)

# ───────── 4) 운영표 양식 (수학 원장님이 채울 빈칸) ─────────
slots = ["오전 9~12시 (방학)", "오후 1~3시 (방학)", "오후 3~6시", "오후 6~8시", "오후 8~10시"]
dd = ["월", "화", "수", "목", "금", "토"]
cell = "<td style='border:1.5px solid #D9DDE3;height:74px;background:#fff'></td>"
staff = f"""<div class='sheet cmp'>
<span class='tag' style='background:#14213D;color:#fff'>퍼펙트 학습관 · 운영표</span>
<h1>누가, 언제 계시나요?</h1>
<div class='meta'>칸마다 학습관에 계실 분 이름을 적어 주세요 · 수업 중인 선생님은 빼고</div>
<div class='box' style='background:#fff;border:1.5px solid #E2E5EA;padding:18px 20px'>
<div class='bt'>① 요일·시간별 상주 책임자</div>
<table style='margin-top:12px;font-size:18px'><tr><th style='width:22%'></th>{''.join(f"<th style='font-size:20px'>{d}</th>" for d in dd)}</tr>
{''.join(f"<tr><td style='font-weight:700;font-size:17px;text-align:left;padding-left:4px'>{t}</td>{cell*6}</tr>" for t in slots)}
</table></div>
<div class='box' style='background:#fff;border:1.5px solid #E2E5EA'>
<div class='bt'>② 맡는 사람</div>
<table style='margin-top:10px;font-size:19px'>
<tr style='border-bottom:2px solid #14213D'><th style='text-align:left;width:34%'>할 일</th><th style='width:22%'>담당</th><th style='text-align:left'>방법 · 시간</th></tr>
{''.join(f"<tr style='border-bottom:1px solid #E9ECF0'><td style='text-align:left;font-weight:700;padding:16px 6px'>{a}<div style='font-size:15px;font-weight:400;color:#6E7383;margin-top:3px'>{b}</div></td><td></td><td></td></tr>" for a,b in [
 ('출결 기록 · 입퇴실 알림','그날 바로 학부모님께'),
 ('과제 확인 기록','무엇을, 어디에 적는지'),
 ('질문 받기 · 모아 두기','질문지 → 책임자 책상 · 교실로 찾아가지 않기'),
 ('수학 질문 시간','몇 시에, 누가 학습관으로 오는지'),
 ('영어 질문 시간','수업 사이·끝난 뒤 · 영어 등록생 먼저'),
 ('국어','커리큘럼 · 담당자 정해지기 전엔 안내하지 않기'),
 ('주간 리포트 작성 · 발송','요일 · 시간 · 방법'),
 ('태블릿 관리','충전 · 보관 · 분실 · 결제 차단')])}
</table></div>
<div class='note' style='color:#6E7383'>※ 질문은 학생이 교실을 찾아다니지 않고, 정해진 질문 시간에 선생님이 학습관으로 옵니다.<br>※ 이 표가 다 채워지면 학부모님께 "우리 아이는 누가 봐 주나요?"에 바로 답할 수 있어요.</div>
</div>"""
shot("staff-plan", staff)
print("done")
