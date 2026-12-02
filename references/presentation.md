# Presentations — KUSOYA presentation design spec (skill edition, based on Presentation Prompt v3.5)

Covers every 16:9 deck: company profiles, client and tender decks, pitches, short summaries (POC, one-pagers), internal reports, training decks, event decks. Also covers **redesigning an existing deck** that a colleague sends.

Read `brand-core.md` first. Assets are bundled; never ask the user to upload logos, the pattern or fonts.

---

## 1. Intake (one message, before building)
Ask only what the content does not answer, numbered, ≤ 8 questions, each with a suggested default. Put the style question first (§3).
1. **Style:** offer the seven styles with **one recommended** (§3.2) and the preview images in `previews/presentation/`.
2. **Who the deck is for:** KUSOYA Limited (group) or one subsidiary. This decides the colours (§2).
3. **Audience and purpose:** client name, the occasion, and the date shown on the cover.
4. **Cover photo:** do they have one, e.g. the client's building? If not, use a plain colour cover with the pattern, or a bundled photo.
5. **Slide count and language.** Defaults: profile 20–30, pitch 8–12, summary 2–4.
6. **Output:** PDF first (default). Offer an editable PPTX after.
7. Missing facts the content mentions but does not give (names, figures, dates).

If the user says "go ahead" or is not there: use the defaults, use placeholders for missing items (§9), and list everything in the hand-off.

**Updating an existing deck.** When a colleague sends a deck plus change requests (often in an email):
- apply every requested change, listed back as 1, 2, 3 in the hand-off;
- bring off-brand slides into the house style;
- fix brand drift: old names, old CEO title, "Solid IFMS", page numbers out of order, footer inconsistencies.

When the old deck has slides as full-slide images:
- reuse the images and patch them (cover the old number, overlay corrected text as editable objects);
- rebuild the off-brand slides natively.

## 2. Colours (summary; full rules in brand-core.md)
- **Group deck:** Blue #004589 primary, Orange #F95C38 accent. Subsidiary colours only on that arm's own slides (its section, business-arm and scope slides).
- **Deck for one subsidiary:** neutrals + that colour only.
  - Tech Teal #00A9B7 · Support Services Green #035135 · Real Estate Orange #F95C38 · Academy Blue #004589 · Advisory Burgundy #743042.
  - The subsidiary colour takes every role Blue and Orange play in a group deck.
  - Titles are in the subsidiary colour if it is dark enough to read on white (Green, Blue, Burgundy), otherwise Black.
  - Underline: dash in the subsidiary colour, line Black (White on coloured backgrounds).
  - Pattern: White on colour, Black or the subsidiary colour at low opacity on white.
- Never put small white text on Teal, Orange or light colours.

## 3. Design styles
A style changes mood, layout and density, never the brand. Never mix styles in one deck. Fixed in every style:
- colours, fonts and logo;
- the signature underline;
- contacts;
- Cover first and "Thank you" last.

### 3.1 The seven styles (previews: `previews/presentation/style-*.jpg`)
| # | Style | Look | Best for |
|---|---|---|---|
| 1 | **Corporate** (default) | White content slides with a thin brand strip on top (Orange 220 px + Blue rest, 10 px) and a faint corner pattern bottom right (rotated −90°, ~560 px, 22%). Light gray cards. Colour on the cover, side columns and Thank you. | Company profiles, tenders, client presentations |
| 2 | **Bold** | Many full-colour slides, full-bleed photos, very large titles and numbers | Pitches, events, launches |
| 3 | **Minimal** | White almost everywhere, lists with thin dividers, ≥ 45% empty space | Board and management meetings, short updates |
| 4 | **Technical** | Black cover and panels with a faint 48 px grid, tables, flows, architecture boxes, device mockups, monospace labels ("step_01") | System demos, technical meetings, reports |
| 5 | **Bold blocks** (colourful) | Dark navy #001F33 slides, large square Orange-gradient blocks over photos, big "01." numbers | Marketing and partner decks, events |
| 6 | **Photo bands** (colourful) | White slides alternating with full-bleed navy-overlaid photos, Orange keyword in titles, navy stats bar | Client introductions, corporate marketing |
| 7 | **Soft rounded** (colourful) | Off-white #F5F6F8, soft Orange-gradient circles, photos in rounded shapes, pill buttons | Friendly audiences, HR, training, community |

### 3.2 How to recommend one
Recommend exactly one, with a one-line reason, and still show all seven.
- Company profile, tender, bank or corporate client, formal proposal deck → **1 Corporate**.
- Launch, event, investor pitch, awards → **2 Bold**, or **5 Bold blocks** if they want it colourful.
- Board, management, short internal update, ≤ 8 slides → **3 Minimal**.
- System or software demo, IT audience, POC, technical report → **4 Technical**. A POC summary for management is still **1 Corporate**.
- Marketing, partners, "make it more colourful", social or event screens → **6 Photo bands**, or **5 Bold blocks** for a dark look.
- Training, onboarding, HR, community, Academy → **7 Soft rounded**.
- The user mentions an existing KUSOYA deck to match → match that deck's style (usually Corporate).

Ask it like this: "Which style? I recommend **1 Corporate** for a bank proposal (structured and formal). Options: 1 Corporate · 2 Bold · 3 Minimal · 4 Technical · 5 Bold blocks · 6 Photo bands · 7 Soft rounded (previews attached)."

### 3.3 Rules for styles 5–7
- Extra colours: navy #001F33, slate #2A3E55, Orange gradient (135°, #F95C38 → #FB8B6F).
- One main Orange element per slide. No small text on Orange.
- Square shapes belong to styles 5 and 6; rounded shapes to style 7. Never mix them.
- Leave ≥ 25% of each slide empty.
- Style 5: Thank-you is navy with an Orange panel holding the White pattern.
- Style 6: Thank-you is a team photo under a Blue overlay, with contact tiles.
- Style 7: Thank-you is Blue with soft circles and a round team photo.

## 4. Canvas, grid, type
- **16:9, 1920 × 1080 px.** Margins: 112 px left and right, 88 px top, 72 px bottom. 12 columns, 32 px gutters. Spacing scale: 8/16/24/32/48/64/96. Leave ≥ 30% of each slide empty.
- **Footer** on content slides (Roboto 14, #6B6E73): left "KUSOYA Limited | [Deck title]", right "[Section] 07". No footer on the Cover or Thank you.
- **Type:**
  - Display: Poppins Bold 92–124.
  - Thank you: ~240.
  - H1: Poppins Bold 52–56/60.
  - Subtitle: Poppins SemiBold 26–28.
  - H2 statement: SemiBold 28–32.
  - Card title: SemiBold 22–27.
  - Big number: Bold 76–104.
  - Body: Roboto 20–24/1.5.
  - Small body: 16–19.
  - Label: Roboto Medium 15–17.
  - Minimum 14 px.
- **Text rules:**
  - Titles ≤ 2 lines, ideally ≤ 8 words, sentence case.
  - Bullets: an outline check-circle in the accent colour, or a 12×3 px dash. Never round dots.
  - ≤ 6 bullets, ~15 words each.
- **Signature underline** under every title: Orange dash 28×5, a 10 px gap, then the line (Blue on light, White on dark). Sized to about 3/4 of the title width (the kit does it). On Thank you: 44×8 + 340×8.
- **Shapes:**
  - Photo cards: 28–40 px radius.
  - Content cards: 24 px radius, #F2F3F4 fill, or white with a 1.5 px #E6E7E8 border.
  - Icon tiles: 56–80 px, radius 14–20, accent at 8–12% with an outline icon.
  - Side columns: 640–704 px.
  - Cards in a row have equal heights.
- **Too much content:** split it into "(1 of 2)" and "(2 of 2)", never shrink the text.

## 5. Logo, pattern, icons, images
- **Logo:**
  - Cover: the white horizontal logo top-left at (112, 88), 64 px high.
  - Hub diagram: the white stacked logo in a Blue square.
  - Thank you: the white icon only, bottom-right, ~120 px.
  - No logo on content slides.
  - For a subsidiary deck, use its lockup on the cover.
- **Pattern:**
  - Once per slide, never behind text, never on a cover photo or the Thank-you slide.
  - Use it on side columns, Blue panels, the agenda column, and the plain cover.
  - The Corporate corner pattern does not count towards the once-per-slide limit.
- **Icons:** Lucide outline from `assets/icons`; one size and colour per group of icons.
- **Photos:**
  - Rounded cards, or full height on one edge.
  - Text on a photo sits on a smooth eased Blue (or subsidiary) gradient, never a hard edge.
  - Software screens go in device mockups on a pale panel, with the whole device shown.
- **Portraits:** face-centred, eyes level across people. Round avatars 120 px; rectangles 4:5.
- **Client references:** the client's building photo, or their logo contained on white or their brand colour.
- **Maps:** a vector outline (White 14% on Blue), numbered Orange pins, the client site as a white ring with an Orange stroke.

## 6. Data and diagrams
- **Key numbers:** ≤ 4 per row, labels ≤ 6 words, the first or key number in Orange.
- **Charts:** flat fills in this order: Blue, Orange, #7AA9D8, #6B6E73, #FDBAAA.
  - 1 px #E6E7E8 gridlines. No 3D or shadows. Pies ≤ 4 slices.
  - **Donuts:** draw them with real proportional arcs (SVG `stroke-dasharray`, or a native chart in PPTX). Never CSS conic tricks that can render wrong. Check each slice against its value.
- **Process steps:** numbered circles (Blue, the last or highlighted one Orange) joined by a light line.
- **Diagrams and org charts:**
  - Every parent connects to every child: draw each connector explicitly, at shape centres. Don't count on stacked divs to fake lines.
  - After rendering, check every box has its line and every line ends on a box.
  - Use dashed lines for support or assurance relations.
- **Tables:** Blue header with White Roboto Medium 16; rows in Roboto 18, alternating White and #F7F9FC; no vertical lines; padding 16–24.
- **Gantt:** week grid, bars in Blue (mobilisation) and Orange (delivery), diamond milestones, and a dashed "Day 0" line.

## 7. Slide template library (pick per slide; adapt, never break the rules)
- **T01 Cover** (always first). Two versions:
  - With a photo: the photo full-bleed, under one smooth eased gradient from the left (solid to ~36%, clear by ~76%).
  - Without a photo: a solid colour with the white pattern in a corner.
  - Small label (e.g. "KUSOYA Presentation", "Proposal"), then the title in Display with the white underline, then a subtitle. Bottom row above a thin white line: "www.kusoya.com" or "Presented to [Audience]" on the left, the date on the right.
  - The cover must never look like Thank you.
- **T02 Agenda:**
  - Light gray side column (704 px) holding "Agenda", the underline and the Blue pattern.
  - Numbered list: Orange numbers, Blue items.
  - For long client decks, split it into **Part A · KUSOYA Limited** and **Part B · [Our proposed solution for Client / Our technology]**, each with a lettered badge and numbering that continues.
- **T02b Column statement + list:** a Blue side column with a statement; a 2×3 list of icon, title and line.
- **T03 Section divider:**
  - Light gray or a colour background, a large number.
  - A **Part divider**: full Blue, an "A"/"B" badge, a big title, and chips listing that part's sections.
- **T04 Who we are:** text with a pull statement, and two overlapping rounded photos.
- **T05 Statement:** one sentence of ≤ 25 words.
- **T06 Key numbers + map:** four big numbers, and a Blue panel with a map.
- **T07 Card grid:** 3 or 6 cards (icon tile, title, 1–2 lines). The key card may be Blue.
- **T08 Photo + text split:** alternate the photo side through the deck.
- **T09 Process / steps.** **T09b Rising steps:** columns of increasing height, the last one topped in Orange.
- **T10 Business arm:** a subsidiary-colour side column; "What we do" and "How it supports [Audience]" lists; a Value card; a key message.
- **T10b Scope in photos:** 3–4 photo cards. **T10c Product / platform:** device mockups on a pale teal panel; module cards; features; a before-and-now comparison; a gallery.
- **T11 Hub / ecosystem:** the stacked logo in the centre with the arms around it, plus an equation. **T11b Needs → response:** paired rows with Orange connectors. **T11c One input → coordinated response:** a flow. **T11d Cycle:** HSE or quality.
- **T12 Org chart:** a Board pill, the CEO card, heads ringed in their arm's colour, a shared-functions band. Connect every line (§6).
- **T12b Leadership profile:**
  - Featured (one per slide) or Pair layout.
  - Each person: portrait, name, title, arm, summary, experience with 2 achievements, previous roles, qualifications.
- **T13 Services overview:** a 3×2 grid of tag cards.
- **T14 Track record by sector.** **T14b Reference clients:** a 4×2 grid; the last cell can be an "Also trusted by" card.
- **T15 Case study.** **T16 Photo gallery:** 3×2 photos with caption chips.
- **T17 Certifications:** one big feature card (e.g. EPRA A1, "Held by Kusoya Real Estate") plus a grid of white cards.
- **Client-solution slides** (Part B of a proposal deck):
  - requirements → solution table, with stat cards and the "We deliver / We supervise" scope;
  - project organogram with assurance and support groups;
  - service reviews: weekly, monthly, quarterly and annual cards, the preparation steps and the KPI targets;
  - coverage map with visit loops;
  - implementation Gantt;
  - commercials: tables, a total card and a donut.
- **T19 Commitment** (optional, before T18).
- **T18 Thank you** (always last):
  - Full Blue (or the subsidiary colour), "Thank you." at ~240 px with the large underline.
  - The full contacts on one row, with Orange outline icons.
  - The white icon bottom-right. No page number.

## 8. Deck recipes
- **Company profile** (20–35):
  - T01 → T02 → T04 → T06 → T07 value proposition → T11 integrated model → T13 services;
  - then per arm: T10 + T10b (+ T10c for Tech);
  - then T11c → T11d HSE → T17 → T09 delivery model → T12 → T12b → T14b → T16 → (Part B: technology T10c slides) → T18.
- **Proposal / tender deck** (12–25):
  - Part A, KUSOYA (shortened profile): T01 → T02 (A/B) → T04 → T06 → T07 → T13 → T17 → T12/T12b → T14b.
  - Part B, the client solution: divider → requirements → organogram → method and reviews → coverage → implementation → commercials.
  - Then T19 (optional) → T18.
- **Client pitch** (8–12): T01 → T04 → T06 → T07 → T11 → T16 → T14b → T19 → T18.
- **Short summary / POC** (2–4, no cover needed when it slots into another deck):
  1. What the client gets: a stat panel (e.g. "7 days of hands-on use") plus 3–6 cards.
  2. How it runs: a numbered scenario flow plus two cards.
  3. Timeline: Before, During and After cards, with day badges.
  4. Takeaways: 4 cards plus a "Next step" band.

  Ask whether it needs a Cover and Thank-you (it does when presented on its own).
- **Internal report** (8–15): T01 → T02 → T06 → charts and tables → T07 → T09 → T05 → T18.
- **Training / Academy:** T01 in Academy colours → T02 → T05 objectives → content → T11d recap → T07 knowledge check → T18.

## 9. Missing assets
- Missing photo: a Light Gray shape at the correct size and radius, with an outline image icon and the caption "Photo: <what it should show>".
- Missing portrait: the same, with an outline user icon and "Portrait photo".
- Missing details: bracketed guide text in #9A9DA1, e.g. "[Role], [Organisation]", "TBC".
- In the hand-off, give a ready image-generation prompt for each missing photo:
  - photorealistic, Kenyan or East African people and setting;
  - KUSOYA Blue or subsidiary-colour uniforms with Orange PPE accents;
  - natural light, eye level, the correct aspect ratio;
  - negative: text, logos, watermarks, distorted hands, cartoon, oversaturated, unsafe practice.
- Some assets cannot be fetched from the web here. If you need one, such as a client building photo, ask for it and keep a tasteful placeholder meanwhile, e.g. a bundled KUSOYA building photo. Say so clearly.

## 10. Build
- **PDF** (default): one HTML `<section>` per slide at 1920 × 1080, then `render_pdf(html, out, '16:9')` from `scripts/kusoya.py`. Use `css_base()`, `icon()`, `ease()`, `logo()` and `pattern()`. Then run `preview()` and look at every slide.
- **Editable PPTX** (when asked, or offered after the PDF): `scripts/kusoya_pptx.py` uses the same pixel coordinates, so port the layout slide by slide.
  - Text, shapes, tables, connectors and charts stay native: a donut is a real chart, so "Edit Data" works.
  - Pre-render complex backgrounds (photo plus gradient, pattern blocks) to an image and put editable text on top.
  - Install the fonts (`install_fonts()`), convert with LibreOffice and check every slide.
  - Tell the user the file uses Poppins and Roboto, and that the PDF is the safe version for a machine without them.
- File name: `KUSOYA_<Client>_<Topic>_<YYYY-MM>.pdf`, or match the user's naming (e.g. a meeting date).

## 11. QA checklist (render and look at every slide)
- **Brand:**
  - Only Poppins and Roboto.
  - Correct colours for a group or single-subsidiary deck.
  - Every title has its underline.
  - Logos untouched and the right version for the background.
  - One icon set.
  - Pattern rules respected.
  - Smooth gradients with no seams.
- **Layout:**
  - Everything within the margins.
  - Equal card heights.
  - No overflow, collisions or orphan words.
  - Text ≥ 14 px.
  - Footer and page numbers correct and in order.
  - Cover first, Thank you last, and the two look different.
- **Diagrams:** every connector present and attached; chart proportions correct.
- **Content:**
  - No invented facts.
  - Names exactly right (brand-core §7: CEO title, product names, client spelling).
  - No "[Insert…]" text.
- **Export:** 16:9, one slide per page, fonts embedded, ≤ ~15 MB.

## 12. Hand-off (short, in the reply)
1. What was made: slide count, style, recipe, parts.
2. The user's requested changes, each marked done.
3. Still needed: placeholders with slide numbers, e.g. the client photo.
4. Please check: wording you wrote, assumptions, licence numbers.
5. Next: offer the editable PPTX if only a PDF was made.
