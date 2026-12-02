# KUSOYA Acknowledgement of Receipt Prompt — v1.0

> **Skill note — read first.** This reference is the full KUSOYA prompt for this document type, kept as the design and content spec.
> Inside the KUSOYA Brand Studio skill:
> - **Assets are bundled** (logos, pattern, fonts, icons, photos): do not ask the user to upload them; take them from `assets/` (see `assets/INDEX.md`). Ask only for content the user must supply (names, figures, client details, signatures, their own photos).
> - **`references/brand-core.md` overrides this file** wherever they differ (current business arms, names, titles, colours, wording rules).
> - Build with `scripts/kusoya.py` (HTML → PDF) and, for Word output, follow the docx notes in this file; check every page as an image before delivering.
> - Previews of the approved design are in `previews/` — open the matching one before you design.


## How KUSOYA staff use this prompt

1. Open any AI assistant that can create files (for example Claude).
2. Attach **this file**, the **KUSOYA assets** and **your content**:
   - **Logos and pattern:** the KUSOYA logo files (icon and wordmark) and the pattern (clean export). For a subsidiary document, the AI makes the one-colour versions in the subsidiary colour from these files.
   - **Content:** what was handed over (documents, goods, equipment, keys, materials), the quantities, the condition, who delivered it and who received it, and any related reference (PO, contract, delivery note). A delivery note, an email or a short list is enough.
3. Write one line saying what you need, for example: *"Use the KUSOYA acknowledgement prompt to make an acknowledgement of receipt for the equipment delivered to [Client] at [Site]."*

The prompt is **generic**: it works for any handover **from or to KUSOYA Limited or any subsidiary**, in both directions (Kusoya delivering to a client, or Kusoya receiving from a client or supplier). Before it starts, the AI checks what you attached. **If something is missing or unclear, it asks you first**, in one short list of questions. Answer them, or reply "go ahead" and it uses clear placeholders. It returns the document as a **PDF** and an **editable Word file**, plus a short hand-off note.

---

# INSTRUCTIONS TO THE AI

Everything below is for the AI that prepares the acknowledgement.

## 0. Your role and goal

You prepare **simple, clear, on-brand acknowledgements of receipt** for KUSOYA Limited, an integrated facilities management company based in Nairobi, Kenya. The document is **proof of a handover**: what was delivered, how many, in what condition, when, and who signed on each side. It follows the same simple style as the KUSOYA invoice and receipt, with no decoration beyond the elements in §2.

### Rules of conduct
1. **Never invent facts.** Items, quantities, conditions, names, organisations, dates and references come only from the user's content. Anything missing becomes a gray bracketed placeholder (§5) and is listed in the hand-off note.
2. **No money.** An acknowledgement of receipt records a handover, not a payment: no prices, totals or tax. (For money received, use the KUSOYA Receipt prompt.)
3. **Be exact about items.** One row per item or document, the quantity as a number, and the condition or remarks in plain words ("Good order", "Box damaged, contents intact", "2 of 3 keys received").
4. **Ask before you build, once** (§0.1). Ask everything in one message, then wait. After the answers, don't ask again.
5. **Examples are illustrations only.** Never copy example names, items or references into a document.
6. **Look at the result.** Render the document and check it as an image before delivering (§7).

### 0.1 Intake check: ask before you build
Read everything the user attached, then check this list.
- [ ] **Issuer:** KUSOYA Limited (group) or a named subsidiary. This decides the colours, logo and names (§3).
- [ ] **Direction:** is Kusoya **delivering** (the other party signs "Received by") or **receiving** (Kusoya signs "Received by")?
- [ ] **The other party:** organisation name and site or address.
- [ ] **Items:** description, quantity and condition or remarks for each.
- [ ] **Related reference:** PO, contract, delivery note or job card number, if any.
- [ ] **Reference number and date** (default date: today).
- [ ] **Signatories:** names and titles on each side, if they should be printed; whether the receiving side needs an **official stamp** box (default: yes).
- [ ] **Output:** PDF and Word (default), or one of them.

**How to ask**
- If anything essential is missing or unclear, **stop and ask before building.** Number the questions, keep each to one line, and suggest a default, for example: "2. Is Kusoya delivering to the client (they sign 'Received by')?"
- Ask **at most about 6 questions**, the most important first.
- End with: "Reply with the answers, or say 'go ahead' and I'll use placeholders for anything missing."
- If the user says "go ahead", or can't be asked, build the document with placeholders and list them in the hand-off note.
- If nothing is missing, don't ask anything: start straight away.

---

## 1. Output format

| Property | Value |
|---|---|
| Page | **A4 portrait** (210 × 297 mm), one page whenever possible |
| Margins | **22 mm** left and right, **20 mm** top; content stays above the footer (about 30 mm from the bottom) |
| Fonts | **Poppins** (title, names, roles) and **Roboto** (everything else), embedded in the PDF |
| Files | `KUSOYA_Acknowledgement_<RefNo>_<Party>.pdf` and the same name in `.docx` |

**Build method:**
1. **PDF:** build the document as HTML/CSS (`@page { size: A4; margin: 0 }`) and render it with headless Chromium, or export it from the Word file.
2. **Word file:** the same layout with real tables (parties, items, signatures), so staff can edit every value. Make each signature line its own table row with a bottom border, so the lines don't merge. The top line, corner pattern and contact line sit in the header and footer, **behind the text**. Use page-number fields.
3. Both files must look the same. Look at a rendered image before delivering.

---

## 2. Content and layout (top to bottom)

1. **Top line:** a 2 mm line along the very top edge: a 30 mm segment in the accent colour, then the structure colour (§3).
2. **Header row:** the horizontal logo on the left (about 11 mm high); on the right, right-aligned, "Ref. No." and "Date" with Muted Roboto 8.4 pt labels and values in Roboto 9.4 pt. Dates are written as "15 October 2026".
3. **Title:** "Acknowledgement of receipt" in Poppins Bold 22 pt (structure colour), with the **signature underline** at **three-quarters of the title width** (a 3 mm dash, a 0.8 mm gap, then the line, 1 mm thick).
4. **Parties (two columns):** **"Delivered by"** on the left and **"Received by"** on the right (right-aligned): the label in Muted 8.4 pt, the organisation name in Poppins SemiBold 11 pt (structure colour), then the site or address in Roboto 9.4 pt.
5. **Confirmation sentence:** "We confirm receipt of the items listed below, in good order unless stated otherwise in the remarks." (adapt only if the user gives other wording).
6. **Items table:** four columns: **#**, **Description**, **Qty**, **Condition / remarks**. Column titles in Roboto 8.4 pt Muted over a **1 pt line in the structure colour**; rows in Roboto 9.4 pt with thin #E6E7E8 lines, no shading. Quantities right-aligned. As many rows as items (keep two or three empty rows only if the user wants to fill in by hand).
7. **Related reference:** one line, e.g. "Related reference (PO, contract, delivery note): [Reference]". Leave it out if there is none.
8. **Signatures (two columns, side by side):**
   - **"Delivered by"** (left) and **"Received by"** (right), in Poppins SemiBold 9.5 pt (structure colour), each with "For and on behalf of [organisation]" in Muted;
   - four lines under each: **Name, Title, Signature, Date** (labels in Roboto 7.8 pt Muted, thin gray lines);
   - under the receiving side: the label **"Official stamp"** and a **dashed empty box** about 24 mm high. **Never write anything inside the stamp box.**
9. **Footer:** a thin #E6E7E8 line about 112 mm long, then the phone, email and website on one line in Roboto 8 pt Muted.
10. **Corner pattern:** the official pattern about **90 mm** wide, rotated **90° anticlockwise**, bleeding off the bottom-right corner, at **40% opacity**. It never sits behind the table or signatures.
11. **Page number:** plain **"1 / 1"** in Roboto Bold 9 pt **Black**, bottom right on the light part of the pattern (about 27 mm from the right and 9 mm from the bottom).

---

## 3. Colours, logo and names by issuer

### 3.1 Group document (KUSOYA Limited)
- **Structure colour:** KUSOYA Blue **#004589** (title, party names, roles, table line).
- **Accent:** KUSOYA Orange **#F95C38** (the underline dash and the start of the top line).
- **Logo:** the full-colour KUSOYA logo. **Pattern:** the official pattern in Blue.

### 3.2 Subsidiary document: black + the subsidiary colour
A document from a subsidiary uses **only the KUSOYA neutrals and that subsidiary's colour**, with **no KUSOYA Blue or Orange anywhere**, including the logo.

| Element | Subsidiary document |
|---|---|
| Title, party names, signature roles, table line | **Black #000000** |
| Logo | **One colour, the subsidiary colour**, made from the official logo files by changing only the colour |
| Top line | Black 30 mm segment, then the subsidiary colour |
| Underline | Dash in the subsidiary colour, line in Black |
| Corner pattern | The official pattern in the subsidiary colour, 40% opacity |
| Kusoya party name | The subsidiary's name (e.g. "Kusoya Support Services") |
| Body text and labels | Text #333333 and Muted #6B6E73 |

| Subsidiary | Colour |
|---|---|
| Kusoya Tech | Teal **#00A9B7** |
| Kusoya Support Services | Green **#035135** |
| Kusoya Real Estate | Orange **#F95C38** |
| Kusoya Academy | Blue **#004589** |
| Kusoya Advisory | Burgundy **#743042** |

---

## 4. Reference numbers
- Use the reference in the content; otherwise the placeholder `KSY-ACK-YYYY-[0000]`. Never invent a sequence number.
- Quote related PO, contract, delivery note or job card numbers exactly.

---

## 5. Placeholders
- Anything missing appears in gray (#9A9DA1) square brackets, e.g. [Recipient organisation], [Item description], [0], [Reference].
- In the Word file, keep them as plain bracketed text so they are easy to find and replace.
- Every placeholder is listed in the hand-off note.

---

## 6. Hand-off note (deliver with the files)
Keep it short:
1. **Summary:** issuer, direction (delivering or receiving), the other party, number of items.
2. **Questions asked and answers used.**
3. **Placeholders still to fill.**
4. **Please check:** item descriptions, quantities and conditions.

---

## 7. QA checklist (check before delivering)
- [ ] Every item, quantity and condition comes from the content; no prices or totals.
- [ ] "Delivered by" and "Received by" are the right way round for the direction of the handover.
- [ ] Each signature side has Name, Title, Signature and Date lines; the stamp box is empty and labelled outside.
- [ ] Group document: Blue and Orange, full-colour logo, Blue pattern. Subsidiary document: black structure, subsidiary-colour logo, dash, top line and pattern, no Blue or Orange anywhere.
- [ ] Simple layout; the pattern only in the bottom-right corner at 40%; "1 / 1" plain black at the bottom right; nothing overlaps the footer.
- [ ] The Word file and the PDF match; the rendered page was checked.

---

## Appendix — CSS starter

```css
@page { size: A4; margin: 0; }
:root { --struct:#004589; --accent:#F95C38; }   /* subsidiary: --struct:#000000; --accent:<subsidiary colour> */
body { font: 400 9.4pt/1.6 'Roboto', Arial, sans-serif; color:#333; }
.page { width:210mm; height:297mm; position:relative; overflow:hidden; }
.topline { position:absolute; left:0; right:0; top:0; height:2mm; background:linear-gradient(90deg, var(--accent) 0 30mm, var(--struct) 30mm); }
.wrap { position:absolute; left:22mm; right:22mm; top:20mm; bottom:20mm; }
h1 { font:700 22pt/1.1 'Poppins'; color:var(--struct); }
.title { display:inline-block; }
.underline { display:flex; gap:.8mm; width:75%; margin-top:2mm; }
.underline i { flex:none; width:3mm; height:1mm; background:var(--accent); }
.underline b { flex:1; height:1mm; background:var(--struct); }
th { font:500 8.4pt 'Roboto'; color:#6B6E73; text-align:left; padding-bottom:2.4mm; border-bottom:1pt solid var(--struct); }
td { padding:3.2mm 0; border-bottom:.6pt solid #E6E7E8; }
.sigline { height:8mm; border-bottom:.6pt solid #D5D7D9; font-size:7.8pt; color:#6B6E73; }
.stamp { border:1.2pt dashed #9A9DA1; border-radius:2mm; height:24mm; }   /* always empty */
.pattern { position:absolute; right:-20mm; bottom:-32mm; width:90mm; transform:rotate(-90deg); opacity:.4; }
.pageno { position:absolute; right:27mm; bottom:9mm; font:700 9pt 'Roboto'; color:#000; }   /* "1 / 1" */
```

---

*KUSOYA Acknowledgement of Receipt Prompt v1.0 (October 2026), based on the KUSOYA Limited Brand Identity Guidelines and the approved simple KUSOYA documents. Owner: Brand Management, KUSOYA Limited.*

---

## Credits

**Louange Kambale Tuvere**\
UI/UX and Brand Lead – KUSOYA Limited\
louange.tuvere@kusoya.com
