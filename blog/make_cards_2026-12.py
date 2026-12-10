import sys, os, glob
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FD, OUTROOT, EXAMDIR = sys.argv[1], sys.argv[2], sys.argv[3]
def F(sz, w="Bold"):
    return ImageFont.truetype(f"{FD}/NanumGothic{'' if w=='Regular' else w}.ttf", sz)
W = H = 1080
BG = "#FBF7F0"; NAVY = "#1F2A44"; CORAL = "#E8664A"; SOFT = "#F1E6D6"; GRAY = "#6B7280"; WHITE = "#FFFFFF"

def base(page, total=7):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle([0, H-90, W, H], fill=NAVY)
    d.text((W//2, H-45), "무거동영어학원 에프엠영어", font=F(34), fill=WHITE, anchor="mm")
    d.text((W-50, 50), f"{page}/{total}", font=F(28, "Regular"), fill=GRAY, anchor="rm")
    return im, d
def fitf(d, t, f, maxw):
    while d.textlength(t, font=f) > maxw and f.size > 18:
        f = ImageFont.truetype(f.path, f.size-2)
    return f
def C(d, y, t, f, c, maxw=980): d.text((W//2, y), t, font=fitf(d, t, f, maxw), fill=c, anchor="mm")
def pill(d, y, t, f, fill, tc=WHITE, pad=22):
    b = d.textbbox((0, 0), t, font=f); tw = b[2]-b[0]; th = b[3]-b[1]
    d.rounded_rectangle([W//2-tw//2-pad, y-th//2-pad*0.7, W//2+tw//2+pad, y+th//2+pad*0.7], radius=40, fill=fill)
    d.text((W//2, y), t, font=f, fill=tc, anchor="mm")

def cover(d, tag, lines, sub):
    pill(d, 200, tag, F(40), CORAL)
    y = 380 - (len(lines)-3)*55
    for t, col in lines:
        C(d, y, t, F(88, "ExtraBold"), CORAL if col else NAVY); y += 118
    d.line([W//2-120, y-10, W//2+120, y-10], fill=NAVY, width=4)
    yy = y+70
    for s in sub:
        C(d, yy, s, F(40, "Regular"), GRAY); yy += 62

def rows(d, title, sub, items, numbered=True):
    C(d, 120, title, F(64, "ExtraBold"), NAVY)
    if sub: C(d, 190, sub, F(34, "Regular"), GRAY)
    n = len(items); hgt = min(150, (900-260)//n - 16); y = 260
    for i, (h, s) in enumerate(items, 1):
        d.rounded_rectangle([70, y, W-70, y+hgt], radius=24, fill=WHITE, outline=SOFT, width=3)
        x = 110
        if numbered:
            cy = y+hgt//2
            d.ellipse([100, cy-35, 170, cy+35], fill=CORAL if i % 2 else NAVY)
            d.text((135, cy), str(i), font=F(40, "ExtraBold"), fill=WHITE, anchor="mm"); x = 200
        if s:
            d.text((x, y+hgt//2-24), h, font=F(42, "ExtraBold"), fill=NAVY, anchor="lm")
            d.text((x, y+hgt//2+28), s, font=F(30, "Regular"), fill=GRAY, anchor="lm")
        else:
            d.text((x, y+hgt//2), h, font=F(42, "ExtraBold"), fill=NAVY, anchor="lm")
        y += hgt+16

def compare(d, title, L, R):
    C(d, 120, title, F(66, "ExtraBold"), NAVY)
    colw = 440; top = 220
    for x0, (head, items), col in [(80, L, GRAY), (W-80-colw, R, CORAL)]:
        d.rounded_rectangle([x0, top, x0+colw, top+680], radius=30, fill=WHITE, outline=col, width=5)
        d.rounded_rectangle([x0, top, x0+colw, top+110], radius=30, fill=col)
        d.rectangle([x0, top+80, x0+colw, top+110], fill=col)
        d.text((x0+colw//2, top+55), head, font=F(46, "ExtraBold"), fill=WHITE, anchor="mm")
        yy = top+190
        for it in items:
            d.text((x0+colw//2, yy), it, font=F(33, "Bold"), fill=NAVY if col == CORAL else GRAY, anchor="mm"); yy += 125

def boxes(d, tag, t1, t2, bx, foot):
    pill(d, 160, tag, F(44), NAVY)
    C(d, 300, t1, F(60, "Bold"), GRAY)
    C(d, 400, t2, F(76, "ExtraBold"), NAVY)
    n = len(bx); bw = 400 if n == 2 else 290; gap = (W - n*bw)//(n+1)
    for i, (big, small) in enumerate(bx):
        x0 = gap + i*(bw+gap); col = CORAL if i % 2 == 0 else NAVY
        d.rounded_rectangle([x0, 530, x0+bw, 800], radius=30, fill=WHITE, outline=col, width=5)
        d.text((x0+bw//2, 630), big, font=fitf(d, big, F(64 if n == 2 else 52, "ExtraBold"), bw-40), fill=col, anchor="mm")
        d.text((x0+bw//2, 730), small, font=F(32, "Bold"), fill=NAVY, anchor="mm")
    C(d, 900, foot, F(34, "Regular"), GRAY)

def info(d, tag, t1, t2, rws, foot):
    pill(d, 130, tag, F(42), CORAL)
    C(d, 260, t1, F(80, "ExtraBold"), NAVY); C(d, 370, t2, F(80, "ExtraBold"), CORAL)
    y = 480
    for k, v in rws:
        d.rounded_rectangle([110, y, W-110, y+95], radius=22, fill=WHITE, outline=SOFT, width=3)
        d.text((170, y+48), k, font=F(38, "ExtraBold"), fill=CORAL, anchor="lm")
        d.text((360, y+48), v, font=F(38, "Bold"), fill=NAVY, anchor="lm"); y += 112
    C(d, 945, foot, F(32, "Regular"), GRAY)

def quote(d, title, q, notes):
    C(d, 130, title, F(64, "ExtraBold"), NAVY)
    d.rounded_rectangle([80, 230, W-80, 560], radius=30, fill=NAVY)
    d.text((130, 250), "“", font=F(120, "ExtraBold"), fill=CORAL)
    y = 330
    for t in q:
        d.text((W//2, y), t, font=F(34, "Bold"), fill=WHITE, anchor="mm"); y += 56
    y = 640
    for t, col in notes:
        C(d, y, t, F(40 if col else 36, "ExtraBold" if col else "Regular"), CORAL if col else NAVY); y += 75

def exam(im, d, title, sub, items, foot):
    pngs = [os.path.join(EXAMDIR, f) for f, _ in items if os.path.exists(os.path.join(EXAMDIR, f))]
    labels = [l for f, l in items if os.path.exists(os.path.join(EXAMDIR, f))]
    C(d, 110, title, F(62, "ExtraBold"), NAVY)
    C(d, 180, sub, F(32, "Regular"), GRAY)
    area = (80, 230, W-80, 900)
    if not pngs:
        d.rounded_rectangle(area, radius=24, outline=GRAY, width=4)
        C(d, 565, "시험지 첫 페이지 들어갈 자리", F(40, "Bold"), GRAY)
    else:
        n = len(pngs); aw = area[2]-area[0]; ah = area[3]-area[1]
        gap = 24; cw = (aw-gap*(n-1))//n
        for i, p in enumerate(pngs):
            pg = Image.open(p).convert("RGB")
            # 위쪽 일부만 보여주고 아래는 흐리게 (유출 방지)
            s = cw / pg.width; pg = pg.resize((cw, int(pg.height*s)))
            pg = pg.crop((0, 0, cw, min(pg.height, ah)))
            if os.path.basename(p).startswith("cover_"):  # 표지는 내용이 없어 흐림 없이
                x = area[0]+i*(cw+gap); im.paste(pg, (x, area[1])); d.rectangle([x, area[1], x+cw, area[1]+pg.height], outline=SOFT, width=3)
                pgh = pg.height
            else:
                pgh = None
            cut = int(pg.height*0.45)
            low = pg.crop((0, cut, cw, pg.height)).filter(ImageFilter.GaussianBlur(9))
            pg.paste(low, (0, cut))
            fade = Image.new("L", pg.size, 0); fd = ImageDraw.Draw(fade)
            for yy in range(cut, pg.height):
                fd.line([0, yy, cw, yy], fill=int(200*(yy-cut)/(pg.height-cut)))
            pg = Image.composite(Image.new("RGB", pg.size, BG), pg, fade)
            x = area[0]+i*(cw+gap); y = area[1]
            if not pgh: im.paste(pg, (x, y)); d.rectangle([x, y, x+cw, y+pg.height], outline=SOFT, width=3)
            if labels[i]:
                lb = labels[i]; lf = fitf(d, lb, F(30, "ExtraBold"), cw-30)
                bb = d.textbbox((0, 0), lb, font=lf)
                d.rounded_rectangle([x+cw//2-(bb[2]-bb[0])//2-16, y+pg.height-70, x+cw//2+(bb[2]-bb[0])//2+16, y+pg.height-20], radius=20, fill=CORAL)
                d.text((x+cw//2, y+pg.height-45), lb, font=lf, fill=WHITE, anchor="mm")
    C(d, 945, foot, F(32, "Bold"), NAVY)

def contact(d, closing):
    C(d, 170, "상담 안내", F(80, "ExtraBold"), NAVY)
    d.line([W//2-100, 250, W//2+100, 250], fill=CORAL, width=5)
    info_ = [("주소", "울산 남구 옥현로46번길 5-3, 2층"), ("", "자연드림 건물 2층 · 주차장 있음"),
             ("전화", "052-277-0502"), ("상담", "네이버 예약 후 방문 상담")]
    y = 360
    for k, v in info_:
        if k: d.text((150, y), k, font=F(40, "ExtraBold"), fill=CORAL, anchor="lm")
        d.text((300, y), v, font=F(40, "Bold") if k else F(34, "Regular"), fill=NAVY if k else GRAY, anchor="lm")
        y += 120 if k != "주소" else 70
    C(d, 880, closing, F(44, "Bold"), NAVY)

POSTS = {
"01": [
 ("cover", "학부모님께 드리는 솔직한 이야기", [("\"숙제가 너무 많아요\"", 0), ("그 말 뒤에 숨은", 0), ("진짜 이유", 1)], ["숙제의 양 이야기가 아닐 때가 많아요"]),
 ("rows", "\"숙제 많아요\"를 번역하면", "아이 말 그대로 받아들이면 안 돼요", [("\"숙제가 너무 많아요\"", "→ 해도 늘었다는 느낌이 없어요"), ("\"너무 힘들어요\"", "→ 왜 하는지 모르겠어요"), ("\"못 따라가겠어요\"", "→ 수업 때 모른 게 숙제로 넘어왔어요"), ("\"시간이 없어요\"", "→ 집에서 혼자 하려니 막막해요")], False),
 ("compare", "같은 숙제, 다른 체감", ("이유 없는 숙제", ["왜 하는지 모름", "검사받고 끝", "틀리면 그냥 다시", "해도 안 느는 느낌"]), ("이유 있는 숙제", ["시험에 어떻게 나오는지", "틀린 이유를 같이 짚기", "다음 시간에 다시 확인", "늘고 있다는 느낌"])),
 ("rows", "에프엠 숙제 루틴", "밀리지 않게, 쌓이지 않게", [("오늘 배운 진도", "수업에서 개념과 문제를 같이"), ("다음 날까지 워크북 숙제", "오늘 배운 걸 바로 연습"), ("다음 날 수업 끝나기 전 검사", "몰아서 검사하지 않아요"), ("틀린 건 아이가 직접 설명", "설명할 수 없으면 아는 게 아니다")]),
 ("boxes", "집에서 혼자 끙끙대지 않게", "숙제는", "학원 안에서 끝내요", [("1시간 반~2시간", "하루 학원 체류"), ("단어시험 통과", "통과해야 귀가")], "선생님 옆에서 끝내는 2시간은 무게가 달라요"),
 ("rows", "연락은 꼭 필요할 때", "연락이 없으면 학원에서 잘 굴러가고 있다는 뜻이에요", [("시험기간", "아이별 준비 상황 전달"), ("숙제가 3번 이상 밀릴 때", "더 쌓이기 전에 바로 연락")]),
 ("contact", "힘들게가 아니라, 공부한 만큼 결과가 나오게"),
],
"02": [
 ("cover", "오답 관리 이야기", [("오답노트,", 0), ("쓰기만 하면", 0), ("소용없는 이유", 1)], ["몇 장 썼느냐보다 몇 문제를 해결했느냐"]),
 ("compare", "베끼기 노트 vs 해결 노트", ("베끼기 노트", ["문제 옮겨 쓰기", "정답 빨간 펜으로", "\"답이 3번이었구나\"", "다음에 또 틀림"]), ("해결 노트", ["왜 2번을 골랐는지", "원인을 내 말로", "그 자리에서 다시 풀기", "같은 유형 다시 확인"])),
 ("rows", "에프엠 오답 4단계", "틀린 문제는 해결될 때까지", [("틀린 문제 표시", "어디서 틀렸는지 정확히"), ("아이가 직접 \"왜 틀렸는지\" 설명", "단어? 주어? 선지?"), ("그 자리에서 다시 풀기", "원인을 찾았으면 바로"), ("같은 유형 다시 확인", "다음에 맞혀야 해결")]),
 ("boxes", "에프엠 원칙", "근거 없이", "\"감으로 찍어\" 절대 없음", [("맞힌 문제도", "\"이거 왜 3번이야?\""), ("근거 못 대면", "맞았어도 다시 봐요")], "모르는데 아는 줄 알고 넘어가는 게 제일 위험해요"),
 ("compare", "단어 뉘앙스로 소거하기", ("congenial", ["마음이 맞는", "다정한 느낌", "긍정적인 흐름", "→ 이번 지문엔 X"]), ("precarious", ["불안정한", "위태로운 느낌", "지문 흐름과 일치", "→ 정답 근거"])),
 ("rows", "오답은 그날 끝내요", "밀린 오답이 시험 전날 몰려오면 이미 늦어요", [("단어시험", "통과해야 귀가, 틀린 단어는 다시"), ("직전 변형문제", "쉬운 것 → 고득점 순서로"), ("다음 단계 넘어가기 전", "그 단계 오답부터 해결")]),
 ("contact", "틀린 문제를 끝까지 붙잡고 있어요 ^^"),
],
"03": [
 ("cover", "중등 영어 서술형", [("눈으로 아는 것과", 0), ("손으로 쓰는 것은", 0), ("다릅니다", 1)], ["객관식은 다 맞았는데 서술형에서 깎였다면"]),
 ("compare", "읽기 vs 쓰기", ("눈으로 읽기", ["해석은 술술", "\"본 적 있다\"까지", "아는 것 같은 느낌", "시험장에서 흔들림"]), ("손으로 쓰기", ["빈 종이에 직접", "\"진짜 안다\"까지", "모르는 게 드러남", "시험장에서 안 흔들림"])),
 ("rows", "손으로 쓰면 꼭 걸리는 3가지", "객관식 어법에서 틀리는 포인트와 똑같아요", [("관사 하나", "a? the? 아니면 없음?"), ("전치사 하나", "in, on, at, for, to…"), ("동사 형태 하나", "시제 · 수일치 · to부정사 vs 동명사")]),
 ("compare", "어순부터 달라요", ("우리말", ["나는", "사과를", "먹는다", "주어-목적어-동사"]), ("영어", ["I", "eat", "an apple", "주어-동사-목적어"])),
 ("exam", "써보게 만드는 자료", "에프엠 자체 제작 워크북 · 빈칸 시험 (첫 페이지만)", [("d_blank.png", "논리구조 빈칸 시험"), ("f_wb.png", "빈칸 · 영작 워크북")], "월·화 문법은 최대한 서술형 위주로"),
 ("quote", "수업 중 나온 질문 하나", ["\"선생님, 이 문장 dopamine 앞에", "접속사 없어도 돼요?\"", "", "— 고1 모의고사 지문을 보던 학생"], [("주어+동사가 접속사 없이 이어진 비문이었어요", 0), ("문장을 써본 아이만 할 수 있는 질문", 1)]),
 ("contact", "평소에 써본 문장 수가 점수가 돼요"),
],
"04": [
 ("cover", "예비고1 겨울방학", [("3월 첫 모의고사 전에", 0), ("꼭 겪어봐야", 0), ("할 것", 1)], ["중3은 12월 1일부터 모의고사 대비 시작"]),
 ("compare", "완전히 다른 게임", ("중학교 내신", ["배운 본문에서 출제", "외우면 점수가 나옴", "범위가 정해져 있음", "익숙한 문장"]), ("고1 모의고사", ["처음 보는 지문", "그 자리에서 판단", "범위가 없음", "70분 · 45문항"])),
 ("rows", "고1 첫 모의고사에서 무너지는 이유", "중학교 때 90점 받던 아이도 흔들려요", [("처음 보는 지문", "과학 · 철학 · 경제까지"), ("선지에서 단어가 바뀜", "지문 단어를 다른 말로 바꿔 출제"), ("시간", "중학교 시험과 속도가 달라요")]),
 ("exam", "에프엠 예비고1 모의고사", "고1 독해 18~45번 유형 그대로 · 지문은 전부 새로 작성", [("z74.png", "예비고1 모의고사 4회")], "시간 재고 실전처럼 · 틀린 건 직접 설명"),
 ("boxes", "시험 끝난 중3은?", "결국 근거는", "단어예요", [("4~5일치", "밀린 단어 한 번에"), ("12월 1일", "모의고사 대비 시작")], "단어는 문제 풀 때 근거가 돼요"),
 ("info", "2026-27 겨울방학 특강", "중1~중3 문법교재", "한 바퀴 완주", [("대상", "중1 ~ 중3"), ("기간", "1월 11일 ~ 교재 끝낼 때까지"), ("시간", "낮 12시 ~ 오후 2시"), ("수강료", "28만원")], "날짜 되면 끝이 아니라, 교재 끝날 때까지"),
 ("contact", "예비고1 겨울, 같이 준비해요 ^^"),
],
"05": [
 ("cover", "우신고 영어 기말", [("교과서 · 부교재 · 모의고사", 0), ("한 번에", 0), ("대비하는 법", 1)], ["고등 내신은 범위가 한 덩어리가 아니에요"]),
 ("rows", "이번 시험범위, 세 덩어리", "따로따로 하면 아이들이 지쳐요", [("교과서", "YBM 3과 ~ 4과"), ("부교재", "올림포스 Unit 10 ~ 13"), ("모의고사", "10월 모의고사")]),
 ("rows", "출처는 달라도 묻는 건 같아요", "그래서 한 장의 시험지 안에서 같은 기준으로", [("글의 주제와 흐름", "무슨 말을 하는 글인가"), ("핵심 문장의 문법 포인트", "어디가 출제될 자리인가"), ("바뀐 단어로 물어봐도", "같은 뜻인지 알아보는가")]),
 ("exam", "세 덩어리, 전부 직접 만든 시험지로", "우신고 고1 기말 대비 · 에프엠 자체 제작 (첫 페이지만 살짝 ^^)", [("a_ybm.png", "교과서 변형"), ("b_olym.png", "올림포스 논리구조"), ("c_mogo.png", "10월 모고 변형")], "교과서 · 부교재 · 모의고사, 따로 또 같이"),
 ("rows", "쉬운 것부터 고득점까지", "자기 단계에서 확실히 다 맞히는 게 먼저", [("1단계 초급", "\"어? 나 이거 되네?\""), ("2단계 중급", "틀린 건 왜 틀렸는지 설명"), ("3단계 고급", "변형돼도 근거로 풀기"), ("4단계 초고급", "고난도 앞에서도 포기 안 하기")]),
 ("rows", "영어만 챙기지 않아요", "시험기간에 아이들이 영어만 하는 건 아니니까요", [("전과목 요약 자료", "족보닷컴 유료 자료 제공"), ("시험기간 학부모 연락", "아이별 준비 상황 전달")]),
 ("contact", "학교별로 따로 들여다보고 준비합니다"),
],
"06": [
 ("cover", "중1 · 중2 기말 영어", [("초급부터 초초고난도까지", 0), ("계단처럼", 0), ("올라갑니다", 1)], ["지금 7과 · 8과 시험대비 중"]),
 ("rows", "여섯 계단", "한 계단 다 맞혀야 다음 계단으로", [("초급 · 중급", "기본 개념 확실하게"), ("고급 · 고난도", "변형이 와도 근거로"), ("초고난도 · 초초고난도", "학교 시험보다 어렵게")]),
 ("rows", "처음엔 따로따로 쪼개서", "어디가 약한지 딱 보여요", [("본문 암기시험", "7과 · 8과 본문 통째로"), ("영영풀이 시험", "영어 뜻을 영어로 알아보기"), ("문법 시험", "시험범위 문법만 집중")]),
 ("exam", "직접 만든 어휘 · 문법 평가", "영영풀이 40 + 문법 40 = 80문항 · 1회~5회", [("g_m1.png", "중1 7~8과 1회"), ("h_m2.png", "중2 7~8과 1회")], "같은 단어가 다른 문장으로 나와도 맞힐 때까지"),
 ("exam", "시험 1~2주 전, 전부 합칩니다", "대화문 + 본문 + 문법 + 어휘 · 실제 시험 형식 그대로", [("i_m2hard.png", "중2 기말 대비 초고난도 80문항")], "시험장 가기 전에 학원에서 먼저 겪게"),
 ("exam", "꼭대기는 초초고난도", "모든 아이가 갈 필요는 없어요 · 자기 계단 다 맞히기가 먼저", [("j_ultra.png", "고1 초초고난도 80문항")], "\"학원에서 푼 게 더 어려웠는데?\""),
 ("contact", "많이보다 순서대로 풀어요"),
],
"07": [
 ("cover", "원장이 솔직하게", [("영어학원 고를 때", 0), ("무엇부터", 0), ("봐야 할까요?", 1)], ["\"우리 학원 오세요\"가 아니라 \"이건 꼭 보세요\""]),
 ("rows", "학부모님들이 보시는 것들", "다 중요해요, 다만 순서가 있어요", [("성적 · 실력 향상", "점수가 나오나? 진짜 늘고 있나?"), ("분위기 · 교우관계", "공부하는 분위기? 친한 친구?"), ("숙제량 · 단어량", "너무 많진 않나? 적진 않나?")], False),
 ("rows", "성적보다 먼저 볼 것", "\"어떻게 늘었는지 확인하나요?\" 꼭 물어보세요", [("6개월마다 NELT", "객관적인 실력 점검"), ("매일 단어시험", "통과해야 귀가"), ("단계별 시험지", "초급 → 초초고난도, 어디까지 왔나")]),
 ("compare", "숙제는 양보다 확인", ("내주고 끝", ["숙제 100개", "검사는 나중에", "틀린 단어 그냥 넘김", "늘었는지 모름"]), ("내주고 확인", ["숙제 50개라도", "다음 날 끝나기 전 검사", "틀린 단어 다시 치기", "늘어난 게 보임"])),
 ("boxes", "분위기는 누가 만들까", "친구가 아니라", "학원의 규칙이 만들어요", [("틀린 건", "그냥 넘어가지 않기"), ("단어는", "통과해야 귀가")], "친구 때문에 가는 학원은, 친구 때문에 나오기도 해요"),
 ("rows", "에프엠은 이런 아이에게 맞아요", "편한 학원은 아니에요 ㅎㅎ", [("열심히 하는데 왜 틀리는지 모르는 아이", ""), ("혼자서는 꾸준히 하기 어려운 아이", ""), ("근거 있게 푸는 법을 배우고 싶은 아이", "")]),
 ("contact", "어디를 고르시든, 이것만은 꼭 확인하세요"),
],
"08": [
 ("cover", "먼저 겪어본 사람의 조언", [("자료는 차고 넘치는데", 0), ("왜 공부가", 0), ("안 될까요?", 1)], ["EBS · 유튜브 · 단어앱 · AI까지 다 있는 시대"]),
 ("boxes", "차이를 만드는 건", "자료가 아니라", "공부 체력이에요", [("앉아 있는 힘", "끝까지 하는 힘"), ("다시 보는 힘", "틀린 걸 또 보기")], "좋은 자료는 운동화일 뿐이에요"),
 ("rows", "1단계 · 혼자서 먼저", "돈 안 들어요 ^^", [("매일 같은 시간, 같은 양", "몰아서 100개보다 매일 20개"), ("소리 내 읽고, 손으로 쓰기", "눈으로만 보면 착각해요"), ("틀린 문제 말로 설명하기", "\"이래서 틀렸어\"가 나오면 진짜"), ("무료 도구 똑똑하게", "AI에게 이유 묻고 문제 만들기")]),
 ("rows", "2단계 · 막히면 도움받기", "학원이 해줄 수 있는 건 딱 세 가지", [("진단", "어디가 약한지 정확히"), ("순서", "무엇부터 어떻게, 계단 만들기"), ("확인", "했는지, 진짜 됐는지 끝까지")]),
 ("quote", "3단계 · 먼저 겪어본 사람으로서", ["재능은 시작을 정하지만,", "끝은 습관이 정한다.", "", "— 스무 살 과외부터 17년, Grace T"], [("끝까지 웃는 아이는 머리 좋은 아이가 아니라", 0), ("매일 하는 아이였어요", 1)]),
 ("boxes", "학부모님께", "좋은 문제집 열 권보다", "매일 한마디", [("\"오늘 단어", "20개 쳤어?\""), ("작은 것 하나", "매일 하게 돕기")], "혼자 안 되는 부분이 보이면, 그때 도움을 받으세요"),
 ("contact", "다음 한 걸음은, 아이가 직접 ^^"),
],
"09": [
 ("cover", "에프엠 자체 제작 교재", [("중1 → 중2", 0), ("브릿지 교재,", 0), ("직접 만들었어요", 1)], ["초5 · 초6 아이들과 함께 검토 중"]),
 ("compare", "왜 직접 만들었냐면요", ("시중 교재", ["중1 문법 교재 많음", "중2 문법 교재 많음", "그 사이 다리는?", "거의 없어요"]), ("에프엠 1.5권", ["중1과 중2 사이", "to부정사 · 동명사", "분사 · 수동태", "무너지는 구간 잡기"])),
 ("exam", "기출적중 영문법 1.5", "본책 + 워크북 · 합쳐서 500쪽이 넘어요", [("cover_book.png", "본책"), ("cover_wb.png", "워크북")], "1권과 2권 사이, 중1과 중2 사이라서 1.5 ^^"),
 ("rows", "6권 · 18챕터로 쪼갰어요", "한 권씩 끝내는 맛을 느끼게", [("1 · 2권", "동사 · 시제 · 조동사 · 문장 형식 · to부정사"), ("3 · 4권", "동명사 · 분사 · 수동태 · 명사 · 대명사 · 형용사"), ("5 · 6권", "비교 · 접속사 · 관계사 · 전치사 · 가정법")]),
 ("exam", "한 챕터 안에서도 계단처럼", "개념 → 개념 확인 → 빈칸 시험 → 챕터 테스트 → 누적", [("r_ch1.png", "Chapter 1 첫 페이지")], "워크북엔 같은 시험을 회차별로 더"),
 ("rows", "지금은 함께 검토 중", "아이들이 풀어보면 제가 못 본 게 보여요", [("지금", "초5 · 초6과 1.5권 검토"), ("다음", "2.5권 브릿지 (중2 → 중3) 테스트"), ("그 다음", "방학특강 교재도 자체 제작")]),
 ("contact", "중1 → 중2 계단, 한 칸씩 같이 올라가요"),
],
"10": [
 ("cover", "2026 2학기 기말 · 고1", [("우신고 영어", 0), ("기말고사", 0), ("분석", 1)], ["어디서 나왔고, 무엇이 갈렸나"]),
 ("rows", "어디서 나왔나", "객관식 30문항 기준", [("올림포스 Unit 10~13", "14문항 · 18지문 중 15지문 출제"), ("교과서 YBM 3~4과", "12문항 (대화문 2문항 포함)"), ("10월 모의고사", "3문항"), ("범위 밖 편지글", "1문항")]),
 ("rows", "어법은 이 자리에서", "한 지문이 어떤 유형으로 나와도 풀 수 있어야", [("분사구문", "-ing / p.p. 자리"), ("병렬 구조", "앞과 같은 형태로"), ("전치사 + 관계대명사", "to which 같은 자리"), ("본동사 자리", "준동사와 헷갈리게")]),
 ("boxes", "우리 자료와 맞대어 보니", "객관식 30문항 중", "직접 적중 12문항", [("12문항", "같은 지문·유형·근거"), ("25 / 30", "포인트 적중까지")], "놓친 것: 교과서 대화문 2 · 범위 밖 편지글 1"),
 ("rows", "이런 자리가 그대로", "맞힌 건 운이 아니라 연습한 자리 ^^", [("영영풀이", "단어 · 뜻풀이 · 오답 단어까지"), ("문장 삽입", "주어진 문장 · 위치까지 같음"), ("어법 (A)(B)(C)", "두 자리가 연습한 그대로"), ("서술형 요약 영작", "빈칸 문제로 냈던 핵심 표현"), ("서술형 해석", "OX 점검에 같은 문장")]),
 ("rows", "다음 우신고 시험은", "이번 시험에서 보인 것 + 저희가 더할 것", [("부교재를 교과서만큼", "문항 절반 가까이 올림포스"), ("같은 지문, 다른 유형", "빈칸 · 요약 · 어법 다 대비"), ("어법은 '자리'로", "왜 이 형태인지 설명하기"), ("교과서 대화문까지", "이번에 놓친 부분, 다음엔 넣어요")]),
 ("contact", "학교마다 시험지를 따로 뜯어봅니다"),
],
}

ONLY = os.environ.get('ONLY')
for key, cards in POSTS.items():
    if ONLY and key not in ONLY.split(','): continue
    out = f"{OUTROOT}/{key}"; os.makedirs(out, exist_ok=True)
    for i, c in enumerate(cards, 1):
        im, d = base(i); kind = c[0]
        if kind == "cover": cover(d, *c[1:])
        elif kind == "rows": rows(d, *c[1:])
        elif kind == "compare": compare(d, *c[1:])
        elif kind == "boxes": boxes(d, *c[1:])
        elif kind == "info": info(d, *c[1:])
        elif kind == "quote": quote(d, *c[1:])
        elif kind == "contact": contact(d, *c[1:])
        elif kind == "exam":
            exam(im, d, c[1], c[2], c[3], c[4])
        im.save(f"{out}/{key}-{i}.png")
print("ok")
