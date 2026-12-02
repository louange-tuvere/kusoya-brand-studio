# KUSOYA brand core — read for every job

This file is the **single source of truth**. Where any other reference (or an older prompt) says something different, **this file wins**.

## 1. Who KUSOYA is
- **KUSOYA Limited**: an integrated facilities management company based in Nairobi, Kenya. 100% Kenyan owned.
- Positioning: **"Where Facilities Management Meets Technology"**. Brand idea: **"Making places work better."**
- The brand should feel professional but not cold, modern but not trendy, technical but still human, confident but approachable.
- In a general company description, say "technology solutions" (KUSOYA has several platforms), not only "Solid J.".

## 2. Business arms (current)
Five arms. Describe each as **"a subsidiary of KUSOYA Limited"** (never "part of" or "a member of"). In closing lines write **"Backed by KUSOYA Limited"**, not "the KUSOYA group".

| Arm | Colour | Tint (cards, panels) | Title colour on white | Tagline |
|---|---|---|---|---|
| KUSOYA Limited (master / group) | Blue **#004589** + Orange **#F95C38** | #E8F1F8 | Blue | Where Facilities Management Meets Technology |
| Kusoya Tech | Teal **#00A9B7** | #E5F6F8 | Black #1A1A1A | From data to decisions. |
| Kusoya Support Services | Green **#035135** | #E6EEEA | Green | Supporting What Matters. |
| Kusoya Real Estate | Orange **#F95C38** | #FEE9E1 | Black #1A1A1A | Keeping Buildings Working Better. |
| Kusoya Academy | Blue **#004589** | #E8F1F8 | Blue | Building Skills. Shaping the Future. |
| Kusoya Advisory (formerly Kusoya Commercial) | Burgundy **#743042** | #F3E9EC | Burgundy | — (ask; do not invent) |

- **Kusoya Capital and Kusoya Impact Hub are not active arms.** Do not show them, even if an older file lists them. Security is a service under Real Estate, not an arm.
- What sits where:
  - **Support Services:** housekeeping and laundry services (write "housekeeping", not "cleaning"), pest control and hygiene, washroom management, landscaping and gardening, waste management, reception, help desk, moves/adds/changes, archiving.
  - **Real Estate:** building and fabric maintenance, interior design and fit-out, integrated facilities management, critical environment maintenance, electrical (EPRA Class A1) and mechanical maintenance, plumbing systems, security services, asset management, projects.
  - **Tech:** the software products (§7).
  - **Academy:** training only.
  - **Advisory:** audits and consultancy.

### 2.1 Colour rules
- **Group document:** Blue is primary, Orange is the accent (≈ 60% white/light gray, 30% blue, ≤ 10% orange). Subsidiary colours only on that subsidiary's own pages.
- **Document for one subsidiary (slides, profiles, posters):** only the neutrals + that subsidiary's colour. No KUSOYA Blue/Orange outside the logo artwork.
  - **Exception: proposals and formal stationery** (letters, invoices, receipts, delivery notes, acknowledgements, job cards) keep KUSOYA Blue and Orange as the main colours, with the subsidiary colour as a light touch (≤ 10%). See each reference.
- Neutrals: White #FFFFFF, Light Gray #E6E7E8 / #F2F3F4, Ink #1A1A1A, Text #333333, Muted #6B6E73, Lines #E3E5E8, Placeholder #9A9DA1.
- Extra (colourful presentation styles only): Dark navy #001F33, Slate #2A3E55, Orange gradient `linear-gradient(135deg,#F95C38,#FB8B6F)`.
- Contrast: body under 28 px needs 4.5:1. White text on Teal/Orange/Light colours only at large sizes; put small text on white or a tint.

## 3. Typography
- **Poppins** (Medium, SemiBold, Bold) for titles and display; **Roboto** (Regular, Medium, Bold) for body, labels, tables, footers. Both bundled in `assets/fonts`.
- **GoodTimes is for the logo artwork only.** Never type the logo.
- Sentence case for titles. Left-aligned text, never justified. No all-caps paragraphs (small spaced labels are fine).

## 4. Signature elements
- **Signature underline** under every title: a short accent **dash** + a small gap + a **line**.
  - Slides and A4 profiles: total length about **3/4 of the title width** (the `.ul` markup + `underline_js` in `scripts/kusoya.py` sizes it).
  - Proposals: about **half the title width**, not too thin (proposal reference).
  - Group: Orange dash, Blue line. One subsidiary: dash in the subsidiary colour, line Black. On a coloured background: White.
- **Page numbers** on documents: plain black, bold, bottom right, as **"3 / 17"**. Slides: two-digit number at the bottom right of the footer.
- **Last page of every presentation is "Thank you"** with the full contacts. **Proposals and formal documents never end with "Thank you"**; their back page is a formal closing (contacts, logo).
- **Gradients must be smooth:** many eased stops (`ease()` in the kit), never 2–3 stops, and never a solid panel butted against a fade.
- **Shadows:** avoid heavy shadows and outline boxes (they print as grey boxes in some PDF viewers). A soft drop shadow under a device or object image is fine.

## 5. Logo, pattern, icons, images
- **Logos:** use only the files in `assets/logos` (see `assets/INDEX.md`). Colour version on white/light; white version on Blue, dark, coloured or photo backgrounds. Never redraw, recolour outside the provided variants, stretch, outline or rearrange. Subsidiary lockups: `kusoya-<arm>_lockup_<colour>.png`.
  - `assets/logos` was built from the approved PNG artwork. The original `KUSOYA-LOGO.svg` has a live-text wordmark and a clipped icon: **do not use it**.
- **Pattern:** `assets/pattern/kusoya_pattern_<colour>.png`. White/light gray on dark, Blue/Orange/Black (or the subsidiary colour) on light. 10–60% opacity, once per page, bleeding off an edge or a corner, never behind body text, never on a cover photo. Use the file as exported: never re-rotate, mirror or stretch it.
- **Icons:** Lucide outline icons in `assets/icons` (the brand style: outline, rounded, 2 px at 24 px, one colour). Never filled or two-tone.
- **Images:** real people, real facilities, real work. Bundled photos in `assets/images` (indexed). Portraits: crop on the face, keep eyes level across people. Software screens go **inside device mockups** (whole device visible). Remove image backgrounds when the user asks for "no background" (rembg works well).

## 6. Contacts (use exactly)
- Phone **+254 757 739 603** · Email **info@kusoya.com** · Website **www.kusoya.com** · Social **@kusoya_limited**
- Office **2129 Office Suites, Westlands, Nairobi** · Postal **P.O. Box 13350-00100**

## 7. Names to get right
- **Products (Kusoya Tech):**
  - **Solid J. Platform** / **Solid J.**: the integrated facility management system. Never "Solid IFMS" or "Kusoya IFMS"; write "IFMS" only if the client's own document uses it.
  - **Soli-Space**: the property management system (formerly "PropTech").
  - **BuildWise**: project management.
  - **Tap & Go**: time and attendance (formerly "Niko Site").
  - **E-Learning**: the Academy e-learning platform (formerly "E-Soma").
  - **SoliRoom**: the hotel management system.
  - **Kusoya ESG Hub**: ESG and sustainability reporting.
  - **Kusoya Safeguard**: HSE incident management.
- **People:** this skill holds no names of leaders or staff. Ask the user for the name and exact title of anyone featured (and their portrait), and write them exactly as given. The group head's title is **"Group CEO"**; never invent or expand titles.
- **In running text:** write "Kusoya Limited" the first time, then "Kusoya". Write "KUSOYA" in capitals only for the logo and display use. Write a subsidiary's full name the first time. Write "the Client" with a capital C in proposals and contracts.
- **Client names:** spell them exactly as the client does (full legal or trading name, apostrophes included). Check the client's website when unsure.

## 8. Voice
- Short, plain and specific. Active voice. No hype ("world-class", "revolutionary"), no exclamation marks.
- **Never invent facts:** no made-up numbers, clients, certifications, quotes or people. Shorten or rephrase the user's own content, and list in the hand-off what you wrote or assumed.
- Dates: "18 November 2026". Currency: "KES 426,552".

## 9. Files
- Name outputs `KUSOYA_<Client or Audience>_<Topic>_<YYYY-MM>.pdf`, or follow the user's own naming when they give one.
- Deliver a **PDF first**. Offer the editable version (PPTX for decks, DOCX for documents) as a follow-up, or make it straight away when asked. Keep the two versions in parity.
- **Credits** (when a document needs a credit line): Louange Kambale Tuvere, UI/UX and Brand Lead – KUSOYA Limited.
