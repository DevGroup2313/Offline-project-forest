// The Offline Project's Author Studio in every language of the hall (1 January 2027): an edit of the page's words belongs to the
// language it was made in; an English edit is English (UK) and English (US) alike, and leaves another language's words as they are;
// the studio's choice of the language it writes in lists every language of the hall. Invented words only; pictures for checks only.
// usage: node t_studio_lang.js <url of the packed hall> <out dir>
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 220)); } };
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = [];
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } }); const p = await ctx.newPage();
  p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opHall && !!window.__opTabs && !!document.getElementById('authorKey'), null, { timeout: 90000 }); await p.waitForTimeout(1500);
  const choose = async l => { await p.click('#langKey'); await p.waitForTimeout(250); await p.click('#langMenu .lm-o[data-lang="' + l + '"]'); await p.waitForTimeout(800); };
  const lede = () => p.evaluate(() => (document.querySelector('#question .lede') || {}).textContent || '');
  async function write(words) {
    const at = await p.evaluate(() => { const e = document.querySelector('#question .lede'); const r = e.getBoundingClientRect(); return [r.x + 30, r.y + 10]; });
    await p.mouse.move(at[0], at[1]); await p.waitForTimeout(150); await p.mouse.click(at[0], at[1]); await p.waitForTimeout(300);
    await p.keyboard.press('End'); await p.keyboard.type(words);
    const h = await p.evaluate(() => { const e = document.querySelector('#question h1'); const r = e.getBoundingClientRect(); return [r.x + 40, r.y + 20]; });
    await p.mouse.click(h[0], h[1]); await p.waitForTimeout(300); await p.keyboard.press('Escape'); await p.waitForTimeout(300);
  }
  await choose('es');
  const es0 = await lede();
  await p.click('#authorKey'); await p.waitForTimeout(500);
  await write(' Una frase inventada para la prueba.');
  const op1 = await p.evaluate(() => { const l = window.__opLayer.local(); return l[l.length - 1] || {}; });
  ok(op1.t === 'html' && op1.lang === 'es' && /Una frase inventada/.test(op1.html || ''), 'an edit made in Spanish is kept as Spanish', { t: op1.t, lang: op1.lang });
  await choose('en'); const en0 = await lede();
  ok(!/Una frase inventada/.test(en0) && /My central claim concerns timing/.test(en0), 'in English the paragraph keeps its English words', en0.slice(0, 70));
  await choose('es');
  ok(/Una frase inventada/.test(await lede()) && (await lede()).indexOf(es0.trim().slice(0, 30)) >= 0, 'back in Spanish, the Spanish edit is there', (await lede()).slice(0, 90));
  await choose('en');
  await write(' An invented sentence for the check.');
  const op2 = await p.evaluate(() => { const l = window.__opLayer.local(); return l[l.length - 1] || {}; });
  ok(op2.lang === 'en' && /An invented sentence/.test(op2.html || ''), 'an edit made in English (UK) is kept as English', op2.lang);
  await choose('en-US');
  ok(/An invented sentence for the check\./.test(await lede()), 'English (US) shows the English edit too', (await lede()).slice(-60));
  await choose('fr');
  const fr = await lede();
  ok(/Ma thèse centrale porte sur le moment/.test(fr) && !/An invented sentence/.test(fr) && !/Una frase inventada/.test(fr), 'in French the French words stay, with neither edit over them', fr.slice(0, 70));
  // the language the studio writes in: every language of the hall
  await p.evaluate(() => { const t = [...document.querySelectorAll('#opStudio button, #opStudio .key')].find(x => /^(Rooms|Salles)$/.test(x.textContent.trim())); if (t) t.click(); }); await p.waitForTimeout(500);
  const langs = await p.evaluate(() => [...document.querySelectorAll('#opStudio .ops-lang .key')].map(k => k.getAttribute('lang')));
  ok(langs.length === 9 && langs.indexOf('en-US') >= 0 && langs.indexOf('ht') >= 0 && langs.indexOf('de') >= 0, 'the studio writes in every language of the hall', langs);
  const wl = await p.evaluate(() => { const k = document.querySelector('#opStudio .ops-lang .key[aria-pressed="true"]'); return k ? k.getAttribute('lang') : null; });
  ok(wl === 'fr', 'and writes in the language the hall is in (French here)', wl);
  await p.screenshot({ path: path.join(out, 'studio-rooms-languages.png') });
  // the edits are kept when the page opens again
  await p.reload({ waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opHall && !!window.__opTabs, null, { timeout: 90000 }); await p.waitForTimeout(1200);
  await choose('es');
  ok(/Una frase inventada/.test(await lede()), 'after the page opens again, the Spanish edit is still there');
  // the studio speaks the hall's language too (1 January 2027): its title, its Author key and its editing rules, in each language
  const WANT = { es: ['Estudio del autor', 'Autor', 'Reglas de edición'], de: ['Autorenstudio', 'Autor', 'Bearbeitungsregeln'], ht: ['Atelye Otè', 'Otè', 'Règ pou modifye'],
    pt: ['Estúdio do autor', 'Autor', 'Regras de edição'], it: ['Studio dell’autore', 'Autore', 'Regole di modifica'], nl: ['Auteursstudio', 'Auteur', 'Bewerkingsregels'],
    fr: null, 'en-US': ['Author Studio', 'Author', 'Editing rules'], en: ['Author Studio', 'Author', 'Editing rules'] };
  if (!(await p.evaluate(() => !document.getElementById('opStudio').hidden))) { await p.click('#authorKey'); await p.waitForTimeout(500); }
  for (const l of Object.keys(WANT)) { if (!WANT[l]) continue; await choose(l); await p.waitForTimeout(900);
    const got = await p.evaluate(() => [(document.querySelector('#opStudio h2') || {}).textContent || '', (document.querySelector('#authorKey .word') || {}).textContent || '',
      ((document.querySelector('#opStudio .ops-mode .hint') || {}).textContent || '').replace(/:$/, '')]);
    ok(got[0].trim() === WANT[l][0] && got[1].trim() === WANT[l][1] && got[2].trim() === WANT[l][2], 'the studio speaks ' + l + ': ' + got.join(' · '), got); }
  await choose('en-US'); await p.evaluate(() => { const k = [...document.querySelectorAll('#opStudio .ops-tabs .key')].find(x => x.textContent.trim() === 'Look'); if (k) k.click(); }); await p.waitForTimeout(400);
  const us = await p.evaluate(() => { const t = document.getElementById('opStudio').textContent; return { colors: /Colors/.test(t), colours: /Colours/.test(t) }; });
  ok(us.colors && !us.colours, 'in English (US) the studio writes Colors, in its own spelling', us);
  await choose('en');
  ok(errs.length === 0, 'no page error', errs.slice(0, 3));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
