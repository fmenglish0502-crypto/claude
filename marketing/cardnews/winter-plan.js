// 카드뉴스 1호: 겨울방학 학년별 영어 계획표 (7장, 1080x1350)
// 실행: node winter-plan.js <폰트폴더> <출력폴더>
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const [fontDir, outDir] = process.argv.slice(2);
fs.mkdirSync(outDir, { recursive: true });
// 글꼴: NanumGothic을 시스템(~/.fonts)에 설치해 두고 쓴다. fontDir는 설치 확인용.

const BRAND = '무거동 에프엠영어';
const cards = [
  { cover: true },
  { n: 1, title: '8주를 3단계로<br>나누세요', sub: '한 번에 다 하려면 2주 만에 지쳐요.',
    items: [
      ['1~2주 · 습관', '매일 같은 시간에 짧게. 지난 학기 단어·문법 다시 보기'],
      ['3~6주 · 집중', '학년별 핵심 과제를 매일 (다음 장부터)'],
      ['7~8주 · 정리', '틀린 문제 다시 풀기 + 새 학기 1단원 미리 보기'],
    ],
    tip: '원칙: 많이보다 매일, 새로 배우기보다 복습 먼저, 일요일엔 한 주 점검' },
  { n: 2, title: '초등 1~3학년', time: '하루 20~30분', sub: '영어를 “소리”와 “재미”로 만나는 시기',
    items: [
      ['소리 내어 읽기 10분', '파닉스·자주 나오는 단어를 입으로'],
      ['영어 그림책 주 3권', '새 책보다 같은 책 여러 번이 더 좋아요'],
      ['흘려듣기 15분', '영어 노래, 짧은 애니메이션'],
    ],
    tip: '부모님 팁: “이 단어 뜻이 뭐야?” 대신 “어떤 장면이 좋았어?”라고 물어 주세요.' },
  { n: 3, title: '초등 4~6학년', time: '하루 40분', sub: '중학교 영어를 준비하는 시기',
    items: [
      ['리딩 하루 1지문', '모르는 단어에 표시만 하고 끝까지 읽기'],
      ['단어 하루 15개', '이틀 뒤에 한 번 더 확인'],
      ['기초 문법', 'be동사 · 일반동사 · 시제부터'],
      ['영어 일기 3문장', '오늘 있었던 일, 짧아도 OK'],
    ],
    tip: '6학년 팁: 중1 교과서 1~2과 본문을 미리 읽어 두면 3월이 편해요.' },
  { n: 4, title: '중학생', time: '하루 60분', sub: '내신의 기본은 교과서와 문법',
    items: [
      ['단어 20개 + 누적 복습', '어제·그제 단어도 같이 보기'],
      ['문법 주 1단원', '지난 학기 틀린 단원 → 새 학기 단원 순서로'],
      ['서술형 문장 5개', '그날 배운 문법으로 직접 써 보기'],
      ['교과서 본문 미리 읽기', '새 학기 1~2과, 소리 내어'],
    ],
    tip: '서술형은 쓰는 만큼 늡니다. 눈으로 보는 공부만으론 부족해요.' },
  { n: 5, title: '고등학생', time: '하루 90분', sub: '예비 고1 포함 · 모의고사 감각 만들기',
    items: [
      ['독해 하루 1세트', '시간을 재고 풀기'],
      ['구문 3문장', '긴 문장을 끊어 읽고 해석하기'],
      ['어휘 하루 30개', '주말에 한 주 치 누적 테스트'],
      ['듣기 주 3회', '모의고사 듣기 1회분'],
    ],
    tip: '틀린 문제엔 “왜 틀렸는지” 한 줄. 7~8주에 그 문제만 다시 풀어요.' },
  { n: 6, title: '하루 시간표 예시', time: '중학생 기준', sub: '오전에 몰아서, 저녁엔 가볍게',
    schedule: [
      ['09:00', '단어 20개', '20분'],
      ['09:20', '문법 1개 주제', '20분'],
      ['09:40', '서술형 문장 5개', '10분'],
      ['저녁', '교과서 본문 소리 내어 읽기', '10분'],
      ['일요일', '한 주 단어 테스트 + 점검', '30분'],
    ],
    cta: true },
];

const css = `
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#050505;color:#fff;font-family:'NanumGothic','NanumGothic ExtraBold',sans-serif;word-break:keep-all;overflow:hidden;position:relative}
.glow{position:absolute;inset:0;background:
 radial-gradient(700px 500px at 105% -5%,rgba(229,32,42,.45),transparent 70%),
 radial-gradient(600px 400px at -10% 110%,rgba(229,32,42,.30),transparent 70%)}
.streak{position:absolute;height:6px;border-radius:6px;background:linear-gradient(90deg,transparent,#ff2a35,transparent);
 transform:rotate(-32deg);filter:drop-shadow(0 0 12px #ff2a35);opacity:.8}
.wrap{position:absolute;inset:0;padding:96px 90px 0}
.head{display:flex;gap:22px;align-items:flex-start}
.num{color:#ff2a35;font-weight:800;font-size:96px;line-height:1}
h1{font-weight:800;font-size:84px;line-height:1.15;letter-spacing:-2px}
.time{display:inline-block;margin-top:22px;padding:10px 26px;border:3px solid #ff2a35;border-radius:40px;font-weight:800;font-size:38px;color:#ff4a53}
.sub{margin-top:26px;font-size:38px;color:#cfcfcf;font-style:italic}
.line{height:4px;margin:34px 0 34px;background:linear-gradient(90deg,#ff2a35,#ff2a35 60%,transparent);box-shadow:0 0 18px #ff2a35}
.item{display:flex;gap:26px;margin-bottom:24px;align-items:flex-start}
.dot{flex:none;width:22px;height:22px;margin-top:16px;border-radius:50%;background:#ff2a35;box-shadow:0 0 14px #ff2a35}
.it b{display:block;font-weight:800;font-size:46px;line-height:1.25}
.it span{display:block;margin-top:6px;font-size:34px;color:#bdbdbd;line-height:1.35}
.tip{margin-top:14px;padding:24px 30px;border-left:8px solid #ff2a35;background:rgba(255,42,53,.10);font-size:34px;line-height:1.45;font-weight:700}
.foot{position:absolute;left:90px;right:90px;bottom:70px;display:flex;justify-content:space-between;align-items:center}
.save{font-weight:800;font-size:44px}
.brand{font-size:30px;color:#9a9a9a}
.page{font-size:30px;color:#9a9a9a;margin-left:24px}
table{width:100%;border-collapse:collapse}
td{padding:22px 0;border-bottom:2px solid #2a2a2a;font-size:40px}
td.t{width:200px;color:#ff4a53;font-weight:800}
td.w{font-weight:700}
td.m{text-align:right;color:#bdbdbd;width:130px}
.cta{margin-top:36px;padding:36px;border:3px solid #ff2a35;border-radius:24px;box-shadow:0 0 30px rgba(255,42,53,.35);font-size:40px;line-height:1.5;text-align:center;font-weight:700}
.cta em{font-style:normal;color:#ff4a53;font-weight:800}
.cover h1{font-size:118px;line-height:1.18;margin-top:40px}
.cover .kicker{display:inline-block;padding:12px 28px;background:#ff2a35;font-weight:800;font-size:38px;border-radius:8px}
.cover .sub{font-size:44px;margin-top:44px;font-style:normal;color:#e6e6e6;line-height:1.5}
.grades{display:flex;gap:18px;margin-top:70px;flex-wrap:wrap;max-width:660px}
.grades div{padding:18px 30px;border:3px solid #444;border-radius:50px;font-size:38px;font-weight:700}
.big8{position:absolute;right:50px;bottom:150px;font-weight:800;font-size:400px;line-height:1;color:transparent;-webkit-text-stroke:5px rgba(255,42,53,.55);filter:drop-shadow(0 0 20px rgba(255,42,53,.5))}
`;

function streaks(i) {
  const s = [[620, 140, 520], [700, 1180, 420], [-80, 1220, 360]];
  return s.map(([x, y, w], k) => `<div class="streak" style="left:${x + (i % 2) * 40}px;top:${y - k * 10}px;width:${w}px"></div>`).join('');
}

function page(c, i) {
  const foot = `<div class="foot"><div class="save">저장해 두세요</div><div><span class="brand">${BRAND}</span><span class="page">${i + 1}/${cards.length}</span></div></div>`;
  let body;
  if (c.cover) {
    body = `<div class="wrap cover">
      <div class="kicker">학부모님 저장용</div>
      <h1>겨울방학 8주,<br>영어 <span style="color:#ff2a35">계획표</span></h1>
      <div class="sub">학년별로 <b>하루에 무엇을, 얼마나</b><br>할지 한 장씩 정리했어요.</div>
      <div class="grades"><div>초등 1~3</div><div>초등 4~6</div><div>중학생</div><div>고등학생</div></div>
    </div><div class="big8">8</div>`;
  } else {
    const head = `<div class="head"><div class="num">${c.n}.</div><div><h1>${c.title}</h1>${c.time ? `<div class="time">${c.time}</div>` : ''}</div></div>
      <div class="sub">${c.sub}</div><div class="line"></div>`;
    let main = '';
    if (c.items) main = c.items.map(([b, s]) => `<div class="item"><div class="dot"></div><div class="it"><b>${b}</b><span>${s}</span></div></div>`).join('');
    if (c.schedule) main = `<table>${c.schedule.map(([t, w, m]) => `<tr><td class="t">${t}</td><td class="w">${w}</td><td class="m">${m}</td></tr>`).join('')}</table>`;
    if (c.tip) main += `<div class="tip">${c.tip}</div>`;
    if (c.cta) main += `<div class="cta">우리 아이에게 맞는 양이 궁금하다면<br><em>${BRAND}</em>에 편하게 물어보세요.</div>`;
    body = `<div class="wrap">${head}${main}</div>`;
  }
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="glow"></div>${streaks(i)}${body}${foot}</body></html>`;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 0; i < cards.length; i++) {
    await p.setContent(page(cards[i], i), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(200);
    const f = path.join(outDir, `card${String(i + 1).padStart(2, '0')}.png`);
    await p.screenshot({ path: f });
    console.log(f);
  }
  await b.close();
})();
