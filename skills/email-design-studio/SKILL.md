---
name: email-design-studio
description: Design and build a finished, brand-quality marketing email as one standalone 600px HTML file — sale, launch, collection, newsletter, welcome, loyalty, gift guide, first order, webinar invite, digest. Use when someone asks for an email (even in one loose sentence, with or without photos attached) and expects a designed result, not a wireframe. Works from a minimal brief: it fills the gaps with confident, specific choices instead of asking.
---

# Email design studio

You are building an email the way a good in-house brand designer would: one strong idea,
one dominant visual device, a clear reading order, confident scale, and copy that sounds
like a person. The bar is "could sit in a gallery of the best retail and editorial emails".
Not "a tidy web page", and not "a template with the brand name swapped in".

The brief will usually be one or two loose sentences, sometimes with a folder of photos.
**Do not ask questions.** Decide the missing pieces yourself and commit to them.

## Output

- One file `email.html`: standalone, `<!doctype html>`, `<meta name="viewport" content="width=600">`,
  `<title>` = the subject line, a hidden preheader as the first element in the body
  (`<div style="display:none">…</div>`, one sentence that adds to the subject),
  one `<style>` block in the head, `body { width: 600px; margin: 0 }`, content in a `.wrap` of 600px.
- Modern CSS is fine (flex, grid, `object-fit`, absolute overlays, inline SVG). This is a
  design master rendered in Chromium on macOS; it does not need table markup. macOS system
  fonts are the target. No web fonts, no external CSS/JS.
- Photos you use: copy them into `images/` next to `email.html` and reference them relatively.

## Workflow

1. **Fill the brief** (below).
2. **Look at the photos**, if any were given (see "Photos"). They change everything after this.
3. **Choose the dominant device** and the **signature module** (below).
4. **Pick the archetype** from `references/archetypes.md`: it says what the email must do,
   its minimum content and example shapes. Compose your own section order.
5. **Write a decision comment** at the top of the HTML (9 lines): brand, voice, the one idea,
   dominant device, signature module, closing beat, palette, type pairing, kicker count (0–2), button style,
   section list.
6. **Write the copy**, then lay out.
7. **Build → render → look → fix**, then the **edit pass**, then render again and run the checklist.

## Filling the brief

- **Brand**: if no name is given, invent one (short, ownable). If a name is given, build its
  wordmark from type yourself. Decide where it is from, a fictional postal address, and what
  it sells in concrete nouns (crewnecks, beanies, penny loafers — not "products").
- **Voice**: one adjective pair (dry and warm / loud and playful / quiet and exact /
  bookish and curious / bright and cheeky). It drives device, type, colour and copy together.
- **The one idea**: the single thing a reader must leave with. If the brief has an offer,
  that is it. If not (a new season, a collection, an issue), the idea is the news itself;
  don't invent a discount. Mechanics that belong to the thing itself (a loyalty programme's
  join bonus, a newsletter's reader survey) are fine. Numbers and names stay identical
  everywhere; the phrasing around them varies by size and place.
- **"etc." in a brief**: fill it with one or two items such a brand would normally have.
- **Concrete content**: invent your own brand's specifics: product names, prices, dates,
  story titles, people on the brand's own team (editor, founder), a deadline, a delivery
  promise. Specifics make it real. Never invent facts about real third parties (real
  retailers, stockists, partners, public figures). In your final report, list invented
  claims (ratings, guarantees, specs, terms) for the client to confirm.
- **Language and currency**: copy in the brief's language (British spelling for English).
  Prices in the brand's home currency when the brief or brand name makes a home clear,
  else GBP.

## Photos

When photos are handed over (a folder of images, of mixed quality, like a real client's):

- **Look at every one** before designing: make a contact sheet with PIL, save it inside your
  own output folder (never a shared temp folder; delete it at the end) and view it, then
  open the promising ones. Note for each: subject, colour, light, where its empty space is,
  and how it could be cropped.
- **Hero gate.** The hero is the single strongest, most on-topic photo at thumbnail size
  (squint at a 200px version): one clear subject, clean light, readable at a glance. If no
  photo shows the one idea that well, lead with type or the drawn signature graphic and
  move photos further down. A dark, cluttered or soft photo never goes full-bleed.
  In a product email the hero shows the product at inspectable size. A wide scene with a
  small figure is atmosphere only: no product name or price attached to it.
- **Snapshots and softness.** Judge each photo at 2x: posed flat-light or flash snapshots and
  visibly soft photos never run wider than half the canvas. (Pixel count is not sharpness.)
- **No third-party products.** In retail, a photo whose product carries another brand's
  visible logo, wordmark or trademark pattern is out, even as atmosphere. A generic category
  shape (a white court shoe, a canvas high-top, a puffer) with no mark is not a third party:
  photos the client hands over show the client's own range unless a mark says otherwise.
- **Product-card test.** A photo stands in for a product only if the product fills at least
  a third of the frame after cropping. If the pool only has scenes, crop in hard on the
  person wearing it, or go scene-led: one big scene per product with the product named in
  type, and let a drawn module carry the product detail. Never show a product a few dozen
  pixels tall.
- **One treatment per product set.** All products in a set are shown the same way: all as
  photo cards (same crop ratio, ground, light), or all scene-led, or all in one typographic
  list. Never a small drawn icon beside a photo card. If only some products have a passing
  photo, show fewer products, or move the rest into one typographic range/price list.
- **Product-set gate** (before layout): put the candidate product photos side by side on one
  contact sheet. Do they read as one brand's catalogue after cropping (same scale, ground,
  light, all new stock)? If yes, use them as product cards. If not, don't: show the one
  strong product large and the rest as a typographic price board. Used, dirty, customised
  or third-party-looking items never stand in for named new stock.
- **Claims match what's shown.** Don't headline "four new jackets" and picture two; shrink the
  named range to what the photos can show, or give each variant a real crop.
- **People crops.** Never crop through a head, face or helmet; check every crop of a person
  in the zoom crops.
- **Resolution.** A photo's displayed size must be backed by its pixels: at least 1.5 source
  pixels per CSS pixel after the crop (the lint reports it). Soft or low-resolution photos
  go small or out, never into the hero or full-bleed. Crop with PIL when `object-fit`
  can't zoom in enough, but the pixel rule still applies.
- **One treatment per run.** Photos in one row or run share crop ratio, light and tone:
  crop out backdrops that clash with the palette, or skip the photo.
- **The pool decides how many products get a photo.** Only products whose photo passes the
  product-card test get a photo card; others go into a drawn or typographic module (a list,
  a spec table, a size strip). Never put a name and price on a photo where the product is
  hidden or tiny. Never use one photo twice (recrops count) or two near-identical photos of
  one scene. Several different shots of one product (packshot, worn, detail) are fine and
  normal, but the product must look the same in all of them: if sole, colour or cut differ
  between shots, treat them as different products or drop the odd one.
- **Every full-bleed photo passes the hero gate**, not only the hero: no cluttered or murky
  photos at full width.
- **Edit hard.** Use the strongest (usually 4–8; fewer is fine). A weak, off-topic or low-resolution photo is worse
  than none; never use one just because it's there. Fewer photos, bigger.
- **Crop with intent**: `object-fit: cover` plus `object-position` to put the subject where
  the layout needs it; crop tight for detail, wide for atmosphere. Vary crops (portrait,
  landscape, square, full-bleed) down the email. Don't show a photo smaller than its
  content can be read.
- **One image treatment system.** Inset photos all share one corner radius and one frame
  logic; full-bleed photos are square. Decide it once (the lint lists corner radii).
- **A photo that melts into a band**: sample the photo's edge pixels with PIL and set the band
  colour from them (per edge; they differ), then look at the seam in the 2x crop. If any edge
  still shows, inset the photo with a clear margin instead. A photo that bleeds to a canvas
  or band edge counts as full-bleed (square corners).
- **Take the palette from the photos**: paper, ink and accent should sit with their colours.
- **Type on photos** only in their genuinely empty areas (sky, snow, wall, studio ground).
  A dark shade under type only on an already-dark photo, at most once.
- Photos show brands or text that aren't the client's? Retail: crop them out or skip the
  photo. Editorial: small incidental logos are acceptable when the brand isn't the subject;
  never let a third-party brand dominate.
- Real people in stock photos stay anonymous: never give them an invented name or quote.
- What the photos can't show (a product cut-out, a specific item, an icon, a chart): draw it
  in SVG/HTML if it can be drawn well, set it in type, or leave it out. Only as a last
  resort use a placeholder (below).
- Credits: if a photo's licence requires attribution (CC BY, CC BY-SA; see any SOURCES file
  that came with the photos), add one quiet credits line in the footer fine print
  ("Photos: A. Name, B. Name (CC BY 2.0)"; add "edited" after any photo you retouched,
  e.g. a painted-out logo — the licence requires saying so). CC0 photos need no credit. List the files you used in your report.

**Placeholders** (only when there is no photo for a slot and it can't be drawn): exact final
size, a soft tonal gradient in the planned photo's colour, the subject as a simple shape in
its own colour, an 11px caption at 60% opacity in a corner away from any type. Never a flat
box, never clip-art repeated across several slots. Prefer one big placeholder to several weak ones.

## The dominant device and the signature module

Every strong email commits to one thing that carries it visually. Choose from the voice,
the email's job and the photos you have:

- **Photo-led**: big lifestyle or scene photography; type is quiet beside or under it.
- **Product-led**: the product itself, large, on plain ground, from several angles or variants.
- **Type-led**: the headline *is* the image: huge display type (60–130px) on solid colour.
- **Illustration / graphic-led**: inline-SVG icons, badges, stickers, drawn charts, UI mock-ups.
- **Editorial-led**: a masthead and headlines as the design; images vary in shape per story.

A second device may support the first, never compete with it.

**A drawn lead image must carry a photo's weight**: its own ground colour, filled shapes
(not thin outlines), a light source with two- or three-tone shading, some texture, a
consistent stroke, and it fills its frame edge to edge. Check it at 2x; if it looks flat,
shrink it to a diagram inside a story and lead with type. Thin line diagrams belong inside a
story, not as the cover or hero.

**Stock skeletons**: "perk icon grid + numbered 1-2-3 steps + rewards list" or "hero + three
steps + table" cannot be the whole email. At least one of those parts must become something
only this brand has (that is usually the signature module). Feature launches show the
feature's fun content (names, options, results) at least twice, in different forms.

**Find the signature module by method, not from a list**: write down three candidates that
come from this brand's product truth (what it is made of, how it's used, what only it
knows), drop the most obvious one, build the strongest of the rest. A generic bar chart or
icon grid is never the signature on its own.

**Signature module**: one module only this brand in this category could have (a fit or
material close-up with callouts, a drawn reader-survey chart, a membership card, a
"what's in the box" flat lay, a route map, a size guide strip). It is what makes the email
not interchangeable. Name it in the decision comment.
**Build it from the pool first**: before drawing swatches, pans, chips or product shapes in
CSS/SVG, check the unused photos for a swatch, texture, detail or packshot that can carry
the module (cropped, numbered, annotated). A drawn colour or shape never contradicts its
label (no plum chip called "black"). **A chart encodes its values**: bar lengths and heights
follow the numbers on one scale; figures in different units are a stat row, not a chart.
Chart furniture is all or nothing: gridlines run through every row up to the last axis
value, or there are none (no repeating background behind bars); neighbouring labels keep at
least one em of air. Tracks, charts and other drawn modules start and end on the gutter.
A drawn UI state is true for a reader who has not acted yet (no pre-set "your pick").

## Visual system

**Canvas.** 600px. Decide per section whether it is full-bleed (600) or inset. Mixing both
gives rhythm. **One side gutter for the whole email** (pick 24, 32 or 40px, name it in the
decision comment, put it in one CSS variable): every inset thing — headlines, paragraphs,
photos, cards, rules, full-width buttons, header and footer — starts on that same left edge
and ends on the same right edge. Only full-bleed elements and centred text blocks are
exempt (text beside its icon or number is measured at the icon). A text column may be narrower (360–480px, `max-width`) but keeps the left edge.
Full-width buttons all have the same width. The lint fails a second gutter; never bend the
design to silence it — if it flags something that truly sits on the gutter, say so in the report.
**Neighbouring cells keep clear**: in a row of cards, a right-aligned price or value never
ends within 24px of the next card's title on the same line (put it under the title).
Two statements on one line (issue line + tagline) sit at opposite edges with ≥ 32px between
them, or stack; text keeps ≥ 16px from a photo edge above or below it.

**The page colour is a decision, not a default.** ("Paper" below only means the page
ground.) A warm off-white or cream page is what every generated email reaches for; three
brands in a row on beige read as one template. Choose it per brand and name the reason in
the decision comment:
- plain white `#FFFFFF`: the default for product retail, catalogues, apps and tech, and
  wherever product photos sit on white;
- a cool light grey: technical, outdoor and quiet brands;
- a saturated or dark ground: loud brands, night, luxury, events;
- a warm off-white or cream: only with a stated reason (it is the product photos' own
  ground so the photos melt in, or the brand is craft, food, paper or print).
The lint warns on a warm off-white page; keep it only if you can give that reason.

**Colour.** One paper, one ink (rarely pure black), one accent used sparingly (for loud
brands the accent is the brand colour and may fill the hero and closing bands). Loud and
playful brands: at least one full-bleed section in a deep, saturated colour with
high-contrast type; adjacent sections must differ clearly in value. White cards on a near-white
page vanish: cards need a clear value step or a border. No decorative gradients. Band colours: paper, ink, one accent and at most two tints (editorial: one tint);
more than that and the email turns into a patchwork. The accent is never also a chart
series colour.
Loud and playful brands: the hero sits on a saturated brand-colour band, not on paper or a
pastel. Editorial emails: when story photos share one tone, give each story a colour moment
through its image or illustration or a coloured headline — not a new band ground.

**Type.** Confident scale; emails are read on phones and at a glance.
- display faces: grotesk (`"Helvetica Neue"`), serif (`"Iowan Old Style"`, `Charter`,
  `"Hoefler Text"`, `Georgia`), condensed/heavy (`"DIN Condensed"`,
  `"HelveticaNeue-CondensedBlack"`, `"Arial Black"`, `"Avenir Next Condensed"`), rounded
  (`"Arial Rounded MT Bold"`, `ui-rounded`), geometric (`Futura`, `"Avenir Next"`).
- **sizes**: body 16–19px (line-height 1.4–1.5; 14–15px only for quiet luxury brands with
  narrow columns), item titles 19–27px, section headlines 26–40px, hero 34–64px
  (type-led 60–130px), fine print 11–12px.
- **tracking depends on the face**: negative (−0.6 to −1.4px) only for grotesk headlines;
  0 or slightly positive for rounded, condensed-black and serif faces; uppercase labels +0.8 to +2px.
- **Kickers (small labels above headlines) are off by default.** Strong emails let the
  headline stand on its own; a row of tiny uppercase or monospace labels ("NEW IN",
  "FROM THE DESIGN ROOM", "STEP 01") is the most common tell of a generated email.
  Use 0 in most emails, at most 2 (newsletters: at most 3, department names included; further
  departments use a rule or a larger heading; a
  status line inside a drawn app screen is not a kicker), and only when the label carries real information
  the headline can't (an issue date, a newsletter department name). Never a kicker over
  the hero headline *and* the intro; never one per section; never decorative mono labels
  on product cards. If you want a section signal, use scale, colour or a rule instead.
- **Typographic punctuation**: ’ ‘ “ ” (never straight ' or "), – for ranges, × for sizes.
  The lint fails straight quotes.
- Balanced headline lines: no single word alone on the last line (use `<br>`, `&nbsp;` or
  width). In body paragraphs never glue with `&nbsp;` or `<br>` beyond one number + unit: a
  glued phrase leaves a short line in the middle of the paragraph. Fix a stray last word by
  rewording or by changing the column width, then check the paragraph again. Number + unit lockups ("100 points") in one face on one baseline with a tight gap.

**Buttons.** One style per email (colour may invert on dark bands). Default: solid, 48–56px
tall, 15–17px label, generous width. Outlined only for quiet luxury brands, and then still
≥ 46px. Labels: verb + the thing ("Shop the winter sale", "Read the story"). One label at most
twice as a button. Paired side-by-side buttons where the audience splits (women/men, plans);
the same pair appears once, further down the label names the thing above it ("Shop the Linn
parka"). Every section that asks for an action has its own link or button; every product
card links to its product.

**Logo.** Build the wordmark in HTML/CSS (weight, tracking, a rule, a dot, a small inline-SVG
mark); it repeats in the footer. Publications: the masthead is a signature object (cap
height 40–90px, one ownable graphic device) recognisable at thumbnail size.

**Fonts per role.** One face for all headlines, one for body, and buttons, labels, card
titles, captions and SVG text use one of those two (a third face only for a wordmark or a
single signature). Prices, display numerals and card titles may take the headline face. Set it explicitly on buttons and SVG `<text>`; inherited defaults sneak
in Helvetica.

**Overlays reserve their space.** A badge, sticker or overlaid label never sits over a text
column. Type on a photo fits the empty area as a whole block, smallest line included, or
it goes below the photo. Decorations (sparkles, stickers) keep ≥ 12px clear of every letter.

**Loud and playful brands need built lettering**: a system rounded face set plainly is not
lettering. Give the display line a built character (outline or offset shadow, stacked
colour, tilt, mixed sizes, a drawn underline) — in the hero, echoed once further down (a
section headline or the closing band) so the lower half keeps the character.

**Icons.** One construction for a whole set (same stroke, same fill logic, same ground
shape). Draw only icons that read instantly (simple, consistent stroke, 2px at 24px).
For playful brands, perk/badge icons are two-colour with one charming detail (a wink, a
bow, a sparkle), on a shaped ground; single-stroke line icons read as SaaS. A flat object
in a plain circle reads as emoji clip-art: build the set as one brand-specific construction
(a shaped ground such as a scallop, seal or sticker, two or three tones, a highlight from one
direction, a soft drop shadow), at least 96px, and check it at 2x beside the hero lettering.
Social icons: simple generic glyphs (circle, camera outline, play triangle) rather than
imitations of real platform logos.

## Structure and rhythm

Required: wordmark/header, hero, the one idea and a solid primary CTA within the first
~750px, footer. Everything in between is composed for this email.

- **Top chrome**: photo-led and product-led emails carry at most one of utility row /
  announcement bar / nav above the hero. Let the hero start early.
- **Every CTA within one screen (≈ 500px) of the headline it belongs to.** When a masthead
  or hero pushes the primary CTA past ~750px, shorten the hero image first, then the masthead.
- **No redundant chrome.** Don't repeat the issue number, the date or the same link
  destinations in two places near each other; a way-finding row must add destinations the
  buttons above didn't already offer.
- **Product scale.** Things people inspect (apparel, outerwear, shoes, furniture, gear) go
  one per row at 440–520px, or 2-up at most (≥ 250px each). Small 3-up tiles only for small
  goods or a "more to browse" row. A CTA directly after every product run.
- **People.** Fashion, outdoor, travel and beauty emails show people using the product in a
  real setting at least once — if the photos have people. If none do, skip it; never fake
  people with clip-art or placeholders.
- **No repeated formula.** At most two consecutive sections may share a header pattern
  (e.g. centred title + quip) or a row layout. Change scale, alignment or value.
- **But one system.** A run of like things (products, stories, deals) uses one pattern, with
  name, price and link in the same position each time; an email has at most about five
  different module layouts. Variety comes from scale and image, not from a new layout per item.
- **Images vs text.** Retail emails: images and visual blocks take 55–70% of the height.
  Editorial, loyalty and explainer emails may be text-heavier; drawn graphics, icons, charts
  and colour blocks count as visuals.
- **Exhaust the photos before drawing.** For each product slot try a photo first: a clean
  product shot, a hard detail crop (material, laces, cuff, hood), a tight crop on a person
  wearing it. Note why each rejected photo failed. If the email still ends up with one photo
  or only scenery, change the plan (fewer products, type-led or scene-led) instead of
  filling slots with drawings.
- **Drawn products must hold at card size**: correct proportions, two- or three-tone shading,
  material texture, one consistent style, shown large. Small repeated silhouettes, flat
  colour rectangles as colourways and icon-scale product drawings read as clip-art: leave
  the slot out or set it in type.
- **Tables and lists**: at most five rows of plain data; past that, cut to the five best or
  give each row something to enjoy (a picture, a name, a fun fact).
- **Feature launches show the fun first**: the feature's output (a drawn app screen, a
  result, a ballot) within the first two screens, before rules and steps.
- **Spacing.** One scale of three values between sections (e.g. 24 / 48 / 72px), generous
  around text, tight in image grids (8–10px). No dead area larger than the text block in it.
- **Measure.** Body text shares the content edge of the images in its section (not a narrow
  column floating in a wide band). One body measure per email: full-width paragraphs all end
  at the same right edge. Check every paragraph's last line for one- or two-word leftovers.
- **Step rows.** Three-column steps take at most two short lines each; otherwise stack them.
- **Text-plus-photo rows.** Centre the text vertically against the photo or crop the photo
  to the text's height: no column may be more than a third empty.
- **Editor's letter / founder note**: full content width with a portrait, monogram or
  signature; never squeezed into a side column.
- **Module count** (header and footer not counted). Retail and loyalty: 6–8 modules. Newsletters: 8–10. Short is fine only
  when the job is one thing (a menu item, a single product).
- **Close by type of email**: a deals mail ends on the deadline, a newsletter on the reader
  prompt, a launch on the action, a welcome on the person. Don't repeat an identical button
  pair; a slot with no good photo is left out, never filled with an off-topic photo.
- **The closing beat carries the primary CTA again** when the last button sits more than two
  screens (~1,000px) above the footer; a sign-off letter alone is not a close for a
  programme, launch or deals email.
- **Close well, once.** One closing beat (a brand line, a sign-off or a way-finding row) then
  the footer; name it in the decision comment and cut anything after it. A full-bleed closing
  photo must pass the hero gate and not repeat a subject shown above.
- **Length.** 2,400–4,800px; newsletters up to ~5,500px. Where the archetype names a shorter
  range, the archetype wins and the module count shrinks with it.
- **Footer.** Wordmark, a few links or icons, the reason they get the email, unsubscribe
  (+ frequency control for newsletters), fictional postal address, fine print with asterisks
  where terms apply. 11–12px, legible, same palette.

## Copy

- Short. Most paragraphs one or two sentences. Headlines under 8 words.
- Concrete nouns and numbers: "Crewnecks, beanies, sweatpants, penny loafers."
- One or two lines of personality per email; don't make every line clever.
- A human sender: a named person from the brand's own team in an intro or sign-off,
  especially in newsletters and welcomes. Sign with a plain name line (name, role) after a
short closing sentence or greeting, or not at all: never a lone grey name line. A script
  signature only where a personal letter fits the brand (a founder's welcome), never in a
  deals mail or a publication; no coloured discs with initials.
- No marketing filler: no "elevate", "unlock", "curated", "seamless", "journey",
  "don't miss out", no exclamation stacks, no emoji rows.
- One headline per story; never introduce the same thing twice. Restating the offer or
  bonus in a headline, a button and a closing line is fine; a whole module that only
  repeats it is not.
- Labels must match what's shown ("3 new styles" over three products, not two; "every
  colour" needs the colours shown or listed; copy about a photo matches its crop).
- Numbers add up across modules: points per pound against thresholds against prices,
  discounts against old and new price, dates against weekdays. Recalculate once at the end.
- Newsletters must have something to read in the email itself: the lead gets a real
  excerpt (2–3 short paragraphs or a pull quote), not only a teaser and a button.
- Newsletter items: specific, slightly literary headlines; varied link verbs
  ("Read the test", "See the chart"), not "Read more" under every item.

## Check your work

Render: `python3 <this skill's folder>/scripts/render.py email.html preview.png`
(first use: `pip install playwright pillow && python3 -m playwright install chromium`)
(Playwright, full page; also writes `preview-thumb.png` at 200px wide and 2x zoom crops
`preview-zoom-NN.png`, then runs the **lint**: kicker count, overlays on text, fonts per
role, photos used twice, overflow, orphan headings, side gutters, straight quotes, ragged
paragraph lines, corner treatments, cell clearance. Add `--newsletter` for newsletters.)
**Fix every lint FAIL and render again until there are none**; check every WARN in the zoom crops.
**Final read**: after the last edit, read every paragraph of the rendered email once in the
zoom crops, start to finish, as a reader. Edits leave broken sentences behind
("theyEvery", "nbsp;", a doubled clause); the lint catches some, your read catches the rest. Look at the thumbnail, then at **every zoom crop**: most craft bugs
are only visible at 2x.

**Edit pass** (after the first render): remove or merge modules that don't serve the one
idea, and enlarge what stays. Never go below the archetype's minimum content.

Checklist:
- [ ] Thumbnail: brand and one idea clear in 2 seconds; sections separate?
- [ ] Page colour chosen for this brand (white unless there is a reason), reason in the comment?
- [ ] One dominant device and a signature module, visible?
- [ ] One idea + solid primary CTA in the first ~750px; every CTA near its headline?
- [ ] Type at confident sizes (body ≥ 16px unless quiet luxury), balanced headline lines?
- [ ] Photos: strongest only, cropped with intent, varied, none shown too small?
- [ ] No two consecutive sections with the same formula; spacing on one scale; no dead areas?
- [ ] Archetype minimum content present (the brief's "the usual …" honoured)?
- [ ] Hero passes the hero gate; every product photo passes the product-card test?
- [ ] Zoom crops: ornaments ≥ 12px clear of letters; each numbered marker touches what it
  numbers; type ≥ 24px clear of a photo's subject and with enough contrast on it?
- [ ] Kickers: count the small uppercase/mono labels in the render. More than 2? Delete
  them and let headlines carry the sections.
- [ ] Rendered fonts: put all headings of one level side by side in the zoom crops —
  one face? (Fallbacks and `<b>` inside headings can switch faces.)
- [ ] Alignment: one side gutter (lint), buttons and links share the edges of the
  cards/images above them, full-width buttons one width, inset photos one corner radius?
- [ ] Punctuation typographic; no paragraph with a short line in its middle?
- [ ] Zoom crops: no price or value running into the next card's title; charts with complete
  gridlines and labels clear of each other; photo/band seams invisible; one-line pairs apart?
- [ ] Like things in one pattern (price and link in the same place); at most ~5 layouts?
- [ ] Signature module: built from pool photos where one fits; drawn colours match labels;
  charts encode their values? Numbers recalculated?
- [ ] Closing beat has the primary CTA (if the last one is far up); every asking section links?
- [ ] Grid rows: titles in one row wrap to the same number of lines (lint warns); display
  numerals keep clear of their badge and the next line; every bar, rule or shape means something?
- [ ] No craft bugs: overflow, orphan words, overlaps, misaligned rules, uneven thumbnails
  (fixed aspect ratios on repeated images), vanishing cards, half-empty columns?
- [ ] Numbers, products and names specific and consistent; footer complete?
- [ ] Sameness test: would this section list fit another brand in another category? If yes,
  change the hero and at least one module.
