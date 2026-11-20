LUCERNA  |  Copyright (c) 2026 Yannie D. Forest. All rights reserved.
NO LICENCE IS GRANTED. No copying, adaptation, redistribution, reverse engineering or commercial use
without the author's written permission. The parts carried inside under their own licences (WordNet, SCOWL,
citeproc-js, the CSL styles, PDF.js and the fonts) keep them: see `vendor/` and `fonts/`.

# Lucerna: the Offline Project's search engine (working name)

> **Working name, seal and colours.** The owner has asked for new choices of name, seal and colours (Stage 2); the
> chosen ones replace these in Stage 4. Everything else here is the app as it stands.

A search engine in the family of Carpe Diem, The Forge, Ingenium and Inkwell, with no AI anywhere in it.

- **Everyday**: the open web (Marginalia, an independent non-commercial index), Wikipedia with Wikidata's facts,
  pictures (Openverse, Wikimedia Commons), books (Open Library), places (OpenStreetMap), news (GDELT, Hacker News),
  questions and answers (Stack Exchange), code (GitHub), a dictionary (WordNet on the device, Wiktionary online) and
  the Internet Archive. "Search elsewhere" opens Google with its "Web" results only and DuckDuckGo without AI.
- **Scholarly**: OpenAlex, Crossref, Europe PMC, PubMed, DOAJ and Semantic Scholar, joined into one record per work,
  retractions left out, every work vetted in Ingenium's words ("Preprint: not peer-reviewed", "peer review confirmed
  (journal listed in DOAJ)"), filters (years, kind, free to read, peer-reviewed journals), who cites it, what it cites,
  related works, author pages, and citations in Inkwell's styles by the same engine (APA, MLA, Chicago, Harvard, IEEE,
  Nature, MHRA, OSCOLA) with BibTeX, RIS and CSL-JSON for Fontes and Inkwell.
- **Offline**: Keep any result; a Wikipedia article is kept whole, pictures included, and reads here with no
  connection. Your own files (text, Markdown, web pages, PDF, BibTeX, RIS) join the library. "Take a topic offline"
  keeps the first Wikipedia articles on a subject. With no connection, the same search comes back from the answers kept,
  and anything else is found in the library by a full-text index on the device (BM25). Sums, conversions, dates, the
  dictionary and spelling are worked out on the device.
- **For an AuDHD mind**: ten results to a page with numbered pages (never an endless scroll); the question you came
  with kept in view, with "Found it"; the Clepsydra counting a search's minutes and a gentle time check that offers to
  put the rest aside; the family's 💭 thoughts panel (with "Search it later") and Ingenium's quiet screen, carried
  whole; Day, Dusk and Night; text size, roomy spacing, Atkinson Hyperlegible letters, a reading ruler, calm results,
  less motion; Display laid out in rooms with a tip under every choice and a box that finds any setting.

## Opening it

`index.html` is the whole app: it carries its fonts, its dictionary, its word list, its citation engine and styles and
its PDF reader inside it. Download it and double-click it; it opens in your browser and searches the web from there.
Served over https (GitHub Pages, from this repository), it also installs as an app and opens with no connection.

## How it is made

`src/` holds the sources; `python3 -I tools/build.py` writes `index.html` and `sw.js`. The seal is drawn by
`tools/make_seal.py` and the icons by `node tools/make_icons.js`. `shared/` holds the thoughts panel and the quiet
screen exactly as Ingenium's `source/build/thoughts/` has them.

## Its test

`node tests/t_smoke.js http://127.0.0.1:8150/lucerna/index.html OUT_DIR` (with `python3 -m http.server 8150` in the
repository's folder) walks every room in Chromium, with every outside answer given by `tests/mock.js` (recorded from
the real services in `tests/fixtures/`), so a test sends nothing anywhere. It also opens the page from disk.
