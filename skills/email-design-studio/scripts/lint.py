"""Mechanical craft checks on the rendered email (Playwright, computed styles).
Usage: python3 lint.py email.html   -> prints findings, exit code 1 if any FAIL.
Checks: kicker count, positioned elements overlapping text, font faces per role,
photos used twice, text overflowing the 600px canvas, one-word last lines in headings,
side gutters, straight quotes, ragged paragraph lines, corner treatments of inset photos."""
import sys, json, pathlib
from playwright.sync_api import sync_playwright

JS = r"""
() => {
  const out = {kickers: [], overlaps: [], faces: {}, imgs: {}, overflow: [], orphans: []};
  const vis = el => { const r = el.getBoundingClientRect(); const cs = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && cs.visibility !== 'hidden' && cs.display !== 'none' && parseFloat(cs.opacity) > 0.05; };
  const ownText = el => [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join('').trim();
  const textEls = [...document.body.querySelectorAll('*')].filter(el => vis(el) && ownText(el).length > 0
      && !el.closest('[style*="display:none"]') && !el.closest('svg'));
  const firstFace = f => f.split(',')[0].replace(/["']/g, '').trim();
  for (const el of textEls) {
    const cs = getComputedStyle(el), t = ownText(el), fs = parseFloat(cs.fontSize);
    const upper = cs.textTransform === 'uppercase' || (t === t.toUpperCase() && /[A-Z]{3}/.test(t));
    const mono = /mono|menlo|consolas|courier/i.test(cs.fontFamily);
    const inFooter = !!el.closest('footer, .foot, .footer, [class*="foot"]');
    const btnEl = el.closest('a, button'), bcs = btnEl && getComputedStyle(btnEl);
    const isBtn = !!btnEl && (bcs.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(bcs.borderTopWidth) > 0) && (parseFloat(bcs.paddingTop) > 4 || btnEl.getBoundingClientRect().height > 30);
    const numeric = /^[\s\d.,:%°+−\-–€£$kr NOK]*$/.test(t);
    const acronym = /^[A-Z0-9]{2,5}$/.test(t);
    if (fs <= 13.5 && (upper || mono) && t.length <= 48 && !inFooter && !isBtn && !numeric && !acronym)
      out.kickers.push(t.slice(0, 40));
    let role = fs >= 22 ? 'headline' : (isBtn ? 'button' : (fs <= 12.5 ? 'small' : 'body'));
    if (inFooter) role = 'footer';
    if (/snell|brush script|cursive|zapfino|savoye|apple chancery/i.test(cs.fontFamily)) continue;
    (out.faces[role] = out.faces[role] || {})[firstFace(cs.fontFamily)] = ((out.faces[role] || {})[firstFace(cs.fontFamily)] || 0) + 1;
    const r = el.getBoundingClientRect();
    if (r.right > 601 || r.left < -1) out.overflow.push(t.slice(0, 40));
    // clipped by an overflow:hidden ancestor
    for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
      const ac = getComputedStyle(a);
      if (ac.overflow === 'hidden' || ac.overflowX === 'hidden' || ac.overflowY === 'hidden') {
        const ar = a.getBoundingClientRect();
        const range = document.createRange(); range.selectNodeContents(el);
        const tr = range.getBoundingClientRect();
        if (tr.right > ar.right + 2 || tr.left < ar.left - 2 || tr.bottom > ar.bottom + 2) out.overflow.push('clipped: ' + t.slice(0, 40));
        break;
      }
    }
    if (fs >= 15 && t.split(/\s+/).length >= 6) {
      const tn = [...el.childNodes].filter(n => n.nodeType === 3 && n.textContent.trim());
      const lastNode = tn[tn.length - 1];
      const range = document.createRange(); range.selectNodeContents(lastNode);
      const rects = [...range.getClientRects()].filter(q => q.width > 0);
      if (lastNode.textContent.trim().split(/\s+/).length >= 2 && rects.length >= 2) { const tops = [...new Set(rects.map(q => Math.round(q.top)))];
        if (tops.length >= 2 && el.innerHTML.indexOf('<br') === -1) { const last = rects.filter(q => Math.round(q.top) === tops[tops.length - 1]);
          const w = last.reduce((a, q) => a + q.width, 0);
          const lastWords = last.length && range.toString().trim().split(/\s+/);
          if (w < fs * 3.2 && /^\S+$/.test((lastNode.textContent.trim().match(/\S+$/) || [''])[0])) {
            // single word alone on the last line?
            const lastLineText = (() => { let txt = ''; const tnode = lastNode; const full = tnode.textContent; for (let i = full.length - 1; i >= 0; i--) { const rg = document.createRange(); rg.setStart(tnode, i); rg.setEnd(tnode, i + 1); const rr = rg.getClientRects()[0]; if (rr && Math.round(rr.top) !== tops[tops.length - 1]) break; txt = full[i] + txt; } return txt.trim(); })();
            if (lastLineText && !/\s/.test(lastLineText)) out.orphans.push(`"${lastLineText}" alone after: ${t.slice(0, 40)}`);
            else if (lastLineText && lastLineText.split(/\s+/).length === 2 && w < el.getBoundingClientRect().width * 0.22) out.orphans.push(`two-word last line "${lastLineText}" in: ${t.slice(0, 40)}`);
          } } }
    }
  }
  const positioned = [...document.body.querySelectorAll('*')].filter(el => vis(el) && ['absolute', 'fixed'].includes(getComputedStyle(el).position));
  for (const p of positioned) {
    const pr = p.getBoundingClientRect();
    for (const el of textEls) {
      if (p.contains(el) || el.contains(p)) continue;
      const rg = document.createRange(); rg.selectNodeContents(el);
      const lineRects = [...rg.getClientRects()].filter(q => q.width > 0);
      const hit = lineRects.some(r => (Math.min(pr.right, r.right) - Math.max(pr.left, r.left)) > 4 && (Math.min(pr.bottom, r.bottom) - Math.max(pr.top, r.top)) > 4);
      if (hit) {
        const bg = getComputedStyle(p).backgroundColor, hasInk = ownText(p).length > 0 || p.tagName === 'IMG' || p.tagName === 'svg' || (bg && bg !== 'rgba(0, 0, 0, 0)');
        const isShade = !ownText(p) && p.tagName !== 'IMG' && p.tagName !== 'svg' && /gradient/.test(getComputedStyle(p).backgroundImage);
        const big = pr.width * pr.height > 2500, small = parseFloat(getComputedStyle(el).fontSize) < 22;
        if (hasInk && !isShade) (big && small ? out.overlaps : (out.decor = out.decor || [])).push(`${p.tagName.toLowerCase()} ${Math.round(pr.width)}x${Math.round(pr.height)} over "${ownText(el).slice(0, 30)}"`);
      }
    }
  }
  out.lowres = [];
  for (const img of document.images) if (vis(img)) {
    const s = img.getAttribute('src'); out.imgs[s] = (out.imgs[s] || 0) + 1;
    const r = img.getBoundingClientRect(), fit = getComputedStyle(img).objectFit;
    if (img.naturalWidth && r.width > 120) {
      const scale = fit === 'contain' ? Math.min(r.width / img.naturalWidth, r.height / img.naturalHeight) : Math.max(r.width / img.naturalWidth, r.height / img.naturalHeight);
      const density = 1 / scale;  // source pixels per CSS pixel
      if (density < 1.5) out.lowres.push(`${s} shown ${Math.round(r.width)}x${Math.round(r.height)}, ${density.toFixed(2)} src px per px`);
    }
  }
  // text integrity: entity fragments, glued words, repeated phrases
  out.integrity = [];
  for (const el of document.body.querySelectorAll('p, h1, h2, h3, h4, li, td, div, span, a')) {
    if (!vis(el) || el.children.length > 3) continue;
    const t = el.innerText || '';
    const m1 = t.match(/(^|[^&])\b(nbsp|amp|rsquo|lsquo|ldquo|rdquo|mdash|ndash|hellip);/);
    if (m1) out.integrity.push(`entity fragment "${m1[2]};" in: ${t.slice(0, 60)}`);
    const own = [...el.childNodes].filter(n => n.nodeType === 3).map(n => n.textContent).join(' ');
    const m2 = own.match(/\b[a-z]{2,}[A-Z][a-z]{2,}\b/);
    if (m2 && !/^(iPhone|iPad|macOS|eBay|iOS|YouTube|McDonald)/.test(m2[0])) out.integrity.push(`glued words "${m2[0]}" in: ${t.slice(0, 60)}`);
    const w = t.toLowerCase().split(/\s+/).filter(Boolean);
    const seen = new Set();
    for (let i = 0; i + 5 <= w.length; i++) { const g = w.slice(i, i + 5).join(' '); if (seen.has(g)) { out.integrity.push(`repeated phrase "${g}" in: ${t.slice(0, 50)}`); break; } seen.add(g); }
  }
  // sibling titles in a grid row with unequal line counts
  out.uneven = [];
  const lines = el => { const rg = document.createRange(); rg.selectNodeContents(el); return new Set([...rg.getClientRects()].filter(q => q.width > 0).map(q => Math.round(q.top))).size; };
  for (const p of document.body.querySelectorAll('*')) {
    const cs = getComputedStyle(p); if (!vis(p) || !(cs.display.includes('grid') || cs.display.includes('flex')) || p.children.length < 2) continue;
    const kids = [...p.children].filter(vis); const tops = new Set(kids.map(k => Math.round(k.getBoundingClientRect().top)));
    if (tops.size !== 1 || kids.length < 2) continue;  // only one visual row
    const ws = kids.map(k => k.getBoundingClientRect().width); if (Math.min(...ws) < Math.max(...ws) * 0.7) continue;  // not a grid of equals
    const titles = kids.map(k => [...k.querySelectorAll('*')].find(d => vis(d) && ownText(d).length > 2 && parseFloat(getComputedStyle(d).fontSize) >= 15)).filter(Boolean);
    if (titles.length === kids.length) { const n = titles.map(lines); if (Math.max(...n) !== Math.min(...n)) out.uneven.push(titles.map((t, i) => `"${ownText(t).slice(0, 20)}"(${n[i]})`).join(' / ')); }
  }
  // dead bands: coloured full-width sections whose content leaves a big empty strip at the bottom or top
  out.dead = [];
  for (const el of document.body.querySelectorAll('*')) {
    if (!vis(el)) continue;
    const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    if (r.width < 480 || r.height < 160) continue;
    const bg = cs.backgroundColor; if (!bg || bg === 'rgba(0, 0, 0, 0)') continue;
    let top = Infinity, bot = -Infinity;
    for (const d of el.querySelectorAll('*')) { if (!vis(d)) continue; const isContent = d.tagName === 'IMG' || d.tagName === 'svg' || ownText(d).length > 0 || (getComputedStyle(d).backgroundColor !== 'rgba(0, 0, 0, 0)' && getComputedStyle(d).backgroundColor !== bg);
      if (!isContent) continue; const q = d.getBoundingClientRect(); top = Math.min(top, q.top); bot = Math.max(bot, q.bottom); }
    if (bot === -Infinity) continue;
    const gb = r.bottom - bot, gt = top - r.top;
    if (gb > 84 || gt > 84) out.dead.push(`${el.tagName.toLowerCase()}.${el.className || ''} at y=${Math.round(r.top + scrollY)}: ${Math.round(gt)}px empty on top, ${Math.round(gb)}px at bottom`);
  }
  // --- side gutters: left edge of everything that sits at the left side of the canvas
  out.gutters = {};
  const isCard = el => { const cs = getComputedStyle(el), r = el.getBoundingClientRect();
    return r.width < 590 && r.width > 40 && r.height > 24 && !['absolute', 'fixed'].includes(cs.position) && el.tagName !== 'IMG' &&
      (cs.backgroundColor !== 'rgba(0, 0, 0, 0)' || parseFloat(cs.borderTopWidth) > 0 || parseFloat(cs.borderLeftWidth) > 0 || cs.boxShadow !== 'none'); };
  const inCard = el => { for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) if (isCard(a)) return true; return false; };
  const inAbs = el => { for (let a = el; a && a !== document.body; a = a.parentElement) if (['absolute', 'fixed'].includes(getComputedStyle(a).position)) return true; return false; };
  const addG = (x, label) => { if (x < 6 || x > 56) return; const k = Math.round(x); (out.gutters[k] = out.gutters[k] || []).push(label); };
  for (const el of document.body.querySelectorAll('*')) {
    if (!vis(el) || el.closest('svg') || inAbs(el)) continue;
    const cs = getComputedStyle(el);
    if (el.tagName === 'IMG') { const r = el.getBoundingClientRect(); if (r.width > 120 && r.width < 590 && !inCard(el)) addG(r.left, 'img ' + (el.getAttribute('src') || '').split('/').pop()); continue; }
    if (isCard(el)) { if (!inCard(el)) { const r = el.getBoundingClientRect(); if (r.width > 200) addG(r.left, (el.closest('a,button') === el ? 'button "' : 'box "') + (el.innerText || '').trim().slice(0, 18) + '"'); } continue; }
    if (ownText(el).length > 2 && !/^inline/.test(cs.display) && cs.textAlign !== 'center' && cs.textAlign !== 'right' && !inCard(el)) {
      const rg = document.createRange(); rg.selectNodeContents(el);
      const rs = [...rg.getClientRects()].filter(q => q.width > 0); if (!rs.length) continue;
      const x = Math.min(...rs.map(q => q.left)), first = rs.reduce((a, q) => q.top < a.top ? q : a, rs[0]);
      let led = false; const cands = [...el.children];
      for (let a = el, i = 0; a && a !== document.body && i < 3; a = a.parentElement, i++) if (a.parentElement) cands.push(...[...a.parentElement.children].filter(c => c !== a));
      for (const c of cands) { if (!vis(c) || c.contains(el)) continue; const q = c.getBoundingClientRect();
        if (q.width > 4 && q.right <= x + 2 && q.left < x - 4 && q.left >= 0 && Math.min(q.bottom, first.bottom) - Math.max(q.top, first.top) > 4) { led = true; break; } }
      if (!led) addG(x, '"' + ownText(el).slice(0, 18) + '"');
    }
  }
  // --- straight quotes and apostrophes in visible text
  out.straight = [];
  { const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT); let n;
    while ((n = w.nextNode())) { const pe = n.parentElement; if (!pe || ['SCRIPT', 'STYLE'].includes(pe.tagName) || !vis(pe) || pe.closest('[style*="display:none"]')) continue;
      const m = n.textContent.match(/.{0,14}['"].{0,10}/); if (m) out.straight.push(m[0].trim()); } }
  // --- ragged paragraphs: a line far shorter than the others before the last line (forced break, glued words)
  out.ragged = [];
  for (const el of textEls) {
    const cs = getComputedStyle(el), fs = parseFloat(cs.fontSize);
    if (fs < 14 || fs >= 22 || /^inline/.test(cs.display) || cs.textAlign === 'center' || el.querySelector('br') || el.closest('footer, .foot, .footer, [class*="foot"]')) continue;
    const rg = document.createRange(); rg.selectNodeContents(el);
    const rs = [...rg.getClientRects()].filter(q => q.width > 0).sort((a, b) => a.top - b.top); if (!rs.length) continue;
    const ls = []; for (const q of rs) { const L = ls[ls.length - 1]; if (L && q.top - L.top < fs * 0.7) { L.l = Math.min(L.l, q.left); L.r = Math.max(L.r, q.right); } else ls.push({top: q.top, l: q.left, r: q.right}); }
    if (ls.length < 3) continue;
    const ws = ls.map(L => L.r - L.l), mx = Math.max(...ws);
    for (let i = 0; i < ls.length - 1; i++) if (ws[i] < mx * 0.62) { out.ragged.push(`line ${i + 1} of ${ls.length} is ${Math.round(ws[i])}px of ${Math.round(mx)}px in: ${ownText(el).slice(0, 40)}`); break; }
    const lastW = ws[ws.length - 1]; if (lastW < mx * 0.16 && lastW < 90) out.ragged.push(`last line only ${Math.round(lastW)}px in: ${ownText(el).slice(0, 40)}`);
  }
  // --- a text ending close to the start of the next cell's text on the same line (price runs into next title)
  out.collide = [];
  { const blocks = textEls.filter(el => parseFloat(getComputedStyle(el).fontSize) >= 14 && !inAbs(el)).map(el => { const rg = document.createRange(); rg.selectNodeContents(el);
      const rs = [...rg.getClientRects()].filter(q => q.width > 0); return {el, rs}; }).filter(b => b.rs.length);
    const cellOf = (el, anc) => { let a = el; while (a.parentElement && a.parentElement !== anc) a = a.parentElement; return a; };
    for (const A of blocks) for (const B of blocks) { if (A === B || A.el.contains(B.el) || B.el.contains(A.el)) continue;
      for (const ra of A.rs) for (const rb of B.rs) { const gap = rb.left - ra.right;
        if (gap < 0 || gap >= 24 || Math.abs((ra.top + ra.bottom) / 2 - (rb.top + rb.bottom) / 2) > 8) continue;
        let anc = A.el.parentElement; while (anc && !anc.contains(B.el)) anc = anc.parentElement; if (!anc) continue;
        const d = getComputedStyle(anc).display; if (!(d.includes('grid') || d.includes('flex'))) continue;
        const ca = cellOf(A.el, anc), cb = cellOf(B.el, anc); if (ca === cb) continue;
        if (ca.getBoundingClientRect().width < 150 || cb.getBoundingClientRect().width < 150) continue;
        const ta = ownText(A.el), al = getComputedStyle(A.el).textAlign; if (!(gap < 12 || ta.length <= 12 || al === 'right' || al === 'end')) continue;
        out.collide.push(`"${ownText(A.el).slice(0, 16)}" ends ${Math.round(gap)}px before "${ownText(B.el).slice(0, 16)}"`); } } }
  // --- page ground: the background behind the first section's content
  { const pick = el => { for (let a = el; a; a = a.parentElement) { const b = getComputedStyle(a).backgroundColor; if (b && b !== 'rgba(0, 0, 0, 0)') return b; } return 'rgb(255, 255, 255)'; };
    const cnt = {}; for (const y of [0.08, 0.2, 0.35, 0.5, 0.65, 0.8, 0.92]) { window.scrollTo(0, document.documentElement.scrollHeight * y - 300);
      for (const x of [6, 594]) { const e = document.elementFromPoint(x, 300); if (e) { const b = pick(e); cnt[b] = (cnt[b] || 0) + 1; } } }
    window.scrollTo(0, 0); out.page = Object.entries(cnt).sort((a, b) => b[1] - a[1])[0][0]; }
  // --- image corner treatments (inset photos)
  out.radii = {};
  for (const img of document.images) { if (!vis(img)) continue; const r = img.getBoundingClientRect(); if (r.width < 120 || r.width > 590 || r.left <= 1 || r.right >= 599) continue;
    let rad = parseFloat(getComputedStyle(img).borderTopLeftRadius) || 0;
    for (let a = img.parentElement, i = 0; a && i < 3 && !rad; a = a.parentElement, i++) { const ac = getComputedStyle(a); if (ac.overflow === 'hidden') rad = parseFloat(ac.borderTopLeftRadius) || 0; }
    const k = Math.round(rad) + 'px'; (out.radii[k] = out.radii[k] || []).push((img.getAttribute('src') || '').split('/').pop()); }
  return out;
}
"""

def lint(path, limit_kickers=2):
    src = pathlib.Path(path).resolve()
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 600, "height": 900})
        pg.goto(src.as_uri()); pg.wait_for_timeout(300); r = pg.evaluate(JS); b.close()
    res = []
    k = r["kickers"]
    res.append(("FAIL" if len(k) > limit_kickers else "ok", f"kickers (small uppercase/mono labels outside footer and buttons): {len(k)} (max {limit_kickers})" + (f": {k}" if k else "")))
    ov = sorted(set(r["overlaps"]))
    res.append(("FAIL" if ov else "ok", f"large positioned elements over body text: {len(ov)}" + (f": {ov[:8]}" if ov else "")))
    dec = sorted(set(r.get("decor") or []))
    if dec: res.append(("WARN", f"small decoration or overlay touching text (check in zoom crops): {dec[:6]}"))
    face_warn = False
    for role, faces in r["faces"].items():
        lim = {"headline": 2, "body": 2, "button": 1}.get(role)
        if lim and len(faces) > lim:
            res.append(("WARN", f"{role} text uses {len(faces)} faces (max {lim} intended): {faces}")); face_warn = True
    if not face_warn: res.append(("ok", "faces per role: " + "; ".join(f"{k}: {', '.join(v)}" for k, v in r["faces"].items())))
    integ = sorted(set(r["integrity"]))
    res.append(("FAIL" if integ else "ok", f"text integrity problems: {integ[:6]}" if integ else "text integrity ok (no entity fragments, glued words, repeated phrases)"))
    lr = r["lowres"]
    res.append(("WARN" if lr else "ok", f"photos shown larger than their pixels support (want ≥ 1.5 src px per px): {lr[:6]}" if lr else "photo resolution ok"))
    un = sorted(set(r.get("uneven") or []))
    res.append(("WARN" if un else "ok", f"grid rows whose titles wrap to different line counts: {un[:5]}" if un else "grid titles even"))
    dead = sorted(set(r["dead"]))
    res.append(("WARN" if dead else "ok", f"coloured sections with > 84px empty strip (dead band?): {dead[:6]}" if dead else "no dead bands"))
    dup = {s: n for s, n in r["imgs"].items() if n > 1}
    res.append(("FAIL" if dup else "ok", f"photos used more than once: {dup}" if dup else "no photo used twice"))
    res.append(("FAIL" if r["overflow"] else "ok", f"text outside the 600px canvas: {r['overflow'][:5]}" if r["overflow"] else "no text overflow"))
    res.append(("WARN" if r["orphans"] else "ok", f"one word alone on a last line: {r['orphans'][:6]}" if r["orphans"] else "no orphan words"))
    # side gutters: cluster left edges within 3px
    cl = []
    for x, items in sorted(((int(k), v) for k, v in r["gutters"].items())):
        if cl and x - cl[-1][0] <= 3: cl[-1][1].extend(items)
        else: cl.append([x, list(items)])
    cl.sort(key=lambda c: -len(c[1]))
    if len(cl) > 1:
        extra = [c for c in cl[1:]]
        lvl = "FAIL" if any(len(c[1]) >= 2 for c in extra) else "WARN"
        res.append((lvl, f"more than one side gutter: main {cl[0][0]}px ({len(cl[0][1])} items); also " + "; ".join(f"{c[0]}px: {c[1][:4]}" for c in extra[:5]) + " (text, photos, boxes and buttons outside cards share ONE left edge; full-bleed and centred text are exempt)"))
    else: res.append(("ok", f"one side gutter ({cl[0][0]}px)" if cl else "one side gutter"))
    sq = sorted(set(r["straight"]))
    res.append(("FAIL" if sq else "ok", f"straight quotes/apostrophes (use ’ ‘ “ ”): {sq[:8]}" if sq else "typographic quotes ok"))
    rg = sorted(set(r["ragged"]))
    res.append(("WARN" if rg else "ok", f"ragged paragraph lines (forced break or glued words? reword instead): {rg[:6]}" if rg else "no ragged paragraph lines"))
    co = sorted(set(r["collide"]))
    res.append(("WARN" if co else "ok", f"text of one cell ends < 24px before the next cell's text on the same line (reads as one line): {co[:5]}" if co else "grid cells keep clear of each other"))
    import re as _re
    m = _re.findall(r"[\d.]+", r.get("page") or "")
    if len(m) >= 3:
        R, G, B = (float(x) for x in m[:3]); warm = min(R, G, B) >= 225 and (R, G, B) != (255, 255, 255) and R - B >= 6 and G - B >= 3
        res.append(("WARN" if warm else "ok", f"page colour rgb({R:.0f},{G:.0f},{B:.0f}) is a warm off-white (the generated-email default): keep it only with a reason (product photos' own ground; craft, food or print brand), otherwise use white, a cool grey or a brand colour" if warm else f"page colour rgb({R:.0f},{G:.0f},{B:.0f})"))
    rad = r["radii"]
    res.append(("WARN" if len(rad) > 1 else "ok", f"inset photos use {len(rad)} corner treatments (want one): " + "; ".join(f"{k}: {v[:4]}" for k, v in rad.items()) if len(rad) > 1 else "one corner treatment on inset photos"))
    return res

if __name__ == "__main__":
    lim = 3 if "--newsletter" in sys.argv else 2
    res = lint(next(a for a in sys.argv[1:] if not a.startswith('--')), lim)
    for lvl, msg in res: print(f"[{lvl}] {msg}")
    sys.exit(1 if any(l == "FAIL" for l, _ in res) else 0)
