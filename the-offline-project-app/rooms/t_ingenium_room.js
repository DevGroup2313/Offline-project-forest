// THE OFFLINE PROJECT  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
// NO LICENCE IS GRANTED. See LICENCE.txt.
// The Ingenium room: its committee demo opens in the hall at the build named, wearing the hall's shim, with its committee's terms
// and its copy code, and every file it keeps beside its page (carried-ing-*.txt, since Ingenium 9.17) is reached from the room at
// the length and fingerprint the page names, as the page itself reads them the first time it wants them.
//   node t_ingenium_room.js http://127.0.0.1:PORT/index.html VERSION
const { chromium } = require('playwright');
const [url, version] = process.argv.slice(2);
let pass = 0, fail = 0;
const ok = (c, what, got) => { if (c) { pass++; console.log('PASS', what); } else { fail++; console.log('FAIL', what, got === undefined ? '' : JSON.stringify(got).slice(0, 300)); } };
(async () => {
  const b = await chromium.launch(); const errs = [];
  const p = await (await b.newContext({ viewport: { width: 1440, height: 900 } })).newPage();
  p.on('pageerror', e => errs.push(String(e).slice(0, 200)));
  await p.goto(url.split('#')[0] + '#ingenium', { waitUntil: 'load' });
  let gone = false;
  for (let i = 0; i < 180 && !gone; i++) { await p.waitForTimeout(1000); gone = await p.evaluate(() => { const v = document.getElementById('veil'); return !!v && v.getAttribute('data-gone') === '1'; }); }
  ok(gone, 'the Ingenium room finishes opening');
  let fr = null;
  for (const x of p.frames()) { try { if (await x.evaluate(() => typeof window.ING_VERSION === 'string')) { fr = x; break; } } catch (e) {} }
  ok(!!fr, 'its frame holds Ingenium\'s page');
  if (!fr) { await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(1); }
  const r = await fr.evaluate(() => ({ v: window.ING_VERSION, ed: window.ING_EDITION, shim: !!window.__opShimP, terms: !!document.getElementById('ing-committee-js'),
    copy: document.documentElement.outerHTML.indexOf('IN-YMBQY5') >= 0, base: document.baseURI, body: document.body ? document.body.children.length : 0 }));
  ok(r.v === version && r.ed === 'demo', 'it is Ingenium ' + version + '\'s demo edition', r);
  ok(r.shim && r.terms && r.copy, 'it wears the hall\'s shim, with the committee\'s terms and its copy code', r);
  const files = await fr.evaluate(async () => {
    const hex = a => Array.prototype.map.call(new Uint8Array(a), x => ('0' + x.toString(16)).slice(-2)).join('');
    const out = [];
    for (const el of document.querySelectorAll('[data-side]')) {
      const names = el.getAttribute('data-side').split(',').map(s => s.trim()).filter(Boolean);
      let total = 0; const chunks = [];
      for (const n of names) { const res = await fetch(n); if (!res.ok) { out.push({ id: el.id, n, status: res.status }); continue; } const buf = await res.arrayBuffer(); chunks.push(new Uint8Array(buf)); total += buf.byteLength; }
      const all = new Uint8Array(total); let at = 0; chunks.forEach(c => { all.set(c, at); at += c.length; });
      const sha = hex(await crypto.subtle.digest('SHA-256', all));
      out.push({ id: el.id, n: names.join(','), bytes: total, want: +el.getAttribute('data-defer-bytes') || null, sha: sha === el.getAttribute('data-side-sha256') });
    }
    return out;
  });
  ok(files.length >= 5 && files.every(x => x.sha && (!x.want || x.bytes === x.want)), 'every file beside its page is reached from the room, whole (' + files.length + ')', files.filter(x => !x.sha || (x.want && x.bytes !== x.want)));
  ok(errs.length === 0, 'no page error in the hall', errs.slice(0, 4));
  await b.close(); console.log(pass + ' passed, ' + fail + ' failed'); process.exit(fail ? 1 : 0);
})();
