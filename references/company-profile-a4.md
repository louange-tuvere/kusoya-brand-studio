# Company profiles (A4 documents)

Printed and PDF company profiles for KUSOYA Limited or a subsidiary: portrait A4 brochures, **not slides**. They must look professional, elegant and premium.

Read `brand-core.md` and `company-facts.md` first. Build with `scripts/kusoya.py`: each page is a fixed `<section class="page">` at 210 × 297 mm with absolutely positioned blocks, rendered with `render_pdf(html, out, 'A4')`.

## 1. Intake (one message)
1. **Design:** offer the designs below, with **one recommended** (§2.2), and attach the previews.
2. **Whose profile:** group or one subsidiary. This decides the colours: neutrals + the subsidiary colour.
3. **Special sections:** e.g. "technology in real estate", the systems the arm uses, case studies, a specific client.
4. **Leader(s) to feature:** names, titles, bios and portraits come from the user (the skill holds none).
5. **Output:** PDF first. Offer Word after; it is a heavier rebuild, so say so.

## 2. Designs

### 2.1 The options
| Design | Look | Preview |
|---|---|---|
| **A · Editorial** | Charcoal and white with one accent colour. Each section opens with a large accent number, e.g. "03" in ~62 pt next to the title. Solid colour panels run off the page. Photos bleed to the page edges with offset tint blocks. Icons sit in solid square accent tiles. Big stat rows. Systems appear on laptop mockups. A dark section-divider page with devices. | `previews/company-profile-a4/design-A-editorial-real-estate.jpg` |
| **B · Brochure** | The subsidiary colour as large blocks running off the page, tall rounded capsules, photos with one large rounded corner, the KUSOYA pattern on the colour blocks, a running header (arm name left, section right), and two-line bold titles. | `previews/company-profile-a4/design-B-brochure-support-services.jpg` |
| **C · Binder index** | Mint or tint background, arch-shaped photos, round icon badges, and a binder-tab section index down the right edge of every page; the current tab is filled and named. | Described only. Show a quick 2-page sample before committing. |

### 2.2 How to recommend
- Technical, engineering or premium audience, or a group profile → **A · Editorial**. Real Estate used it.
- Service- and people-led arm, friendly tone, community or hospitality audience → **B · Brochure**. Support Services used it.
- Long reference document readers will flip through and look things up in, such as a capability catalogue → **C · Binder index**.
- If the company has **two profiles side by side** (e.g. Real Estate and Support Services), give them **different designs** so they don't look like copies. The user asked for this before.

## 3. Structure (adapt to the arm)
1. **Cover:**
   - **A:** dark photo cover with the white logo and lockup top-left, the title in two colours, the underline, a tagline, and a "Get in touch" strip with contact tiles.
   - **B:** a colour block over the top half with the pattern, the name in large type, and a full-width photo below.
2. **Contents:**
   - **A:** two columns of numbered sections, plus a dark "About this document" panel.
   - **B:** a colour side column with the contents rows, beside "Who we are".
3. **About:** intro, story, key stats (from the user), a quote. Describe the arm as **"a subsidiary of KUSOYA Limited"**.
4. **What we do:** what we do, how we support clients, a value statement, and the five arms (theirs highlighted).
5. **Services:** e.g. four areas of expertise with photos, then the full service list with icons.
6. **Arm-specific sections**, for example:
   - **Real Estate, technology in real estate:**
     - a divider page;
     - how tech helps buildings perform (6 benefits);
     - the lifecycle stack: BuildWise → Solid J. → Soli-Space → Safeguard → ESG Hub;
     - one page per system, with the screenshot in a laptop mockup, key modules, and a "What it means for your property" dark panel.

     Number the system pages "System 1 of 5" etc., small and in a pill, so they don't compete with the section numbers.
   - **Support Services:** "Our people" (trained, supervised, Tap & Go attendance); "Technology behind the service" (Solid J. waste dashboard, Tap & Go mobile, Safeguard).
7. **How we deliver:** the 6-step model plus the HSE cycle. The white KUSOYA hard hat image (`objects/kusoya_hard-hat-white.png`) works well on the HSE panel, with no glow behind it.
8. **Certifications:** the key licence as a feature card (EPRA A1 for Real Estate; PCPB for Support Services), plus cards for NCA, DOSH, ODPC, NITA, NEMA as relevant.
9. **Leadership:**
   - The head of the arm (details from the user): portrait, summary, experience, previous roles, qualifications.
   - A **"Backed by KUSOYA Limited"** line: "[Arm] is a subsidiary of KUSOYA Limited, led by [name] - Group CEO." (name from the user)
10. **Selected clients** (only if the user provides them): photo cards with a sector tag, plus an "Also trusted by" row.
11. **Back page:**
    - Photo on top. The logo **top-left**, over the photo.
    - "Let's keep your buildings working better." (or the arm's line) where the logo would sit, then the contacts in a grid.
    - The KUSOYA pattern bottom-right, faint.
    - Only "© 2026 Kusoya Limited", **centred**. No "member of" line.
    - No section number on the contact page.

## 4. Rules that came from reviews
- **Section numbers must be obvious:** the first page of each section starts with a big number. Later pages show a small "03 · Our systems" label.
- **Connectors and flows:** arrows sit between the icon tiles, never through them. Use a dashed connector plus a small chevron, stopping short of each tile.
- **Device mockups:** real screenshots inside `images/mockups/laptop_mockup-solidj.png`. The laptop screen area is x 188–1411, y 61–827 px of that PNG, so paste the screen there; this crops the right edge of a wide screenshot slightly. Add a note when a screenshot shows demo data or a real user's name.
- Photos bleed to the page edges, or sit in panels with an offset tint block behind them.
- Body 9–10 pt Roboto; titles Poppins Bold 22–26 pt; page number "n / N" bold black, bottom right; running footer "[Arm] | Company profile".
- One-subsidiary colour rule (brand-core §2.1): e.g. Real Estate is Orange + charcoal #1A1A1A, Support Services is Green #035135 + mint #E6EEEA.
- Smooth eased fades only. Keep shadows soft or none.
- Check every page at full size; fix overflow, collisions and orphans before delivering.

## 5. Word version
When asked:
- rebuild it with docx-js or python-docx (header and footer as PNG layers, tables, styles), or put each page as a full-page image with editable text frames on top;
- keep it in parity with the PDF;
- warn that a Word version of a design-heavy brochure is mainly for text edits.
