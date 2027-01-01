// The Offline Project's hall in every language (1 January 2027). Her words (29 December 2026): "translate the Offline Project apps
// into all 8 languages that the apps are available in as well as both American English and British English for full parity and
// consistency." Chosen as a reader chooses it, from the language list: the page says its language; the research question, the top
// bar, the tabs and a room speak it; English (US) spells as Americans do and leaves the references as they were published; nothing
// runs off the page on a computer or a phone; by Day and by Night; no page error. Pictures for checks only. (The spelling is read
// from every part, shown or not: the tabs show one part at a time.)
// usage: node t_lang.js <url of a hall> <out dir>
const { chromium } = require('playwright');
const fs = require('fs'); const path = require('path');
const [url, out] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 220)); } };
const L = {
  'en':    { tag: 'en-GB', name: 'English (UK)', q: 'How does the outsourcing', nav: 'The question', after: 'After', tour: 'Start the guided tour', about: 'Carpe Diem plans and carries' },
  'en-US': { tag: 'en-US', name: 'English (US)', q: 'How does the outsourcing', nav: 'The question', after: 'After', tour: 'Start the guided tour', about: 'Carpe Diem plans and carries' },
  'fr':    { tag: 'fr', name: 'Français', q: 'Comment l’externalisation', nav: 'La question', after: 'Après', tour: 'Lancer la visite guidée', about: 'Carpe Diem organise et porte' },
  'ht':    { tag: 'ht', name: 'Kreyòl', q: 'Ki jan lefèt', nav: 'Kesyon an', after: 'Apre', tour: 'Kòmanse vizit gide a', about: 'Carpe Diem planifye e pote' },
  'es':    { tag: 'es', name: 'Español', q: '¿Cómo afecta', nav: 'La pregunta', after: 'Siguiente', tour: 'Iniciar la visita guiada', about: 'Carpe Diem planifica y sostiene' },
  'pt':    { tag: 'pt-BR', name: 'Português', q: 'Como a terceirização', nav: 'A pergunta', after: 'Próximo', tour: 'Iniciar a visita guiada', about: 'O Carpe Diem planeja' },
  'it':    { tag: 'it', name: 'Italiano', q: 'In che modo', nav: 'La domanda', after: 'Dopo', tour: 'Avvia la visita guidata', about: 'Carpe Diem pianifica e accompagna' },
  'nl':    { tag: 'nl', name: 'Nederlands', q: 'Hoe beïnvloedt', nav: 'De vraag', after: 'Volgende', tour: 'Rondleiding starten', about: 'Carpe Diem plant en draagt' },
  'de':    { tag: 'de', name: 'Deutsch', q: 'Wie wirkt sich', nav: 'Die Frage', after: 'Weiter', tour: 'Führung starten', about: 'Carpe Diem plant und trägt' },
};
(async () => {
  fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const errs = [];
  async function open(w, h, theme) {
    const ctx = await b.newContext({ viewport: { width: w, height: h }, colorScheme: theme === 'night' ? 'dark' : 'light' }); const p = await ctx.newPage();
    p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
    await p.goto(url, { waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opHall && !!window.__opTabs, null, { timeout: 90000 }); await p.waitForTimeout(1500);
    return { ctx, p };
  }
  async function choose(p, l) {
    await p.click('#langKey'); await p.waitForTimeout(250);
    await p.click('#langMenu .lm-o[data-lang="' + l + '"]'); await p.waitForTimeout(700);
  }
  const { ctx, p } = await open(1440, 900, 'day');
  const listed = await p.evaluate(() => { document.getElementById('langKey').click(); const o = [...document.querySelectorAll('#langMenu .lm-o')].map(x => x.getAttribute('data-lang') + '=' + x.textContent.trim()); document.getElementById('langKey').click(); return o; });
  ok(listed.length === 9 && Object.keys(L).every(l => listed.indexOf(l + '=' + L[l].name) >= 0), 'the language list offers all nine, each in its own words', listed);
  for (const l of Object.keys(L)) {
    await choose(p, l);
    const r = await p.evaluate(() => ({ lang: document.documentElement.lang, q: (document.getElementById('q') || {}).textContent || '',
      nav: (document.querySelector('#nav a[href="#question"]') || {}).textContent || '', key: document.getElementById('langKey').textContent.trim(),
      after: [...document.querySelectorAll('.opt-turn a, .opt-turn span')].map(x => x.textContent).join(' | '),
      wide: document.documentElement.scrollWidth - window.innerWidth }));
    const E = L[l];
    ok(r.lang === E.tag, l + ': the page says its language (' + E.tag + ')', r.lang);
    ok(r.q.trim().indexOf(E.q) === 0, l + ': the research question in its words', r.q.slice(0, 60));
    ok(r.nav.trim() === E.nav && r.key.indexOf(E.name) >= 0, l + ': the top bar in its words, the key naming it', [r.nav, r.key]);
    ok(r.after.indexOf(E.after) >= 0, l + ': the tabs\' way to the next part in its words', r.after.slice(0, 80));
    ok(r.wide <= 1, l + ': nothing runs off the page on a computer', r.wide);
  }
  // English (US): American spelling, the references as they were published
  await choose(p, 'en-US');
  const us = await p.evaluate(() => { const t = document.getElementById('hall').textContent.replace(/\s+/g, ' '); return { judgment: /own judgment/.test(t), characterized: /be characterized\?/.test(t), modeling: /multilevel modeling/.test(t),
    britishLeft: /own judgement|characterised|multilevel modelling/.test(t), ref: /Judgement of Taste/.test(t) }; });
  ok(us.judgment && us.characterized && us.modeling && !us.britishLeft, 'English (US): judgment, characterized, modeling, and no British spelling left', us);
  ok(us.ref, 'English (US): Bourdieu\'s title keeps its own spelling (Judgement of Taste)', us.ref);
  await choose(p, 'en');
  const gb = await p.evaluate(() => { const t = document.getElementById('hall').textContent.replace(/\s+/g, ' '); return /own judgement/.test(t) && /be characterised\?/.test(t); });
  ok(gb, 'English (UK): the hall\'s own British spelling back', gb);
  // a room in another language
  await choose(p, 'de');
  await p.evaluate(() => { location.hash = '#carpe-diem'; }); await p.waitForTimeout(1500);
  const room = await p.evaluate(() => ({ about: (document.getElementById('roomAbout') || {}).textContent || '', tour: (document.getElementById('tourKey') || {}).textContent || '',
    tryH: (document.getElementById('tryH') || {}).textContent || '' }));
  ok(room.about.indexOf(L.de.about) === 0 && room.tour.trim() === L.de.tour && room.tryH.trim() === 'Probieren Sie das', 'a room in German: its words, its keys and Try this', room);
  await p.screenshot({ path: path.join(out, 'lang-de-room-day.png') });
  await p.evaluate(() => { location.hash = '#question'; }); await p.waitForTimeout(1200);
  await choose(p, 'es'); await p.screenshot({ path: path.join(out, 'lang-es-day.png') });
  // the choice is kept: the hall opens again in it
  await p.reload({ waitUntil: 'load' }); await p.waitForFunction(() => !!window.__opHall && !!window.__opTabs, null, { timeout: 90000 }); await p.waitForTimeout(1200);
  ok(await p.evaluate(() => document.documentElement.lang === 'es'), 'the language chosen is kept: the hall opens again in Spanish');
  await ctx.close();
  // by Night, and on a phone
  const n = await open(1440, 900, 'night'); await choose(n.p, 'nl');
  const nt = await n.p.evaluate(() => ({ theme: document.documentElement.getAttribute('data-theme'), q: (document.getElementById('q') || {}).textContent || '' }));
  ok(/night|dark/.test(nt.theme || '') && nt.q.indexOf(L.nl.q) === 0, 'by Night: the hall in Dutch, in its Night look', nt);
  await n.p.screenshot({ path: path.join(out, 'lang-nl-night.png') }); await n.ctx.close();
  const ph = await open(390, 844, 'day');
  for (const l of ['de', 'pt', 'ht']) { await choose(ph.p, l); const w = await ph.p.evaluate(() => document.documentElement.scrollWidth - window.innerWidth); ok(w <= 1, l + ': nothing runs off the page on a phone', w); }
  await ph.p.screenshot({ path: path.join(out, 'lang-ht-phone.png') }); await ph.ctx.close();
  ok(errs.length === 0, 'no page error', errs.slice(0, 3));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
