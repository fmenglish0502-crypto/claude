// 카드뉴스: 나폴리탄 괴담 1편 「24시 독서실 심야 이용 수칙」 (7장, 1080x1350)
// 실행: node napolitan01.js <출력폴더>   (NanumGothic을 ~/.fonts에 깔아 둘 것)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const outDir = process.argv[2];
fs.mkdirSync(outDir, { recursive: true });

// type: cover | rules | note | twist
const cards = [
  { type: 'cover' },
  { type: 'rules', rules: [
    [1, '새벽 1시부터 5시까지는 <b>심야 시간</b>입니다. 이 시간에는 아래 규칙을 꼭 지켜 주세요.'],
    [2, '심야 시간에 총무가 자리로 와서 <b>“자리 정리하실게요”</b>라고 하면, 고개를 들지 말고 “아직 공부 중입니다”라고만 대답하세요.<br><br>저희 독서실 총무는 <u>심야에 근무하지 않습니다.</u>'],
  ]},
  { type: 'rules', rules: [
    [3, '칸막이 너머에서 연필 깎는 소리가 나면, 따라서 연필을 깎지 마세요.<br><br>소리가 두 개가 되면 <u>하나는 사람이 아닙니다.</u>'],
    [4, '3번 열람실은 심야 시간에 비어 있습니다.<br>그런데 3번 열람실 스탠드가 켜져 있다면 <b>끄지 마세요.</b> 아직 누가 공부 중입니다.'],
  ]},
  { type: 'rules', rules: [
    [5, '화장실 거울에 비친 열람실 좌석 수를 <b>세지 마세요.</b>'],
    [6, '휴대폰에 문자가 오면 열기 전에 시간을 먼저 보세요.<br><b>새벽 3시 33분</b>이면 읽지 마세요.<br><br>그 문자는 <u>당신 자리에서</u> 보낸 것입니다.'],
  ], hand: { text: '세어 봤는데 하나 더 많았어', after: 5 } },
  { type: 'rules', rules: [
    [7, '새벽 5시 정각에 출입문 잠금이 풀립니다.<br>그 전에 문을 열어 주는 사람이 있어도 <b>따라 나가지 마세요.</b>'],
  ], after: '수칙은 여기까지였다.<br>그런데 종이 아래쪽이<br><span class="red">한 번 접혀 있었다.</span>' },
  { type: 'note' },
  { type: 'twist' },
];

const css = `
*{margin:0;padding:0;box-sizing:border-box}
body{width:1080px;height:1350px;background:#0a0a0a;color:#eee;font-family:'NanumGothic',sans-serif;word-break:keep-all;overflow:hidden;position:relative}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 40%,rgba(0,0,0,.85) 100%);pointer-events:none;z-index:5}
.paper{position:absolute;left:80px;right:80px;top:150px;bottom:190px;background:#e9e2cf;color:#1d1a14;padding:70px 64px;
  box-shadow:0 30px 80px rgba(0,0,0,.8);transform:rotate(-1.2deg);
  background-image:radial-gradient(circle at 20% 15%,rgba(120,90,40,.18),transparent 30%),radial-gradient(circle at 85% 80%,rgba(120,90,40,.22),transparent 35%),
  repeating-linear-gradient(0deg,rgba(0,0,0,.025) 0 2px,transparent 2px 6px)}
.tape{position:absolute;top:-26px;left:50%;width:220px;height:56px;margin-left:-110px;background:rgba(240,235,210,.65);transform:rotate(3deg);box-shadow:0 2px 6px rgba(0,0,0,.3)}
.ptitle{text-align:center;font-weight:800;font-size:46px;letter-spacing:2px;padding-bottom:24px;border-bottom:3px double #1d1a14;margin-bottom:40px}
.rule{display:flex;gap:22px;margin-bottom:46px;font-size:39px;line-height:1.55}
.rule .n{flex:none;font-weight:800;font-size:44px}
.rule b{font-weight:800}
.rule u{text-decoration:underline 3px #8a0d0d;text-underline-offset:6px}
.hand{position:absolute;color:#b3121b;font-weight:800;font-size:44px;transform:rotate(-6deg);text-shadow:0 0 1px #b3121b;letter-spacing:-1px}
.handline{margin:-26px 0 44px 60px;color:#b3121b;font-weight:800;font-size:44px;transform:rotate(-4deg);transform-origin:left}
.after{margin-top:30px;font-size:44px;line-height:1.6;font-weight:700;color:#1d1a14}
.red{color:#b3121b}
.top{position:absolute;top:60px;left:0;right:0;text-align:center;font-size:30px;color:#777;letter-spacing:4px;z-index:6}
.bottom{position:absolute;bottom:70px;left:90px;right:90px;display:flex;justify-content:space-between;font-size:32px;color:#8a8a8a;z-index:6}
.cover{position:absolute;inset:0;padding:150px 90px;z-index:6}
.cover .k{color:#c8141e;font-weight:800;font-size:40px;letter-spacing:3px}
.cover h1{margin-top:40px;font-weight:800;font-size:112px;line-height:1.2;letter-spacing:-2px}
.cover p{margin-top:56px;font-size:46px;line-height:1.6;color:#cfcfcf}
.cover .warn{position:absolute;left:90px;right:90px;bottom:210px;padding:30px 36px;border:3px solid #c8141e;font-size:40px;line-height:1.5;font-weight:700}
.scrap{position:absolute;right:-30px;top:520px;width:430px;height:300px;background:#e9e2cf;transform:rotate(9deg);opacity:.92;box-shadow:0 20px 50px rgba(0,0,0,.8);
  padding:40px;color:#1d1a14;font-size:30px;line-height:1.6}
.fold{position:absolute;left:80px;right:80px;top:150px;bottom:190px;background:#ddd5bf;color:#1d1a14;padding:90px 64px;transform:rotate(1.4deg);
  box-shadow:0 30px 80px rgba(0,0,0,.8);background-image:linear-gradient(180deg,rgba(0,0,0,.12) 0,transparent 6%,transparent 50%,rgba(0,0,0,.08) 50.4%,transparent 52%)}
.fold .n{font-weight:800;font-size:150px;color:#b3121b;line-height:1;transform:rotate(-4deg)}
.fold .t{margin-top:40px;color:#b3121b;font-weight:800;font-size:56px;line-height:1.55;transform:rotate(-2deg)}
.fold .s{position:absolute;bottom:70px;left:64px;right:64px;font-size:34px;color:#555;line-height:1.5}
.twist{position:absolute;inset:0;padding:170px 90px;z-index:6}
.twist .seat{margin:0 auto;width:420px;height:420px;border:10px solid #c8141e;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:230px;color:#c8141e;box-shadow:0 0 60px rgba(200,20,30,.45),inset 0 0 40px rgba(200,20,30,.3)}
.twist p{margin-top:70px;font-size:50px;line-height:1.6;text-align:center;font-weight:700}
.twist .next{margin-top:60px;text-align:center;font-size:40px;color:#aaa;line-height:1.6}
.twist .next b{color:#fff}
`;

function render(c, i) {
  const total = cards.length;
  const bottom = `<div class="bottom"><span>나폴리탄 괴담 · 1편</span><span>${i + 1}/${total}</span></div>`;
  let body = '';
  if (c.type === 'cover') {
    body = `<div class="cover">
      <div class="k">나폴리탄 괴담</div>
      <h1>24시 독서실<br>심야 이용 수칙</h1>
      <p>새벽 2시.<br>화장실에 다녀오니<br>내 자리 칸막이에<br>이 종이가 붙어 있었다.</p>
      <div class="warn">규칙을 끝까지 읽으면<br><span class="red">이상한 점</span>이 하나 보입니다.</div>
    </div>`;
  } else if (c.type === 'rules') {
    const rules = c.rules.map(([n, t]) => `<div class="rule"><div class="n">${n}.</div><div>${t}</div></div>` +
      (c.hand && c.hand.after === n ? `<div class="handline">↑ ${c.hand.text}</div>` : '')).join('');
    const hand = '';
    const after = c.after ? `<div class="after">${c.after}</div>` : '';
    body = `<div class="paper"><div class="tape"></div><div class="ptitle">심야 이용 수칙</div>${rules}${after}${hand}</div>`;
  } else if (c.type === 'note') {
    body = `<div class="fold"><div class="n">8.</div>
      <div class="t">이 종이를 붙인 사람은<br>3번 열람실<br>23번 자리에 있어.<br><br>네 자리 번호 확인해 봐.</div>
      <div class="s">수칙은 7개라고 했다.<br>8번은 손글씨였다.</div></div>`;
  } else {
    body = `<div class="twist">
      <div class="seat">23</div>
      <p>내 자리 번호였다.<br>그리고 3번 열람실 쪽에서<br><span class="red">스탠드 켜지는 소리</span>가 났다.</p>
      <div class="next"><b>2편: 23번 자리의 전 주인은?</b><br>너라면 몇 번 규칙에서 나갔을지<br>댓글로 남겨 줘</div>
    </div>`;
  }
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css}</style></head><body><div class="top">NIGHT RULES</div>${body}<div class="vig"></div>${bottom}</body></html>`;
}

(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (let i = 0; i < cards.length; i++) {
    await p.setContent(render(cards[i], i), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    const f = path.join(outDir, `card${String(i + 1).padStart(2, '0')}.png`);
    await p.screenshot({ path: f });
    console.log(f);
  }
  await b.close();
})();
