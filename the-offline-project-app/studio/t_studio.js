// The Offline Project's Author Studio (30 December 2026): opened from the Author key in the top bar, by Day and by Night; a part
// chosen on the page and rewritten on the page; hidden and shown again; a paragraph added; an app left out of a version and brought
// back; the accent changed; a version made and the main one taken up again; the change log and an undo; the changes kept after the
// page opens again; no page error. Invented words only; pictures for checks only.
// usage: node t_studio.js <url of the packed hall> <out dir>
const pw = require('/opt/node-tools/node_modules/playwright');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 200)); } };
(async () => {
  const b = await pw.chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  const open = async () => {
    await p.goto(url, { waitUntil: 'load', timeout: 120000 });
    await p.waitForFunction(() => !!(window.__opStudio && document.getElementById('authorKey')), null, { timeout: 60000 });
    await p.waitForTimeout(2500);
  };
  await open();
  const keys = await p.evaluate(() => [...document.querySelectorAll('.bar .minikeys .key')].filter(k => getComputedStyle(k).display !== 'none').map(k => k.id));
  ok(keys[0] === 'authorKey' && keys.includes('langKey') && keys.includes('themeKey'), 'the top bar shows Author beside the language and the light', keys);
  await p.click('#authorKey'); await p.waitForTimeout(500);
  ok(await p.evaluate(() => !document.getElementById('opStudio').hidden && document.documentElement.classList.contains('op-authoring')), 'Author opens the studio');
  await p.screenshot({ path: out + '/studio_day.png' });
  // a part chosen on the page, and rewritten on the page itself
  await p.click('#opStudio .ops-body .key.pri'); await p.waitForTimeout(200);
  const lede = await p.evaluate(() => { const e = document.querySelector('#question .lede'); const r = e.getBoundingClientRect(); return [r.x + 20, r.y + r.height / 2]; });
  await p.mouse.move(lede[0], lede[1]); await p.waitForTimeout(150); await p.mouse.click(lede[0], lede[1]); await p.waitForTimeout(300);
  // (words inside the paragraph may be chosen first: the part around them is then chosen, as she would)
  for (let i = 0; i < 3; i++) { const k = await p.evaluate(() => (document.querySelector('#opStudio .ops-kind') || {}).textContent); if (k !== 'Words') break;
    await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Choose the part around it/.test(k.textContent)).click(); }); await p.waitForTimeout(200); }
  const chosen = await p.evaluate(() => document.querySelector('#opStudio .ops-kind') && document.querySelector('#opStudio .ops-kind').textContent);
  ok(/Paragraph/.test(chosen || ''), 'a paragraph chosen on the page', chosen);
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Rewrite it on the page/.test(k.textContent)).click(); });
  await p.waitForTimeout(200);
  await p.keyboard.press('End'); await p.keyboard.type(' An invented sentence for the check.');
  await p.evaluate(() => { [...document.querySelectorAll('#opsInline .key')].find(k => /Done/.test(k.textContent)).click(); }); await p.waitForTimeout(400);
  ok(await p.evaluate(() => /An invented sentence for the check\./.test(document.querySelector('#question .lede').textContent) && window.__opLayer.local().length === 1), 'the words rewritten on the page, kept as one change');
  // hidden, then shown again
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Hide in this version/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const hid = await p.evaluate(() => ({ d: getComputedStyle(document.querySelector('#question .lede')).display, steps: window.__opLayer.local().map(o => o.t + ':' + (o.el || '')), sel: document.querySelector('#question .lede').getAttribute('data-op'), cls: document.querySelector('#question .lede').className }));
  const faded = await p.evaluate(() => +getComputedStyle(document.querySelector('#question .lede')).opacity);
  await p.click('#authorKey'); await p.waitForTimeout(300);
  const gone = await p.evaluate(() => getComputedStyle(document.querySelector('#question .lede')).display);
  await p.click('#authorKey'); await p.waitForTimeout(300);
  ok(/op-hid/.test(hid.cls) && faded < 0.5 && gone === 'none', 'hidden in this version: gone for readers, faded while the author edits', [hid, faded, gone]);
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Show again/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !/op-hid/.test(document.querySelector('#question .lede').className)), 'shown again');
  // a paragraph added after it
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /^A paragraph$/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => { const n = document.querySelector('#question .lede').nextElementSibling; return n && n.tagName === 'P' && n.hasAttribute('data-op') && /New words/.test(n.textContent); }), 'a paragraph added after it, itself a part to choose');
  // rooms: an app left out of this version, then brought back
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(k => /Rooms/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const apps = await p.evaluate(() => [...document.querySelectorAll('#opStudio .ops-app .nm')].map(e => e.textContent));
  ok(apps.length >= 4, 'the rooms list the apps this version shows', apps);
  await p.evaluate(() => { const c = document.querySelectorAll('#opStudio .ops-app input[type=checkbox]'); c[c.length - 1].click(); }); await p.waitForTimeout(400);
  ok(await p.evaluate(() => Object.keys(window.__opHall.state().hidden || {}).length === 1), 'an app left out of this version');
  await p.evaluate(() => { const c = document.querySelectorAll('#opStudio .ops-app input[type=checkbox]'); c[c.length - 1].click(); }); await p.waitForTimeout(400);
  ok(await p.evaluate(() => Object.keys(window.__opHall.state().hidden || {}).length === 0), 'and brought back');
  // look: the accent by Day and by Night
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(k => /Look/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  await p.evaluate(() => { const i = document.querySelector('#opStudio input[type=color]'); i.value = '#2f6f5e'; i.dispatchEvent(new Event('change', { bubbles: true })); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => /#2f6f5e/.test((document.getElementById('op-look') || {}).textContent || '')), 'the accent changed at once');
  // versions: a new one from the main version, then the main one again
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-ver .key')].find(k => /New version/.test(k.textContent)).click(); }); await p.waitForTimeout(200);
  await p.fill('#opStudio .ops-ask input[type=text]', 'An invented committee');
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-ask .key')].find(k => /Make it/.test(k.textContent)).click(); }); await p.waitForTimeout(400);
  const v = await p.evaluate(() => ({ cur: window.__opLayer.version(), list: JSON.parse(localStorage.getItem('op:author:versions') || '[]').map(x => x.name), kept: /An invented sentence/.test(document.querySelector('#question .lede').textContent) }));
  ok(v.cur && v.list.includes('An invented committee') && v.kept, 'a new version made from the main one, with its changes', v);
  await p.selectOption('#opStudio .ops-ver select', ''); await p.waitForTimeout(400);
  ok(await p.evaluate(() => window.__opLayer.version() === ''), 'the main version taken up again');
  // the change log, and one change undone
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(k => /Change log/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const n0 = await p.evaluate(() => document.querySelectorAll('#opStudio .ops-list li').length);
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Undo the last change/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const n1 = await p.evaluate(() => document.querySelectorAll('#opStudio .ops-list li').length);
  ok(n0 >= 6 && n1 === n0 - 1, 'the change log lists each change; the last undone', [n0, n1]);
  // by Night
  await p.click('#themeKey'); await p.waitForTimeout(700);
  await p.screenshot({ path: out + '/studio_night.png' });
  ok(await p.evaluate(() => /^(night|dark)$/.test(document.documentElement.getAttribute('data-theme')) && getComputedStyle(document.getElementById('opStudio')).backgroundColor !== 'rgb(248, 245, 239)'), 'the studio takes the Night look');
  // the page opened again: the changes kept on this device
  await open();
  ok(await p.evaluate(() => /An invented sentence for the check\./.test(document.querySelector('#question .lede').textContent)), 'the changes kept when the app opens again');
  ok(errs.length === 0, 'no page error', errs);
  console.log(pass + ' passed, ' + fail + ' failed');
  await b.close(); process.exit(fail ? 1 : 0);
})().catch((e) => { console.log('FAILED', e.message); process.exit(2); });
