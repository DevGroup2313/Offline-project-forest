// The Offline Project's Author Studio keeps every version and every change (1 January 2027), in its Flexible editing; Strict stays as it was. Her words: "I want a way built-in to restore
// and undo any edits ... I want the app to actually save the current version and have the edits apply to another copy that isn't the main
// version so that I could potentially have a way to get back to my old work and versions of the app in case I want to compare them or
// accidently deleted an important section". Checked as she would do it: an edit made on the main version goes into a new copy and the
// main version stays as it was; a part deleted and Done, then brought back with Undo, gone again with Redo, back again with Cmd Z; a point
// of the history restored, and the restore undone; the copy made the main version, the main version as it was kept as a version; a
// version deleted and brought back from Deleted versions; two versions compared; everything still there when the page opens again; the
// studio's Author key always in the top bar; by Day and by Night. Invented words only; pictures for checks only.
// usage: node t_safekeeping.js <url of the packed hall> <out dir>
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 240)); } };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = [];
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  const open = async () => { await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opHall && !!window.__opLayer && !!document.getElementById('authorKey'), null, { timeout: 90000 }); await p.waitForTimeout(1200); };
  const keyIn = (sel, re) => p.evaluate(([sel, re]) => { const k = [...document.querySelectorAll(sel)].find(x => new RegExp(re).test(x.textContent.trim())); if (!k) return false; k.click(); return true; }, [sel, re.source]);
  const lede = () => p.evaluate(() => (document.querySelector('#question .lede') || {}).textContent || '');
  const ledeShown = () => p.evaluate(() => { const e = document.querySelector('#question .lede'); return !!e && getComputedStyle(e).display !== 'none'; });
  const ver = () => p.evaluate(() => window.__opLayer.version());
  const note = () => p.evaluate(() => (document.querySelector('#opStudio .ops-safe') || {}).textContent || '');
  await open();
  ok(await p.evaluate(() => { const k = document.getElementById('authorKey'); const r = k.getBoundingClientRect(); return getComputedStyle(k).display !== 'none' && r.width > 20 && r.top < 80; }), 'the Author key stands in the top bar, in plain view');
  await p.click('#authorKey'); await p.waitForTimeout(500);
  // the editing rules: Strict first, as the studio always was; Flexible at a press (her words, 1 January 2027)
  const rules = await p.evaluate(() => [...document.querySelectorAll('#opStudio .ops-mode .key')].map(k => k.textContent.trim() + '=' + k.getAttribute('aria-pressed')));
  ok(rules.join(',') === 'Strict=true,Flexible=false', 'the studio offers Strict and Flexible editing, Strict first', rules);
  ok(await p.evaluate(() => !document.querySelector('#opStudio .ops-undo') && ![...document.querySelectorAll('#opStudio .ops-tabs .key')].some(k => k.textContent.trim() === 'History')), 'Strict: no copies, no History, as the studio always was');
  const at0 = await p.evaluate(() => { const e = document.querySelector('#question h1'); const r = e.getBoundingClientRect(); return [r.x + 60, r.y + 20]; });
  await p.mouse.click(at0[0], at0[1]); await p.waitForTimeout(300); await p.keyboard.press('End'); await p.keyboard.type(' (strict)');
  await p.mouse.click(720, 880); await p.waitForTimeout(400); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  ok((await ver()) === '' && /\(strict\)/.test(await p.evaluate(() => document.querySelector('#question h1').textContent)), 'Strict: an edit goes straight into the main version');
  await p.evaluate(() => { const k = [...document.querySelectorAll('#opStudio .ops-mode .key')].find(x => x.textContent.trim() === 'Flexible'); k.click(); }); await p.waitForTimeout(400);
  ok(await p.evaluate(() => !!document.querySelector('#opStudio .ops-undo') && [...document.querySelectorAll('#opStudio .ops-tabs .key')].some(k => k.textContent.trim() === 'History')), 'Flexible chosen: Undo, Redo and History appear');
  ok(/main version stays as it is/.test(await note()), 'the studio says the main version stays as it is', await note());
  const orig = await lede();
  // 1. an edit on the main version goes into a new copy
  const at = await p.evaluate(() => { const e = document.querySelector('#question .lede'); const r = e.getBoundingClientRect(); return [r.x + 30, r.y + 10]; });
  await p.mouse.move(at[0], at[1]); await p.waitForTimeout(150); await p.mouse.click(at[0], at[1]); await p.waitForTimeout(300);
  await p.keyboard.press('End'); await p.keyboard.type(' An invented sentence kept in a copy.');
  const h1 = await p.evaluate(() => { const e = document.querySelector('#question h1'); const r = e.getBoundingClientRect(); return [r.x + 40, r.y + 20]; });
  await p.mouse.click(h1[0], h1[1]); await p.waitForTimeout(300); await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  const copyId = await ver();
  ok(copyId && /An invented sentence kept in a copy\./.test(await lede()) && /went into a new copy/.test(await note()), 'an edit made on the main version went into a new copy, and the studio says so', { copyId, note: await note() });
  await p.selectOption('#opStudio .ops-ver select', ''); await p.waitForTimeout(400);
  ok((await lede()) === orig, 'the main version is as it was');
  await p.selectOption('#opStudio .ops-ver select', copyId); await p.waitForTimeout(400);
  // 2. a part deleted (Done), then Undo, Redo, and Cmd Z
  await p.mouse.click(at[0], at[1]); await p.waitForTimeout(300); await p.keyboard.press('Escape'); await p.waitForTimeout(200);
  await p.mouse.click(at[0], at[1]); await p.waitForTimeout(300);
  await keyIn('#opStudio .ops-body .key', /^Delete it$/); await p.waitForTimeout(200);
  await keyIn('#opStudio .ops-body .ops-ask .key', /^Delete$/); await p.waitForTimeout(400);
  const delNow = await p.evaluate(() => !document.querySelector('#question .lede'));
  ok(delNow, 'a part deleted', delNow);
  await keyIn('#opStudio .ops-undo .key', /Undo/); await p.waitForTimeout(400);
  ok(/An invented sentence kept in a copy\./.test(await lede()), 'Undo in the studio\'s head brings the deleted part back');
  await keyIn('#opStudio .ops-undo .key', /Redo/); await p.waitForTimeout(400);
  ok(await p.evaluate(() => !document.querySelector('#question .lede')), 'Redo deletes it again');
  await p.mouse.click(720, 880); await p.keyboard.press(process.platform === 'darwin' ? 'Meta+z' : 'Control+z'); await p.waitForTimeout(400);
  ok(/An invented sentence kept in a copy\./.test(await lede()), 'Cmd or Ctrl Z brings it back too');
  // 3. the history: a point restored, and the restore undone
  await keyIn('#opStudio .ops-tabs .key', /^History$/); await p.waitForTimeout(400);
  const pts = await p.evaluate(() => [...document.querySelectorAll('#opStudio .ops-card')][0].querySelectorAll('.ops-list li').length);
  ok(pts >= 4, 'the history lists a point for each change', pts);
  await p.evaluate(() => { const li = [...[...document.querySelectorAll('#opStudio .ops-card')][0].querySelectorAll('.ops-list li')]; const last = li[li.length - 1]; const k = [...last.querySelectorAll('.key')].find(x => x.textContent.trim() === 'Restore'); if (k) k.click(); }); await p.waitForTimeout(500);
  const rest = await lede();
  ok(rest === orig && (await ver()) === copyId, 'the earliest point restored: the copy as it was made from the main version', rest.slice(-40));
  await keyIn('#opStudio .ops-undo .key', /Undo/); await p.waitForTimeout(400);
  ok(/An invented sentence kept in a copy\./.test(await lede()), 'and the restore undone: the edit is back');
  // 4. the copy made the main version; the main version as it was kept as a version of its own
  await keyIn('#opStudio .ops-undo .key', /Make this the main version/); await p.waitForTimeout(300);
  await keyIn('#opStudio .ops-ask .key', /Make it the main version/); await p.waitForTimeout(500);
  const vs = await p.evaluate(() => JSON.parse(localStorage.getItem('op:author:versions') || '[]').map(x => x.name));
  ok((await ver()) === '' && /An invented sentence kept in a copy\./.test(await lede()) && vs.some(n => /^The main version as it was/.test(n)), 'the copy made the main version; the one before kept as a version', vs);
  const wasId = await p.evaluate(() => JSON.parse(localStorage.getItem('op:author:versions') || '[]').filter(x => /^The main version as it was/.test(x.name))[0].id);
  await p.selectOption('#opStudio .ops-ver select', wasId); await p.waitForTimeout(400);
  ok((await lede()) === orig, 'the main version as it was opens as it was');
  // 5. a version deleted, then brought back from Deleted versions
  await keyIn('#opStudio .ops-ver .key', /^Delete$/); await p.waitForTimeout(200);
  await keyIn('#opStudio .ops-ask .key', /^(Delete|Yes, delete)/); await p.waitForTimeout(400);
  const gone = await p.evaluate(id => !JSON.parse(localStorage.getItem('op:author:versions') || '[]').some(x => x.id === id), wasId);
  await keyIn('#opStudio .ops-tabs .key', /^History$/); await p.waitForTimeout(400);
  const listed = await p.evaluate(() => /The main version as it was/.test([...document.querySelectorAll('#opStudio .ops-card')][2].textContent));
  ok(gone && listed, 'a deleted version goes to Deleted versions', { gone, listed });
  await p.evaluate(() => { const c = [...document.querySelectorAll('#opStudio .ops-card')][2]; const k = [...c.querySelectorAll('.key')].find(x => x.textContent.trim() === 'Bring back'); if (k) k.click(); }); await p.waitForTimeout(500);
  ok((await ver()) === wasId && (await lede()) === orig, 'and is brought back, with everything it held');
  // 6. two versions compared
  await keyIn('#opStudio .ops-tabs .key', /^History$/); await p.waitForTimeout(400);
  await p.evaluate(() => { const c = [...document.querySelectorAll('#opStudio .ops-card')][1]; const li = [...c.querySelectorAll('.ops-list li')].find(x => /^Main version/.test(x.querySelector('b').textContent) || /^The main version$/.test(x.querySelector('b').textContent) || x.querySelector('b').textContent === 'Main version'); const k = li && [...li.querySelectorAll('.key')].find(x => x.textContent.trim() === 'Compare'); if (k) k.click(); }); await p.waitForTimeout(500);
  const bar = await p.evaluate(() => { const b = document.getElementById('opsCmp'); return b ? [...b.querySelectorAll('.key')].map(k => k.textContent.trim()) : null; });
  ok(bar && bar.length === 3, 'Compare shows a bar that turns the page from one version to the other', bar);
  const diff = await p.evaluate(() => /Only in/.test(document.querySelector('#opStudio .ops-body').textContent));
  ok(diff, 'and lists the changes found in only one of them');
  await p.evaluate(() => { const k = [...document.querySelectorAll('#opsCmp .key')][1]; k.click(); }); await p.waitForTimeout(400);
  ok(/An invented sentence kept in a copy\./.test(await lede()), 'a press shows the other version');
  await p.screenshot({ path: path.join(out, 'compare-day.png') });
  await p.click('#themeKey'); await p.waitForTimeout(600); await p.screenshot({ path: path.join(out, 'compare-night.png') });
  ok(await p.evaluate(() => getComputedStyle(document.getElementById('opsCmp')).backgroundColor !== 'rgb(255, 253, 248)'), 'the compare bar takes the Night look');
  await p.click('#themeKey'); await p.waitForTimeout(400);
  await p.evaluate(() => { const k = [...document.querySelectorAll('#opsCmp .key')].find(x => /Stop comparing/.test(x.textContent)); k.click(); }); await p.waitForTimeout(300);
  ok(await p.evaluate(() => !document.getElementById('opsCmp')), 'Stop comparing takes the bar away');
  // 7. everything kept when the page opens again
  await open();
  const kept = await p.evaluate(() => ({ versions: JSON.parse(localStorage.getItem('op:author:versions') || '[]').length, archive: Object.keys(JSON.parse(localStorage.getItem('op:author:archive') || '{}')).length, hist: !!localStorage.getItem('op:author:hist:main') }));
  ok(kept.versions >= 2 && kept.archive >= 2 && kept.hist, 'every version, every change and every history kept on this device', kept);
  // 8. the Author key in sight and labelled at every size her apps open at: a Mac, a small window, an iPad, a Fire tablet and an iPhone
  const { devices } = require('playwright');
  for (const [name, o] of [['Mac', { viewport: { width: 1440, height: 900 } }], ['small window', { viewport: { width: 1024, height: 700 } }], ['iPad', devices['iPad (gen 7)']], ['Fire tablet', { viewport: { width: 800, height: 1280 }, isMobile: true, hasTouch: true }], ['iPhone', devices['iPhone 13']]]) {
    const c2 = await b.newContext(o); const q = await c2.newPage(); await q.goto(url, { waitUntil: 'load' }); await q.waitForFunction(() => !!window.__opHall && !!document.getElementById('authorKey'), null, { timeout: 90000 }); await q.waitForTimeout(800);
    const k = await q.evaluate(() => { const e = document.getElementById('authorKey'), r = e.getBoundingClientRect(), w = e.querySelector('.word'); const hit = document.elementFromPoint(r.left + r.width / 2, r.top + r.height / 2);
      return { inView: r.width > 0 && r.left >= 0 && r.right <= innerWidth && r.top >= 0 && r.bottom <= innerHeight, pressable: !!hit && (hit === e || e.contains(hit)), word: w && getComputedStyle(w).display !== 'none' ? w.textContent.trim() : '' }; });
    ok(k.inView && k.pressable && k.word === 'Author', 'the Author key in sight, pressable and labelled on ' + name, k); await c2.close(); }
  ok(errs.length === 0, 'no page error', errs.slice(0, 3));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})().catch(e => { console.log('FAILED', e.message); process.exit(2); });
