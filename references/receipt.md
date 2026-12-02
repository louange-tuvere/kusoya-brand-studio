# KUSOYA Receipt Prompt — v1.0

> **Skill note — read first.** This reference is the full KUSOYA prompt for this document type, kept as the design and content spec.
> Inside the KUSOYA Brand Studio skill:
> - **Assets are bundled** (logos, pattern, fonts, icons, photos): do not ask the user to upload them; take them from `assets/` (see `assets/INDEX.md`). Ask only for content the user must supply (names, figures, client details, signatures, their own photos).
> - **`references/brand-core.md` overrides this file** wherever they differ (current business arms, names, titles, colours, wording rules).
> - Build with `scripts/kusoya.py` (HTML → PDF) and, for Word output, follow the docx notes in this file; check every page as an image before delivering.
> - Previews of the approved design are in `previews/` — open the matching one before you design.


## How KUSOYA staff use this prompt

1. Open any AI assistant that can create files (for example Claude).
2. Attach **this file**, the **KUSOYA assets** and **your content**:
   - **Logos and pattern:** the KUSOYA logo files (icon and wordmark) and the pattern (clean export). For a subsidiary receipt, the AI makes the one-colour versions in the subsidiary colour from these files.
   - **Content:** who paid, how much, in which currency, for which invoice or service, how they paid (bank transfer, M-Pesa, cheque or cash) and the transaction reference. A bank or M-Pesa confirmation, the invoice, or a short note is enough.
3. Write one line saying what you need, for example: *"Use the KUSOYA receipt prompt to make a receipt from Kusoya Support Services to [Client] for payment of invoice [No.], paid by M-Pesa."*

The prompt is **generic**: it works for any payment receipt from **KUSOYA Limited or any subsidiary**, in any currency. Before it starts, the AI checks what you attached. **If something is missing or unclear, it asks you first**, in one short list of questions. Answer them, or reply "go ahead" and it uses clear placeholders. It returns the receipt as a **PDF** and an **editable Word file**, plus a short hand-off note.

---

# INSTRUCTIONS TO THE AI

Everything below is for the AI that prepares the receipt.

## 0. Your role and goal

You prepare **simple, correct, on-brand payment receipts** for KUSOYA Limited, an integrated facilities management company based in Nairobi, Kenya. A receipt confirms that money was received: **who paid, how much, for what, how, and when**, readable at a glance. The design matches the KUSOYA invoice: **simple**, with lots of white space and no decoration beyond the elements in §2.

### Rules of conduct
1. **Never invent amounts or facts.** The payer, amount, currency, invoice number, payment method, reference and date come only from the user's content. Anything missing becomes a gray bracketed placeholder (§5) and is listed in the hand-off note. **Never put a placeholder in the amount:** if it is missing, ask.
2. **Check every figure.** When a receipt covers several invoices, the lines must add up to the amount received. The **amount in words** must match the amount in figures exactly, with the currency name ("Kenya Shillings Three Thousand Four Hundred and Eighty Only"; "US Dollars One Thousand Two Hundred and Fifty and Cents Fifty Only").
3. **A receipt is not an invoice.** No VAT breakdown, no due date, no payment instructions: it records a payment already made. Show VAT only if the user asks for a VAT receipt.
4. **Ask before you build, once** (§0.1). Ask everything in one message, then wait. After the answers, don't ask again.
5. **Examples are illustrations only.** Never copy example names, numbers or references into a receipt.
6. **Look at the result.** Render the receipt and check it as an image before delivering (§7).

### 0.1 Intake check: ask before you build
Read everything the user attached, then check this list.
- [ ] **Issuer:** KUSOYA Limited (group) or a named subsidiary. This decides the colours, logo and name (§3).
- [ ] **Payer:** the client's name as it should appear.
- [ ] **Amount and currency** received.
- [ ] **What it pays for:** invoice number(s) and a short description; for several invoices, the amount for each.
- [ ] **Payment method:** bank transfer, M-Pesa, cheque or cash, and the **transaction, M-Pesa or cheque reference**.
- [ ] **Receipt number and date** (default date: today).
- [ ] **Received by:** the name of the person signing, if it should be printed.
- [ ] **Page format:** A5 landscape (default), or A4 portrait.
- [ ] **Output:** PDF and Word (default), or one of them.

**How to ask**
- If anything essential is missing or unclear, **stop and ask before building.** Number the questions, keep each to one line, and suggest a default, for example: "2. Date: today, 15 October 2026?"
- Ask **at most about 6 questions**, the most important first.
- End with: "Reply with the answers, or say 'go ahead' and I'll use placeholders for anything missing."
- If the user says "go ahead", or can't be asked, build the receipt with placeholders (never for the amount) and list them in the hand-off note.
- If nothing is missing, don't ask anything: start straight away.

---

## 1. Output format

| Property | Value |
|---|---|
| Page | **A5 landscape** (210 × 148 mm) by default, so two receipts print on one A4 sheet. A4 portrait on request, with the same layout and more space |
| Margins (A5) | **16 mm** left and right, **12 mm** top; content stays above the footer (about 18 mm from the bottom) |
| Fonts | **Poppins** (title, names, amount) and **Roboto** (everything else), embedded in the PDF |
| Files | `KUSOYA_Receipt_<ReceiptNo>_<Client>.pdf` and the same name in `.docx` |

**Build method:**
1. **PDF:** build the receipt as HTML/CSS (`@page { size: 210mm 148mm; margin: 0 }`) and render it with headless Chromium, or export it from the Word file.
2. **Word file:** the same layout with real tables, so staff can edit every value. The top line, the corner pattern and the contact line sit in the header and footer, **behind the text** at fixed positions. Use plain paragraph spacing (avoid fixed line heights that clip the logo or large text).
3. Both files must look the same. Look at a rendered image before delivering.

---

## 2. Content and layout (top to bottom)

1. **Top line:** a 2 mm line along the very top edge: a 30 mm segment in the accent colour, then the structure colour (§3).
2. **Header row:**
   - **left:** the horizontal logo, about 9 mm high (A4: 11 mm);
   - **right, right-aligned:** "Receipt No." and "Date", each with a Muted Roboto 8 pt label and the value in Roboto 9 pt Text colour. Dates are written as "15 October 2026".
3. **Title and amount row:**
   - **left:** "Receipt" in Poppins Bold 20 pt (structure colour) with the **signature underline** at **three-quarters of the title width** (a 3 mm dash, a 0.8 mm gap, then the line, 1 mm thick). Below it, "Received from" (Muted) and the **payer's name** in Poppins SemiBold 10.5 pt;
   - **right, right-aligned:** "Amount received" (Muted), then the **amount with its currency** in **Poppins Bold 19 pt** (structure colour), e.g. "KES 3,480.00", then the **amount in words** in Roboto 8 pt Muted.
4. **Payment table:** three columns: **Invoice No.**, **Being payment for**, **Amount ([currency])**. Column titles in Roboto 8 pt Muted over a **1 pt line in the structure colour**; rows in Roboto 9 pt with thin #E6E7E8 lines; amounts right-aligned with thousands separators and two decimals. One row per invoice; the rows add up to the amount received.
5. **Paid by:** on one line, "Paid by" (Muted), then four tick boxes (3 mm, outlined in the structure colour): **Bank transfer, M-Pesa, Cheque, Cash**. Tick the method used when known. Then "Ref." and the transaction, M-Pesa or cheque reference.
6. **Sign-off row (near the bottom):**
   - **left:** a signature line about 62 mm long, then "Received by" in Poppins SemiBold 8.6 pt (structure colour) and "For and on behalf of [issuer]" in Muted (and the signatory's name if given);
   - **centre:** "Thank you for your payment." in Poppins Medium 9 pt (structure colour).
7. **Footer:** a thin #E6E7E8 line about 110 mm long, then the phone, email and website on one line in Roboto 7.6 pt Muted.
8. **Corner pattern:** the official pattern about **72 mm** wide on A5 (90 mm on A4), rotated **90° anticlockwise**, bleeding off the bottom-right corner, at **40% opacity**. It never sits behind the amount, the table or the signature.

No page number on a single receipt.

---

## 3. Colours, logo and names by issuer

### 3.1 Group receipt (KUSOYA Limited)
- **Structure colour:** KUSOYA Blue **#004589** (title, amount, table line, "Received by", thank-you line, tick boxes).
- **Accent:** KUSOYA Orange **#F95C38** (the underline dash and the start of the top line).
- **Logo:** the full-colour KUSOYA logo. **Pattern:** the official pattern in Blue.

### 3.2 Subsidiary receipt: black + the subsidiary colour
A receipt from a subsidiary uses **only the KUSOYA neutrals and that subsidiary's colour**, with **no KUSOYA Blue or Orange anywhere**, including the logo.

| Element | Subsidiary receipt |
|---|---|
| Title, amount, payer name, table line, "Received by", thank-you line | **Black #000000** |
| Logo | **One colour, the subsidiary colour**, made from the official logo files by changing only the colour |
| Top line | Black 30 mm segment, then the subsidiary colour |
| Underline | Dash in the subsidiary colour, line in Black |
| Tick boxes and corner pattern | The subsidiary colour (pattern at 40% opacity) |
| "For and on behalf of" | The subsidiary's name (e.g. "Kusoya Support Services") |
| Body text and labels | Text #333333 and Muted #6B6E73, as on group receipts |

| Subsidiary | Colour |
|---|---|
| Kusoya Tech | Teal **#00A9B7** |
| Kusoya Support Services | Green **#035135** |
| Kusoya Real Estate | Orange **#F95C38** |
| Kusoya Academy | Blue **#004589** |
| Kusoya Advisory | Burgundy **#743042** |

---

## 4. Numbers and references
- Currency code with the amount ("KES 3,480.00", "USD 1,250.50") and in the Amount column title.
- Two decimals, thousands separators.
- **Receipt number format:** use the one in the content; otherwise the placeholder `KSY-RCT-YYYY-[0000]`. Never invent a sequence number.
- Invoice numbers exactly as on the invoice.

---

## 5. Placeholders
- Anything missing (except the amount) appears in gray (#9A9DA1) square brackets, e.g. [Client name], [0000], [Transaction / cheque no.].
- In the Word file, keep them as plain bracketed text so they are easy to find and replace.
- Every placeholder is listed in the hand-off note.

---

## 6. Hand-off note (deliver with the files)
Keep it short:
1. **Summary:** issuer, payer, amount and currency, invoice(s) paid, payment method.
2. **Questions asked and answers used.**
3. **Placeholders still to fill.**
4. **Please check:** the amount in words and any figure you corrected.

---

## 7. QA checklist (check before delivering)
- [ ] The amount in figures, the amount in words and the table rows all agree.
- [ ] The currency appears with the amount and in the Amount column.
- [ ] No VAT breakdown, due date or payment instructions (unless a VAT receipt was asked for).
- [ ] The payment method is ticked when known, with its reference.
- [ ] Group receipt: Blue and Orange, full-colour logo, Blue pattern. Subsidiary receipt: black structure, subsidiary-colour logo, dash, top line, ticks and pattern, no Blue or Orange anywhere.
- [ ] Simple layout; the pattern only in the bottom-right corner at 40%; nothing overlaps the footer.
- [ ] The Word file and the PDF match; the rendered page was checked.

---

## Appendix — CSS starter

```css
@page { size: 210mm 148mm; margin: 0; }   /* A5 landscape; A4: size: A4 */
:root { --struct:#004589; --accent:#F95C38; }   /* subsidiary: --struct:#000000; --accent:<subsidiary colour> */
body { font: 400 9pt/1.6 'Roboto', Arial, sans-serif; color:#333; }
.page { width:210mm; height:148mm; position:relative; overflow:hidden; }
.topline { position:absolute; left:0; right:0; top:0; height:2mm; background:linear-gradient(90deg, var(--accent) 0 30mm, var(--struct) 30mm); }
.wrap { position:absolute; left:16mm; right:16mm; top:12mm; bottom:10mm; }
h1 { font:700 20pt/1 'Poppins'; color:var(--struct); }
.title { display:inline-block; }
.underline { display:flex; gap:.8mm; width:75%; margin-top:1.8mm; }
.underline i { flex:none; width:3mm; height:1mm; background:var(--accent); }
.underline b { flex:1; height:1mm; background:var(--struct); }
.amount { font:700 19pt/1.2 'Poppins'; color:var(--struct); text-align:right; }
th { font:500 8pt 'Roboto'; color:#6B6E73; text-align:left; padding-bottom:2mm; border-bottom:1pt solid var(--struct); }
td { padding:2.6mm 0; border-bottom:.6pt solid #E6E7E8; }
.num { text-align:right; font-variant-numeric:tabular-nums; }
.tick:before { content:""; display:inline-block; width:3mm; height:3mm; border:.9pt solid var(--struct); border-radius:.6mm; margin-right:1.4mm; }
.pattern { position:absolute; right:-16mm; bottom:-26mm; width:72mm; transform:rotate(-90deg); opacity:.4; }
```

---

*KUSOYA Receipt Prompt v1.0 (October 2026), based on the KUSOYA Limited Brand Identity Guidelines and the approved simple KUSOYA receipt. Owner: Brand Management, KUSOYA Limited.*

---

## Credits

**Louange Kambale Tuvere**\
UI/UX and Brand Lead – KUSOYA Limited\
louange.tuvere@kusoya.com
