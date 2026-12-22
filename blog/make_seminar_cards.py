# 학부모 설명회 블로그 카드 8장 (1080x1350, HTML → Playwright 캡처).
# 사용: python3 blog/make_seminar_cards.py <폰트폴더(Pretendard otf + nanum-myeongjo woff2)> <출력폴더>
# 교육청 기준: 무료 혜택·기념품·선착순·조기마감·성적 보장 표현 쓰지 않음.
# 입시 숫자는 확정된 것만(내신 5등급 비율, 선택과목 폐지, 통합사회·통합과학). 문항 수·시간은 넣지 않음.
import sys, os, json, subprocess
from PIL import Image
FD, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
os.makedirs(OUT, exist_ok=True)

S2 = ("1월 3일 (일)", "오후 4시 30분")   # 시간 확정되면 여기만 바꾸기
S1 = ("12월 26일 (토)", "오전 11시")
PHONE = "010-3815-2224"
ADDR = "울산 남구 옥현로46번길 5-3, 2층"
ACAD = "에프엠영어독한수학학원"

CSS = f"""
@font-face {{ font-family: P; font-weight: 400; src: url(file://{FD}/Pretendard-Regular.otf); }}
@font-face {{ font-family: P; font-weight: 500; src: url(file://{FD}/Pretendard-Medium.otf); }}
@font-face {{ font-family: P; font-weight: 600; src: url(file://{FD}/Pretendard-SemiBold.otf); }}
@font-face {{ font-family: P; font-weight: 700; src: url(file://{FD}/Pretendard-Bold.otf); }}
@font-face {{ font-family: P; font-weight: 800; src: url(file://{FD}/Pretendard-ExtraBold.otf); }}
@font-face {{ font-family: P; font-weight: 900; src: url(file://{FD}/Pretendard-Black.otf); }}
@font-face {{ font-family: M; font-weight: 400; src: url(file://{FD}/nanum-myeongjo-korean-400-normal.woff2); }}
@font-face {{ font-family: M; font-weight: 700; src: url(file://{FD}/nanum-myeongjo-korean-700-normal.woff2); }}
@font-face {{ font-family: M; font-weight: 800; src: url(file://{FD}/nanum-myeongjo-korean-800-normal.woff2); }}
:root {{ --navy:#14213D; --navy2:#1F2E52; --ink:#1B2437; --cream:#F7F1E6; --cream2:#EFE5D3; --gold:#C9A46A; --gold2:#E3CA9A; --coral:#E8664A; --gray:#6E7383; --line:#E2D6C0; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
body {{ font-family:P, sans-serif; background:#888; word-break:keep-all; }}
.card {{ width:1080px; height:1350px; position:relative; overflow:hidden; padding:84px 80px; }}
.dark {{ background: radial-gradient(1200px 900px at 85% -10%, #2A3B66 0%, var(--navy) 55%, #0E172C 100%); color:#fff; }}
.light {{ background: linear-gradient(180deg, #FBF7F0 0%, var(--cream) 100%); color:var(--ink); }}
.frame {{ position:absolute; inset:34px; border:1.5px solid rgba(201,164,106,.55); border-radius:6px; pointer-events:none; }}
.light .frame {{ border-color: rgba(201,164,106,.7); }}
.kicker {{ font-size:22px; letter-spacing:6px; color:var(--gold); font-weight:700; }}
.kicker .dot {{ display:inline-block; width:44px; height:1.5px; background:var(--gold); vertical-align:middle; margin:0 16px 4px 0; }}
.h1 {{ font-family:M; font-weight:800; font-size:92px; line-height:1.18; letter-spacing:-2px; }}
.h2 {{ font-family:M; font-weight:800; font-size:64px; line-height:1.25; letter-spacing:-1px; }}
.gold {{ color:var(--gold); }} .goldbg {{ background:var(--gold); }}
.sub {{ font-size:30px; line-height:1.6; color:var(--gray); font-weight:500; }}
.dark .sub {{ color:rgba(255,255,255,.72); }}
.foot {{ position:absolute; left:80px; right:80px; bottom:66px; display:flex; justify-content:space-between; font-size:21px; letter-spacing:1px; color:var(--gray); font-weight:600; }}
.dark .foot {{ color:rgba(255,255,255,.55); }}
.pg {{ font-family:M; font-weight:700; color:var(--gold); }}
.big2028 {{ position:absolute; right:-30px; top:250px; font-family:M; font-weight:800; font-size:430px; color:rgba(255,255,255,.045); letter-spacing:-20px; }}
.chip {{ display:flex; align-items:center; gap:22px; padding:26px 32px; border-radius:18px; }}
.chip .n {{ font-family:M; font-weight:800; font-size:26px; color:var(--gold); width:56px; }}
.chip .d {{ font-size:40px; font-weight:800; letter-spacing:-.5px; }}
.chip .t {{ margin-left:auto; font-size:28px; font-weight:700; }}
.panel {{ background:#fff; border:1.5px solid var(--line); border-radius:22px; box-shadow:0 18px 40px rgba(20,33,61,.07); }}
.dark .panel {{ background:rgba(255,255,255,.06); border-color:rgba(255,255,255,.14); box-shadow:none; }}
table.cmp {{ width:100%; border-collapse:separate; border-spacing:0; font-size:25px; }}
table.cmp th {{ font-size:22px; font-weight:700; letter-spacing:1px; padding:20px 18px; text-align:left; color:var(--gray); border-bottom:2px solid var(--ink); }}
table.cmp th.new {{ color:var(--coral); }}
table.cmp td {{ padding:31px 18px; vertical-align:top; border-bottom:1px solid var(--line); line-height:1.45; }}
table.cmp td.k {{ font-weight:800; width:190px; color:var(--ink); }}
table.cmp td.o {{ color:var(--gray); width:300px; }}
table.cmp td.nw {{ font-weight:700; color:var(--ink); }}
table.cmp td.nw b {{ color:var(--coral); }}
.num {{ font-family:M; font-weight:800; }}
"""

def foot(n, dark):
    return f"<div class='foot'><span>{ACAD} · 학부모 설명회</span><span class='pg'>{n:02d} / 08</span></div>"

def chips(dark=True):
    bg1 = "background:linear-gradient(135deg,#C9A46A,#B48C50);color:#14213D" if dark else "background:var(--navy);color:#fff"
    bg2 = "background:rgba(255,255,255,.08);border:1.5px solid rgba(201,164,106,.6);color:#fff" if dark else "background:#fff;border:1.5px solid var(--gold);color:var(--ink)"
    n1 = "color:#14213D" if dark else ""
    return f"""<div class='chip' style='{bg1}'><span class='n' style='{n1}'>1차</span><span class='d'>{S1[0]}</span><span class='t'>{S1[1]}</span></div>
<div class='chip' style='{bg2};margin-top:18px'><span class='n'>2차</span><span class='d'>{S2[0]}</span><span class='t'>{S2[1]}</span></div>"""

cards = []
# 1 표지
cards.append(f"""<div class='card dark'><div class='frame'></div><div class='big2028'>2028</div>
<div class='kicker'><span class='dot'></span>PARENT SEMINAR · 학부모 설명회</div>
<div class='h1' style='margin-top:70px'>바뀐 입시,<br>지금 만드는<br><span class='gold'>공부 습관</span></div>
<div class='sub' style='margin-top:44px;font-size:31px'>2028 대입 개편 핵심 정리 · 퍼펙트 학습관 운영 계획<br>학습 플래너 앱 시연까지, 한 자리에서 설명드립니다.</div>
<div style='position:absolute;left:80px;right:80px;bottom:150px'>{chips(True)}</div>
{foot(1, True)}</div>""")

# 2 일정·장소
cards.append(f"""<div class='card light'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>SCHEDULE</div>
<div class='h2' style='margin-top:30px'>설명회 안내</div>
<div class='sub' style='margin-top:14px'>두 번 모두 같은 내용이에요. 편한 날 한 번 오시면 됩니다.</div>
<div style='margin-top:54px'>{chips(False)}</div>
<div class='panel' style='margin-top:54px;padding:30px 44px'>
 {''.join(f"<div style='display:flex;gap:30px;padding:34px 0;{'border-top:1px solid var(--line);' if i else ''}'><div style='width:110px;font-weight:800;color:var(--gold);font-size:26px;letter-spacing:2px'>{k}</div><div style='font-size:29px;font-weight:{w};line-height:1.45'>{v}</div></div>" for i,(k,v,w) in enumerate([
   ('장소', f'{ACAD}<br><span style="font-size:25px;color:var(--gray);font-weight:500">{ADDR}</span>', 700),
   ('대상', '초·중·고 학부모님 누구나<br><span style="font-size:25px;color:var(--gray);font-weight:500">영어·수학 수강생 학부모님도 환영합니다</span>', 700),
   ('예약', f'<span class="num" style="font-size:40px">{PHONE}</span><br><span style="font-size:25px;color:var(--gray);font-weight:500">좌석 준비를 위해 미리 연락 부탁드려요</span>', 700)]))}
</div>
{foot(2, False)}</div>""")

# 3 입시 한눈에
rows = [("교육과정", "2015 개정", "<b>2022 개정</b><br>고교학점제 전면 시행"),
        ("수능 국어·수학", "공통 + 선택과목<br>(선택에 따른 유불리)", "<b>선택과목 폐지</b><br>모두 같은 시험 (통합형)"),
        ("수능 탐구", "사회·과학 중<br>2과목 선택", "<b>통합사회 + 통합과학</b><br>문·이과 구분 없이 모두 응시"),
        ("고교 내신", "9등급 상대평가<br>1등급 상위 4%", "<b>5등급</b> + 성취도 A~E 함께 기재<br>1등급 상위 10%"),
        ("수능 등급", "국·수·탐 상대평가 9등급<br>영어·한국사 절대평가", "현행 유지")]
cards.append(f"""<div class='card light'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>WHAT CHANGES</div>
<div class='h2' style='margin-top:30px'>입시, 무엇이 바뀌나요</div>
<div class='sub' style='margin-top:14px'>2028학년도부터 적용 · 이제 고등학교에 가는 학생은 모두 이 제도로 준비해요.</div>
<div class='panel' style='margin-top:44px;padding:20px 34px 10px'>
<table class='cmp'><tr><th>구분</th><th>기존 (~2027학년도)</th><th class='new'>2028학년도부터</th></tr>
{''.join(f"<tr><td class='k'>{a}</td><td class='o'>{b}</td><td class='nw'>{c}</td></tr>" for a,b,c in rows)}
</table></div>
<div style='margin-top:34px;font-size:27px;font-weight:700;line-height:1.6'><span class='gold'>핵심 두 가지</span> &nbsp;수능은 <span style='color:var(--coral)'>통합형 출제</span>, 내신은 <span style='color:var(--coral)'>9등급 → 5등급</span>.</div>
{foot(3, False)}</div>""")

# 4 내신 5등급
g9 = [4,7,12,17,20,17,12,7,4]; g5 = [10,24,32,24,10]
def bar(vals, hi):
    return "".join(f"<div style='flex:{v};height:96px;display:flex;flex-direction:column;align-items:center;justify-content:center;background:{'linear-gradient(135deg,#C9A46A,#B48C50)' if i < hi else ('rgba(255,255,255,'+str(.16-i*0.012)+')')};color:{'#14213D' if i < hi else '#fff'};border-right:2px solid #14213D'><div style='font-size:{22 if len(vals)>5 else 26}px;font-weight:800'>{i+1}</div><div style='font-size:{17 if len(vals)>5 else 21}px;opacity:.85'>{v}%</div></div>" for i,v in enumerate(vals))
cards.append(f"""<div class='card dark'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>SCHOOL GRADES</div>
<div class='h2' style='margin-top:30px'>내신 1등급,<br><span class='gold'>4% → 10%</span></div>
<div class='sub' style='margin-top:20px'>등급 숫자만으로는 최상위권이 잘 구별되지 않게 됩니다.</div>
<div style='margin-top:56px;font-size:24px;font-weight:700;color:rgba(255,255,255,.75)'>기존 9등급제</div>
<div style='display:flex;margin-top:14px;border-radius:14px;overflow:hidden'>{bar(g9,1)}</div>
<div style='margin-top:40px;font-size:24px;font-weight:700;color:var(--gold2)'>2028 5등급제</div>
<div style='display:flex;margin-top:14px;border-radius:14px;overflow:hidden'>{bar(g5,1)}</div>
<div style='margin-top:22px;font-size:23px;color:rgba(255,255,255,.6)'>기존 2등급까지(누적 11%) ≈ 새 1등급(10%)</div>
<div style='display:flex;gap:22px;margin-top:52px'>
 {''.join(f"<div class='panel' style='flex:1;padding:32px 30px'><div style='font-family:M;font-weight:800;font-size:30px;color:var(--gold)'>{a}</div><div style='font-size:28px;font-weight:800;margin-top:12px;line-height:1.35'>{b}</div><div style='font-size:22px;margin-top:12px;color:rgba(255,255,255,.65);line-height:1.5'>{c}</div></div>" for a,b,c in [('01','원점수 · 세특','등급이 같아도 원점수와 과목별 기록이 당락을 가릅니다'),('02','수능 최저','줄어든 내신 변별력을 수능이 보완하는 흐름')])}
</div>
{foot(4, True)}</div>""")

# 5 대비 방향
st = [("고1 공통과목이 곧 수능 범위", "통합사회·통합과학 둘 다 필수 응시",
       "과목당 25문항 · 40분으로 늘어나요", "고1 내신 = 수능 준비, 개념·자료 해석 중심으로"),
      ("국어·수학, 모두 같은 시험", "선택과목 폐지, 같은 범위로 전원 경쟁",
       "수학은 대수 · 미적분Ⅰ · 확률과 통계", "자연계 지망생도 확률과 통계를 미리"),
      ("내신 1등급 + 수능 최저 함께", "5등급제에서 2등급은 누적 34%까지",
       "줄어든 내신 변별력은 수능 최저가 보완", "주요 과목 1등급 유지 + 수능 준비 병행"),
      ("진로에 맞는 과목 · 세특 설계", "미적분Ⅱ·기하는 수능에서 빠지지만",
       "이공계 대학은 고교 이수 여부를 봐요", "목표 대학 권장과목 + 수업 속 활동을 세특으로")]
cards.append(f"""<div class='card light'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>STRATEGY</div>
<div class='h2' style='margin-top:30px'>그래서, 이렇게 준비합니다</div>
<div class='sub' style='margin-top:12px'>바뀐 제도에서 꼭 챙겨야 할 네 가지</div>
<div style='margin-top:40px;display:grid;grid-template-columns:1fr 1fr;gap:22px'>
{''.join(f"""<div class='panel' style='padding:34px 32px 30px;display:flex;flex-direction:column'>
 <div class='num' style='font-size:52px;color:var(--gold);line-height:1'>{i+1:02d}</div>
 <div style='font-size:31px;font-weight:800;letter-spacing:-.5px;margin-top:18px;line-height:1.3'>{a}</div>
 <div style='margin-top:18px;font-size:23px;color:var(--gray);line-height:1.6'>· {b}<br>· {c}</div>
 <div style='margin-top:auto;padding-top:22px'><div style='border-top:1px solid var(--line);padding-top:18px;font-size:22px;font-weight:700;color:var(--ink);line-height:1.5'><span style='color:var(--coral)'>▶</span> {d}</div></div>
</div>""" for i,(a,b,c,d) in enumerate(st))}
</div>
<div style='margin-top:28px;font-size:23px;color:var(--gray)'>학년별 · 목표별 자세한 전략은 설명회에서 직접 말씀드립니다.</div>
{foot(5, False)}</div>""")

# 6 퍼펙트 학습관
sys3 = [("스스로 학습 스케줄링", "계획부터 실천까지,<br>자기주도 학습 로드맵"),
        ("목표별 공부량 설정", "학생 목표와 역량에 맞춘<br>하루 공부량"),
        ("매일 체크 & 점검", "그날의 성취를 스스로 확인,<br>선생님이 함께 점검")]
cards.append(f"""<div class='card dark'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>PERFECT STUDY HALL</div>
<div class='h2' style='margin-top:30px'>퍼펙트 학습관</div>
<div class='sub' style='margin-top:16px'>학원 안 자습실을 <span style='color:#fff;font-weight:700'>관리형 학습관</span>으로 운영합니다.</div>
<div style='display:flex;align-items:center;gap:18px;margin-top:80px'>
 <div class='panel' style='flex:1;padding:30px 20px;text-align:center'><div style='font-size:21px;color:var(--gold2);font-weight:700;letter-spacing:2px'>CLASS</div><div style='font-size:29px;font-weight:800;margin-top:10px;line-height:1.35'>전문 학원<br>수업 지도</div></div>
 <div class='num' style='font-size:56px;color:var(--gold)'>+</div>
 <div class='panel' style='flex:1;padding:30px 20px;text-align:center'><div style='font-size:21px;color:var(--gold2);font-weight:700;letter-spacing:2px'>SELF STUDY</div><div style='font-size:29px;font-weight:800;margin-top:10px;line-height:1.35'>관리형<br>자습</div></div>
 <div class='num' style='font-size:56px;color:var(--gold)'>=</div>
 <div style='flex:1.15;padding:30px 20px;text-align:center;border-radius:22px;background:linear-gradient(135deg,#C9A46A,#B48C50);color:#14213D'><div style='font-size:21px;font-weight:800;letter-spacing:2px'>HABIT</div><div style='font-size:29px;font-weight:900;margin-top:10px;line-height:1.35'>스스로 공부하는<br>습관</div></div>
</div>
<div style='margin-top:96px;font-size:24px;font-weight:700;color:var(--gold2);letter-spacing:3px'>3가지 운영 시스템</div>
<div style='display:flex;gap:20px;margin-top:20px'>
{''.join(f"<div class='panel' style='flex:1;padding:44px 28px 48px'><div class='num' style='font-size:40px;color:var(--gold)'>{i+1:02d}</div><div style='font-size:28px;font-weight:800;margin-top:14px;line-height:1.3'>{a}</div><div style='font-size:21px;color:rgba(255,255,255,.66);margin-top:14px;line-height:1.55'>{b}</div></div>" for i,(a,b) in enumerate(sys3))}
</div>
<div style='margin-top:56px;display:flex;align-items:center;justify-content:space-between;padding:30px 40px;border:1.5px solid rgba(201,164,106,.6);border-radius:20px'>
 <div style='font-size:28px;font-weight:800'>수업 <span class='gold'>→</span> 자습 <span class='gold'>→</span> 점검, 한 공간에서</div>
 <div style='font-size:22px;color:rgba(255,255,255,.7);text-align:right;line-height:1.5'>방학 중 오전 9시부터<br>학기 중 오후 3시부터</div></div>
{foot(6, True)}</div>""")

# 7 학습 플래너 앱
todo = [("영어 단어 50개 암기", True), ("수학 개념 2단원 복습", True), ("영어 어법 워크북 p.24~27", False), ("수학 오답 5문제 다시 풀기", False)]
phone = f"""<div style='width:380px;height:760px;border-radius:56px;background:#0E172C;padding:16px;box-shadow:0 40px 80px rgba(20,33,61,.35), inset 0 0 0 2px #2A3B66'>
<div style='width:100%;height:100%;border-radius:42px;background:#FBF7F0;overflow:hidden;position:relative'>
 <div style='width:120px;height:30px;background:#0E172C;border-radius:0 0 18px 18px;margin:0 auto'></div>
 <div style='padding:22px 26px'>
  <div style='font-size:15px;color:var(--gray);font-weight:600'>오늘의 학습 플래너</div>
  <div style='font-size:26px;font-weight:800;margin-top:4px'>12월 26일 토요일</div>
  <div style='margin-top:18px;background:var(--navy);color:#fff;border-radius:18px;padding:18px 20px'>
   <div style='font-size:14px;opacity:.7'>오늘 목표 공부량</div>
   <div style='display:flex;align-items:baseline;gap:6px;margin-top:4px'><span class='num' style='font-size:38px;color:var(--gold2)'>3h 20m</span><span style='font-size:15px;opacity:.7'>/ 5h</span></div>
   <div style='height:8px;background:rgba(255,255,255,.15);border-radius:4px;margin-top:10px'><div style='width:66%;height:100%;background:var(--gold);border-radius:4px'></div></div>
  </div>
  <div style='font-size:15px;font-weight:800;margin-top:22px;color:var(--ink)'>오늘 할 일</div>
  {''.join(f"<div style='display:flex;align-items:center;gap:12px;background:#fff;border:1px solid var(--line);border-radius:14px;padding:13px 14px;margin-top:9px'><div style='width:22px;height:22px;border-radius:7px;{'background:var(--gold)' if ok else 'border:2px solid #C9C2B4'};color:#fff;font-size:15px;display:flex;align-items:center;justify-content:center;font-weight:900'>{'✓' if ok else ''}</div><div style='font-size:15.5px;font-weight:600;{'color:var(--gray);text-decoration:line-through' if ok else ''}'>{t}</div></div>" for t,ok in todo)}
  <div style='font-size:15px;font-weight:800;margin-top:20px'>이번 주</div>
  <div style='display:flex;gap:7px;margin-top:10px'>{''.join(f"<div style='flex:1;text-align:center'><div style='height:{h}px;background:{'var(--gold)' if i==5 else 'var(--navy2)'};border-radius:6px;margin-top:{60-h}px'></div><div style='font-size:12px;color:var(--gray);margin-top:5px'>{d}</div></div>" for i,(d,h) in enumerate(zip('월화수목금토일',[40,52,34,58,46,44,8])))}</div>
 </div></div></div>"""
feat = [("주간 플래너 & 일일 체크리스트", "스스로 계획을 세우고 매일 체크"), ("목표별 공부량 관리", "학생마다 다른 목표, 다른 공부량"),
        ("진행 상황 바로 확인", "오늘 공부와 과제를 그때그때 점검"), ("수준별 교재 연동", "학생 수준에 맞춘 문제·교재")]
cards.append(f"""<div class='card light'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>PLANNER APP</div>
<div class='h2' style='margin-top:30px'>학습 플래너 앱</div>
<div class='sub' style='margin-top:14px'>설명회에서 실제 화면으로 시연해 드려요.</div>
<div style='display:flex;gap:50px;margin-top:50px;align-items:center'>
 <div>{phone}</div>
 <div style='flex:1;display:flex;flex-direction:column;gap:30px'>
 {''.join(f"<div><div style='display:flex;align-items:center;gap:14px'><div style='width:12px;height:12px;background:var(--gold);transform:rotate(45deg)'></div><div style='font-size:29px;font-weight:800;letter-spacing:-.5px;line-height:1.3'>{a}</div></div><div style='font-size:23px;color:var(--gray);margin:8px 0 0 26px;line-height:1.5'>{b}</div></div>" for a,b in feat)}
 </div></div>
<div style='position:absolute;left:80px;bottom:120px;font-size:19px;color:var(--gray)'>* 화면은 이해를 돕기 위한 예시입니다.</div>
{foot(7, False)}</div>""")

# 8 마무리
agenda = ["바뀐 입시 · 수능 핵심 정리", "퍼펙트 학습관 운영 계획", "학습 플래너 앱 시연"]
cards.append(f"""<div class='card dark'><div class='frame'></div>
<div class='kicker'><span class='dot'></span>SEE YOU THERE</div>
<div class='h1' style='margin-top:50px;font-size:84px'>편한 날,<br><span class='gold'>한 번</span> 오세요</div>
<div style='margin-top:46px;display:flex;flex-direction:column;gap:14px'>
{''.join(f"<div style='display:flex;align-items:center;gap:20px;font-size:31px;font-weight:700'><span class='num' style='color:var(--gold);font-size:30px;width:50px'>{i+1:02d}</span>{a}</div>" for i,a in enumerate(agenda))}
</div>
<div style='margin-top:56px'>{chips(True)}</div>
<div style='margin-top:44px;padding-top:36px;border-top:1px solid rgba(201,164,106,.5);display:flex;justify-content:space-between;align-items:flex-end'>
 <div><div style='font-size:22px;color:var(--gold2);font-weight:700;letter-spacing:2px'>사전 예약 · 문의</div><div class='num' style='font-size:58px;margin-top:8px'>{PHONE}</div></div>
 <div style='text-align:right;font-size:22px;color:rgba(255,255,255,.7);line-height:1.6'>{ACAD}<br>{ADDR}</div>
</div>
{foot(8, True)}</div>""")

html = os.path.join(OUT, "_cards.html")
open(html, "w").write(f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{''.join(cards)}</body></html>")
js = f"""const {{ chromium }} = require('playwright');
(async () => {{ const b = await chromium.launch(); const p = await b.newPage({{ viewport: {{ width: 1080, height: 1350 }}, deviceScaleFactor: 2 }});
await p.goto('file://{html}'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(800);
const els = await p.$$('.card');
for (let i = 0; i < els.length; i++) await els[i].screenshot({{ path: {json.dumps(OUT)} + '/_raw' + (i+1) + '.png' }});
await b.close(); }})();"""
jp = os.path.join(OUT, "_shot.js"); open(jp, "w").write(js)
subprocess.run(["node", jp], check=True)
for i in range(1, len(cards)+1):
    r = os.path.join(OUT, f"_raw{i}.png")
    Image.open(r).convert("RGB").resize((1080, 1350), Image.LANCZOS).save(os.path.join(OUT, f"seminar-{i}.png"), optimize=True)
    os.remove(r)
os.remove(jp); os.remove(html)
print("done", len(cards))
