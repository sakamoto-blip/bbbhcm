// 変更したスライドだけを撮る（画面確認用）。
// 使い方: node tools/shot.cjs <deck.html> <出力フォルダ> '[[スライド番号,[クリック回数,...]],...]' [待ちms]
// 例:   node tools/shot.cjs ch02_eisei.html /tmp/shots '[[13,[0,4]],[16,[7]]]'
const {chromium} = require('playwright'); const path = require('path'); const fs = require('fs');
(async () => {
  const [deck, out, planJson, wait] = process.argv.slice(2);
  const plan = JSON.parse(planJson); fs.mkdirSync(out, {recursive: true});
  const b = await chromium.launch();
  for (const [sl, steps] of plan) for (const st of steps) {
    const p = await b.newPage({viewport: {width: 1920, height: 1080}});
    await p.goto('file://' + path.resolve(deck) + '#s' + sl); await p.waitForTimeout(600);
    for (let i = 0; i < st; i++) { await p.keyboard.press('ArrowRight'); await p.waitForTimeout(250); }
    await p.waitForTimeout(+(wait || 2500));
    const f = path.join(out, `s${sl}_${st}.png`); await p.screenshot({path: f}); console.log(f); await p.close();
  }
  await b.close();
})();
