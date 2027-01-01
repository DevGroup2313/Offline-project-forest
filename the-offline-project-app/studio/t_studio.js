// The Offline Project's Author Studio (30 December 2026; 1 January 2027: every edit goes into a copy, the main version kept as it was):
// opened from the Author key in the top bar, by Day and by Night; a part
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
  // words clicked on the page are written in where they are; the change is kept when the click goes elsewhere
  const lede = await p.evaluate(() => { const e = document.querySelector('#question .lede'); const r = e.getBoundingClientRect(); return [r.x + 30, r.y + 10]; });
  await p.mouse.move(lede[0], lede[1]); await p.waitForTimeout(150); await p.mouse.click(lede[0], lede[1]); await p.waitForTimeout(300);
  const writing = await p.evaluate(() => { const e = document.querySelector('[contenteditable="true"]'); return e ? e.className + '|' + e.tagName : null; });
  ok(/lede\|P/.test(writing || ''), 'a click on the words writes in them at once', writing);
  await p.keyboard.type(' An invented sentence for the check.');
  const title = await p.evaluate(() => { const e = document.querySelector('#question h1'); const r = e.getBoundingClientRect(); return [r.x + 40, r.y + 20]; });
  await p.mouse.click(title[0], title[1]); await p.waitForTimeout(400);
  ok(await p.evaluate(() => /An invented sentence for the check\./.test(document.querySelector('#question .lede').textContent) && window.__opLayer.local().length === 1), 'kept as one change when the click goes elsewhere');
  ok(await p.evaluate(() => { const e = document.querySelector('[contenteditable="true"]'); return !!e && e.tagName === 'H1'; }), 'the heading clicked is now being written in');
  await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok(await p.evaluate(() => !document.querySelector('[contenteditable="true"]') && window.__opLayer.local().length === 1), 'Escape leaves it as it was');
  // the paragraph chosen again, for what the panel does with it
  await p.mouse.click(lede[0], lede[1]); await p.waitForTimeout(300);
  const chosen = await p.evaluate(() => (document.querySelector('#opStudio .ops-kind') || {}).textContent);
  ok(/Paragraph/.test(chosen || ''), 'the paragraph chosen in the panel', chosen);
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
  ok(v.cur && v.list.includes('An invented committee') && v.kept, 'a new version made from the copy being edited, with its changes', v);
  await p.selectOption('#opStudio .ops-ver select', ''); await p.waitForTimeout(400);
  ok(await p.evaluate(() => window.__opLayer.version() === '' && !/An invented sentence/.test(document.querySelector('#question .lede').textContent)), 'the main version taken up again, unchanged by every edit (1 January 2027: edits go into a copy)');
  await p.evaluate(() => { const s = document.querySelector('#opStudio .ops-ver select'); const o = [...s.options].find(x => /^Working copy/.test(x.textContent)); s.value = o.value; s.dispatchEvent(new Event('change', { bubbles: true })); }); await p.waitForTimeout(400);
  // the change log, and one change undone
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(k => /Change log/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const n0 = await p.evaluate(() => document.querySelectorAll('#opStudio .ops-list li').length);
  await p.evaluate(() => { [...document.querySelectorAll('#opStudio .ops-body .key')].find(k => /Undo the last change/.test(k.textContent)).click(); }); await p.waitForTimeout(300);
  const n1 = await p.evaluate(() => document.querySelectorAll('#opStudio .ops-list li').length);
  ok(n0 >= 6 && n1 === n0 - 1, 'the change log lists each change; the last undone', [n0, n1]);
  // in an app's room the studio opens on that room's fields, as the original did
  await p.click('#authorKey'); await p.waitForTimeout(300);
  await p.evaluate(() => { location.hash = '#carpe-diem'; }); await p.waitForTimeout(1500);
  await p.click('#authorKey'); await p.waitForTimeout(500);
  const room = await p.evaluate(() => { const tab = [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(k => k.getAttribute('aria-selected') === 'true'); const d = document.querySelector('#opStudio details');
    return { tab: tab && tab.textContent, first: d && d.querySelector('summary').textContent, open: d && d.open, words: [...document.querySelectorAll('#opStudio .ops-card h3')].map(h => h.textContent) }; });
  ok(room.tab === 'Rooms' && /Carpe Diem/.test(room.first || '') && room.open && room.words.includes('The words of every room'), 'in a room, the studio opens on that room\'s fields and words', room);
  await p.evaluate(() => { location.hash = '#question'; }); await p.waitForTimeout(800);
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
