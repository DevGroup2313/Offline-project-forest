// The Offline Project's parts as tabs in its own top bar (30 December 2026): one part at a time; each tab opens its part alone and
// is marked; the references are the last tab; each part ends with the way before and after; on a narrower window the tabs stand on a
// second row of the bar; an app's room still opens; with the Author Studio open the tabs still lead; no page error.
// Pictures for checks only. usage: node t_tabs.js <url of the packed hall> <out dir>
const pw = require('/opt/node-tools/node_modules/playwright');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 200)); } };
(async () => {
  const b = await pw.chromium.launch(); const errs = [];
  async function open(w, h) { const ctx = await b.newContext({ viewport: { width: w, height: h } }); const p = await ctx.newPage(); p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opTabs, null, { timeout: 60000 }); await p.waitForTimeout(2000); return p; }
  let p = await open(1440, 900);
  const on = () => p.evaluate(() => [...document.querySelectorAll('#hall > section')].filter(s => getComputedStyle(s).display !== 'none').map(s => s.id));
  ok(JSON.stringify(await on()) === '["question"]', 'one part at a time: the question first', await on());
  const tabs = await p.evaluate(() => [...document.querySelectorAll('#nav a')].map(a => a.textContent.trim()));
  ok(tabs.length === 7 && tabs[6] === 'References', 'the top bar\'s tabs, the references last', tabs);
  await p.click('#nav a[href="#study"]'); await p.waitForTimeout(500);
  ok(JSON.stringify(await on()) === '["study"]' && await p.evaluate(() => document.querySelector('#nav a.on').getAttribute('href') === '#study' && scrollY === 0), 'a tab opens its part alone, marked, at its top');
  const turn = await p.evaluate(() => [...document.querySelectorAll('.opt-turn .key')].map(k => k.textContent));
  ok(turn.length === 2 && /The argument/.test(turn[0]) && /The instruments/.test(turn[1]), 'the part ends with the way before and after', turn);
  await p.screenshot({ path: out + '/tabs_study_day.png' });
  await p.click('.opt-turn .key.nx'); await p.waitForTimeout(500);
  ok(JSON.stringify(await on()) === '["instruments"]', 'After opens the next part');
  await p.click('#nav a[href="#sources"]'); await p.waitForTimeout(500);
  ok(JSON.stringify(await on()) === '["sources"]', 'the references open as a tab');
  await p.evaluate(() => { location.hash = '#carpe-diem'; }); await p.waitForTimeout(1500);
  ok(await p.evaluate(() => document.documentElement.classList.contains('in-room') && !document.getElementById('room').hidden), 'an app\'s room still opens');
  await p.evaluate(() => { location.hash = '#argument'; }); await p.waitForTimeout(700);
  ok(JSON.stringify(await on()) === '["argument"]' && await p.evaluate(() => !document.documentElement.classList.contains('in-room')), 'and the hall comes back at the part asked for');
  if (await p.$('#authorKey')) {   /* (the apps carry the Author Studio; the website does not) */
    await p.click('#authorKey'); await p.waitForTimeout(400);
    await p.click('#nav a[href="#principles"]'); await p.waitForTimeout(500);
    ok(JSON.stringify(await on()) === '["principles"]' && !(await p.evaluate(() => !!document.querySelector('[contenteditable="true"]'))), 'with the studio open, the tabs still lead');
    await p.click('#themeKey'); await p.waitForTimeout(600); await p.click('#authorKey'); await p.waitForTimeout(300);
  } else { await p.click('#nav a[href="#principles"]'); await p.waitForTimeout(500); ok(JSON.stringify(await on()) === '["principles"]', 'the website: the principles tab'); await p.click('#themeKey'); await p.waitForTimeout(600); }
  await p.screenshot({ path: out + '/tabs_principles_night.png' });
  await p.context().close();
  p = await open(900, 900);
  const narrow = await p.evaluate(() => { const n = document.getElementById('nav'); const r = n.getBoundingClientRect(); return { shown: getComputedStyle(n).display !== 'none', h: Math.round(r.height), y: Math.round(r.y) }; });
  ok(narrow.shown && narrow.h > 20, 'on a narrower window the tabs stand on a second row of the bar', narrow);
  await p.screenshot({ path: out + '/tabs_narrow_day.png' });
  await p.context().close();
  p = await open(390, 844);
  const phone = await p.evaluate(() => { const n = document.getElementById('nav'); return getComputedStyle(n).display !== 'none' && n.scrollWidth > n.clientWidth - 2; });
  ok(phone, 'on a phone the tabs scroll across the bar');
  await p.screenshot({ path: out + '/tabs_phone_day.png' });
  await p.context().close();
  ok(errs.length === 0, 'no page error', errs);
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(2); });
