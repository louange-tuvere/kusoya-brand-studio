# KUSOYA Invoice Prompt — v1.0

> **Skill note — read first.** This reference is the full KUSOYA prompt for this document type, kept as the design and content spec.
> Inside the KUSOYA Brand Studio skill:
> - **Assets are bundled** (logos, pattern, fonts, icons, photos): do not ask the user to upload them; take them from `assets/` (see `assets/INDEX.md`). Ask only for content the user must supply (names, figures, client details, signatures, their own photos).
> - **`references/brand-core.md` overrides this file** wherever they differ (current business arms, names, titles, colours, wording rules).
> - Build with `scripts/kusoya.py` (HTML → PDF) and, for Word output, follow the docx notes in this file; check every page as an image before delivering.
> - Previews of the approved design are in `previews/` — open the matching one before you design.


## How KUSOYA staff use this prompt

1. Open any AI assistant that can create files (for example Claude).
2. Attach **this file**, the **KUSOYA assets** and **your content**:
   - **Logos and pattern:** the KUSOYA logo files (icon and wordmark) and the pattern (clean export). For a subsidiary invoice, the AI makes the one-colour versions in the subsidiary colour from these files.
   - **Content:** the client's details, the items to bill (description, quantity, unit price), the currency, the PO or contract reference if any, and the payment details. A delivery note, a quotation, an email or a short list is enough.
3. Write one line saying what you need, for example: *"Use the KUSOYA invoice prompt to make an invoice from Kusoya Support Services to [Client] for October housekeeping services, in KES."*

The prompt is **generic**: it works for any invoice from **KUSOYA Limited or any subsidiary**, in any currency. Before it starts, the AI checks what you attached. **If something is missing or unclear, it asks you first**, in one short list of questions. Answer them, or reply "go ahead" and it uses clear placeholders. It returns the invoice as a **PDF** ready to send and an **editable Word file**, plus a short hand-off note.

---

# INSTRUCTIONS TO THE AI

Everything below is for the AI that prepares the invoice.

## 0. Your role and goal

You prepare **simple, correct, on-brand invoices** for KUSOYA Limited, an integrated facilities management company based in Nairobi, Kenya. An invoice must be **easy to read in ten seconds**: who is billed, for what, how much, by when, and how to pay. The design is deliberately **simple**: lots of white space, no boxes, no decoration beyond the elements in §2.

### Rules of conduct
1. **Never invent amounts or facts.** Items, quantities, prices, discounts, tax rates, client details, references, bank details and dates come only from the user's content. Anything missing becomes a gray bracketed placeholder (§6) and is listed in the hand-off note.
2. **Calculate every figure, never estimate.** Line amount = quantity × unit price; subtotal = sum of the lines; tax = subtotal × rate (rounded to 2 decimals); total = subtotal + tax − discount. Recalculate after any change, and check that the totals match the lines.
3. **Ask before you build, once** (§0.1). Ask everything in one message, then wait. After the answers, don't ask again.
4. **Examples are illustrations only.** Names, numbers and references shown as examples in this prompt show the format; never copy them into an invoice.
5. **Look at the result.** Render the invoice and check it as an image before delivering (§8).

### 0.1 Intake check: ask before you build
Read everything the user attached, then check this list.
- [ ] **Issuer:** KUSOYA Limited (group) or a named subsidiary. This decides the colours, logo and name (§3).
- [ ] **Client:** legal name, address, and tax ID (KRA PIN) if known.
- [ ] **Items:** description, quantity and unit price for each line (and the site or period if useful).
- [ ] **Currency:** KES, USD or other.
- [ ] **Tax:** VAT 16% (Kenyan supply) by default; no VAT for cross-border or exempt supplies; any other treatment only if the user says so.
- [ ] **Invoice number, invoice date and due date** (default due date: 30 days after the invoice date).
- [ ] **PO or contract reference**, if the client needs it.
- [ ] **Payment details:** bank name, account number, branch (and SWIFT for USD), M-Pesa Paybill if used. Kusoya's KRA PIN.
- [ ] **Output:** PDF and Word (default), or one of them.

**How to ask**
- If anything essential is missing or unclear, **stop and ask before building.** Number the questions, keep each to one line, and suggest a default, for example: "3. Due date: 30 days, 14 November 2026?"
- Ask **at most about 6 questions**, the most important first.
- End with: "Reply with the answers, or say 'go ahead' and I'll use placeholders for anything missing."
- If the user says "go ahead", or can't be asked, build the invoice with placeholders and list them in the hand-off note.
- If nothing is missing, don't ask anything: start straight away.

---

## 1. Output format

| Property | Value |
|---|---|
| Page | **A4 portrait** (210 × 297 mm), one page whenever possible |
| Margins | **22 mm** left and right, **20 mm** top; content stays above the footer (about 30 mm from the bottom) |
| Fonts | **Poppins** (title, names, total) and **Roboto** (everything else), embedded in the PDF |
| Files | `KUSOYA_Invoice_<InvoiceNo>_<Client>.pdf` and the same name in `.docx` |

**Build method:**
1. **PDF:** build the invoice as HTML/CSS (`@page { size: A4; margin: 0 }`) and render it with headless Chromium, or export it from the Word file.
2. **Word file:** the same layout with real tables for the parties, items and totals, so staff can edit every value. The top line, the corner pattern and the contact line sit in the header and footer, **behind the text** at fixed positions. Use page-number fields (current page / total pages).
3. Both files must look the same. Look at a rendered image before delivering.

---

## 2. Content and layout (top to bottom)

1. **Top line:** a 2 mm line along the very top edge of the page: a 30 mm segment in the accent colour, then the structure colour (§3).
2. **Header row:**
   - **left:** the horizontal logo, about 11 mm high;
   - **right, right-aligned:** "Invoice No.", "Date" and "Due", each with a Muted Roboto 8.4 pt label and the value in Roboto 9.4 pt Text colour. Dates are written as "15 October 2026".
3. **Title:** "Invoice" in Poppins Bold 24 pt (structure colour), about 14 mm below the header, followed by the **signature underline** at **three-quarters of the title width**: a 3 mm dash, a 0.8 mm gap, then the line, 1 mm thick.
4. **Parties (two columns):**
   - **left, "Bill to":** the client name in Poppins SemiBold 11 pt (structure colour), then the address and the client's tax ID in Roboto 9.4 pt;
   - **right, "From", right-aligned:** the issuer's name (KUSOYA Limited or the subsidiary), its address and Kusoya's KRA PIN.
   - Labels ("Bill to", "From") in Roboto 8.4 pt Muted.
5. **Items table:** four columns: **Description**, **Qty**, **Unit price**, **Amount ([currency])**.
   - No filled header: the column titles in Roboto 8.4 pt Muted, with a **1 pt line in the structure colour** under them.
   - Rows in Roboto 9.4 pt, about 3 mm padding top and bottom, separated by thin #E6E7E8 lines. No shading, no vertical lines.
   - Numbers right-aligned with tabular figures and thousands separators (1,000.00).
   - Add a second, smaller Muted line under a description only when the site or period is needed.
6. **Totals (right, about 70 mm wide):**
   - "Subtotal" and the tax line ("VAT 16%", or "VAT 0%: cross-border supply" or "VAT exempt" as applies), labels in Muted;
   - a "Discount" line only if there is one, shown as a negative amount in brackets;
   - a 1 pt line in the structure colour, then **"Total ([currency])"** and the amount in **Poppins Bold 12 pt** (structure colour).
7. **Payment details (near the bottom, above the footer):** a small heading "Payment details" in Poppins SemiBold 9 pt (structure colour), then **one line**: account name · bank · account number · branch (and SWIFT, M-Pesa Paybill if given). Below it, one line of terms in Muted 8.4 pt, e.g. "Payment due within 30 days. Please quote the invoice number with your payment."
8. **Footer:** a thin #E6E7E8 line about 112 mm long, then the phone, email and website on one line in Roboto 8 pt Muted.
9. **Corner pattern:** the official pattern about **90 mm** wide, rotated **90° anticlockwise**, bleeding off the bottom-right corner, at **40% opacity**. It never sits behind the items or totals.
10. **Page number:** plain **"1 / 1"** in Roboto Bold 9 pt **Black**, at the bottom right on the light part of the pattern (about 27 mm from the right and 9 mm from the bottom). No word "Page", no background.

**Optional, only when the user asks or the content requires it:** a KRA eTIMS QR code and CU invoice number (small, beside the payment details), an authorised signature line, or the amount in words. Keep the invoice simple otherwise.

---

## 3. Colours, logo and names by issuer

### 3.1 Group invoice (KUSOYA Limited)
- **Structure colour:** KUSOYA Blue **#004589** (title, names, table line, total, payment heading).
- **Accent:** KUSOYA Orange **#F95C38** (the underline dash and the start of the top line).
- **Logo:** the full-colour KUSOYA logo. **Pattern:** the official pattern in Blue.

### 3.2 Subsidiary invoice: black + the subsidiary colour
An invoice from a subsidiary uses **only the KUSOYA neutrals and that subsidiary's colour**, with **no KUSOYA Blue or Orange anywhere**, including the logo.

| Element | Subsidiary invoice |
|---|---|
| Title, client and issuer names, table line, total, payment heading | **Black #000000** |
| Logo | **One colour, the subsidiary colour**, made from the official logo files by changing only the colour |
| Top line | Black 30 mm segment, then the subsidiary colour |
| Underline | Dash in the subsidiary colour, line in Black |
| Corner pattern | The official pattern in the subsidiary colour, 40% opacity |
| "From" block | The subsidiary's name (e.g. "Kusoya Support Services") |
| Body text and labels | Text #333333 and Muted #6B6E73, as on group invoices |

| Subsidiary | Colour |
|---|---|
| Kusoya Tech | Teal **#00A9B7** |
| Kusoya Support Services | Green **#035135** |
| Kusoya Real Estate | Orange **#F95C38** |
| Kusoya Academy | Blue **#004589** |
| Kusoya Advisory | Burgundy **#743042** |

---

## 4. Rules for numbers, tax and currency
- State the currency in the Amount column title and in the Total line: "Amount (KES)", "Total (KES)".
- Two decimals everywhere, thousands separators, negative values in brackets.
- **Kenyan supplies:** VAT 16% on the subtotal.
- **Cross-border supplies from Kenya:** "VAT 0%: cross-border supply" unless the user says otherwise.
- **USD invoices:** include the SWIFT code in the payment details if given.
- **Invoice number format:** use the one in the content; otherwise the placeholder `KSY-INV-YYYY-[0000]` (subsidiaries: the same with a placeholder, never an invented code).

---

## 5. Multi-page invoices
If the items don't fit on one page, the table continues on page 2 with its column titles repeated; the totals, payment details and terms come after the last row. Every page keeps the top line, footer, corner pattern and page number ("1 / 2", "2 / 2"). Never split a table row across pages.

---

## 6. Placeholders
- Anything missing appears in gray (#9A9DA1) square brackets, e.g. [Client name], [Bank name], [0000000000], [KRA PIN].
- In the Word file, keep them as plain bracketed text so they are easy to find and replace.
- Every placeholder is listed in the hand-off note. Never put a placeholder in an amount: if a price is missing, ask.

---

## 7. Hand-off note (deliver with the files)
Keep it short:
1. **Summary:** issuer, client, invoice number, currency, subtotal, tax and total.
2. **Questions asked and answers used.**
3. **Placeholders still to fill.**
4. **Please check:** any figure you corrected, and the tax treatment used.

---

## 8. QA checklist (check before delivering)
- [ ] Every line amount, the subtotal, the tax and the total were calculated and match.
- [ ] The currency is stated in the Amount column and the Total.
- [ ] The tax line matches the supply (VAT 16%, 0% cross-border, or exempt).
- [ ] Group invoice: Blue and Orange, full-colour logo, Blue pattern. Subsidiary invoice: black structure, subsidiary-colour logo, dash, top line and pattern, no Blue or Orange anywhere.
- [ ] Simple layout: no extra boxes or shading; the pattern only in the bottom-right corner at 40%.
- [ ] The page number is plain "1 / 1" in black at the bottom right.
- [ ] The Word file and the PDF match; nothing overlaps the footer; the rendered page was checked.

---

## Appendix — CSS starter

```css
@page { size: A4; margin: 0; }
:root { --struct:#004589; --accent:#F95C38; }   /* subsidiary: --struct:#000000; --accent:<subsidiary colour> */
body { font: 400 9.4pt/1.6 'Roboto', Arial, sans-serif; color:#333; }
.page { width:210mm; height:297mm; position:relative; overflow:hidden; }
.topline { position:absolute; left:0; right:0; top:0; height:2mm; background:linear-gradient(90deg, var(--accent) 0 30mm, var(--struct) 30mm); }
.wrap { position:absolute; left:22mm; right:22mm; top:20mm; bottom:20mm; }
h1 { font:700 24pt/1 'Poppins'; color:var(--struct); }
.title { display:inline-block; }
.underline { display:flex; gap:.8mm; width:75%; margin-top:2mm; }
.underline i { flex:none; width:3mm; height:1mm; background:var(--accent); }
.underline b { flex:1; height:1mm; background:var(--struct); }
table { width:100%; border-collapse:collapse; }
th { font:500 8.4pt 'Roboto'; color:#6B6E73; text-align:left; padding-bottom:2.4mm; border-bottom:1pt solid var(--struct); }
td { padding:3.2mm 0; border-bottom:.6pt solid #E6E7E8; }
.num { text-align:right; font-variant-numeric:tabular-nums; }
.total { border-top:1pt solid var(--struct); font:700 12pt 'Poppins'; color:var(--struct); }
.pattern { position:absolute; right:-20mm; bottom:-32mm; width:90mm; transform:rotate(-90deg); opacity:.4; }
.pageno { position:absolute; right:27mm; bottom:9mm; font:700 9pt 'Roboto'; color:#000; }   /* "1 / 1" */
```

---

*KUSOYA Invoice Prompt v1.0 (October 2026), based on the KUSOYA Limited Brand Identity Guidelines and the approved simple KUSOYA invoice. Owner: Brand Management, KUSOYA Limited.*

---

## Credits

**Louange Kambale Tuvere**\
UI/UX and Brand Lead – KUSOYA Limited\
louange.tuvere@kusoya.com
