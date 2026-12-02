# Printed forms and tracking documents

Forms that people print and fill in by hand: waste tracking or consignment notes, checklists, registers, inspection sheets, and service logs. **Job cards** have their own reference (`job-card.md`), and **receipts, delivery notes and acknowledgements** have theirs too.

Preview: `previews/forms/waste-tracking-A5.jpg`. Word template: `templates/KUSOYA_Waste-Tracking-Document_A5.docx`.

## 1. Intake
1. **The source form:** a photo, scan or an old version. Keep every section, field, letter, number and the wording, in the same order. You may fix typos and must list them.
2. **Paper size:** A5 or A4, portrait or landscape. Printed single- or double-sided? Several copies per sheet (e.g. 4 job cards per A4)?
3. **Issuer:** KUSOYA Limited, or a subsidiary, e.g. Support Services for waste.
4. **Output:** PDF for printing plus a Word version for small edits. Make both and keep them in parity.

## 2. Design (the approved form look)
- **Header:**
  - The KUSOYA logo (or the subsidiary lockup) on the left.
  - The contact block on the right: P.O. Box 13350-00100 · 2129 Office Suites, Westlands, Nairobi · +254 757 739 603 · info@kusoya.com · www.kusoya.com.
  - **Let the header breathe:** generous space below it before the title.
  - Don't repeat the subsidiary name or a service line in the header when the lockup already says it.
- **Title** (e.g. "Tracking document") in Poppins Bold, with the signature underline. The **Serial No.** sits **outside** any card, on the right of the title row.
- **Sections:** lettered A, B, C… The letter and section name go in a left label column (Poppins SemiBold, the accent colour on the letter); the fields go on the right.
- **Fields:**
  - Writing lines in light gray (#C9CBCE), with enough height for handwriting: ≥ 8 mm on A4, ≥ 7 mm on A5.
  - Tick boxes are 3.5–4 mm squares with a 1 pt outline.
  - In declaration text, put inline blanks for time, date, names and registration numbers.
- **Remarks card** before the signature block when the form has free comments.
- **Signature block:** Signed · Name · Position · Date · On behalf of, with ruled lines.
- **Colours:** KUSOYA Blue and Orange for formal forms; a subsidiary form adds its colour lightly (the section letters and the underline dash). Print-friendly: no large solid fills, white background.
- **Remove what the user asks to drop**, e.g. an external authority's logo or name such as NEMA on an internal copy, technician ratings, or an "office use" box.
- Footer: a small form code if given (e.g. KSY-FRM-JC-001), and the page number when the form runs to more than one page.

## 3. Word version: known pitfalls
- **Blank lines:** use underscores or tab leaders with a bottom border. Never underlined spaces, which Word drops.
- **Page overflow:** Word renders larger than Chromium. Reduce the margins and line heights, then convert to PDF with LibreOffice and check that it fits on one page.
- **Headers and footers:** use PNG layers (logo and contacts) in the Word header and footer so the layout holds, or start from `templates/KUSOYA_Letterhead_Template.docx`.
- Check the .docx by converting it (`soffice --headless --convert-to pdf`) and looking at every page.

## 4. Checklist
- Every field and section from the source is present, in order.
- The handwriting space is enough, and nothing is cramped against the header.
- Serial number, title and header have room to breathe.
- The PDF and Word versions match.
- A test print at 100% scale fits the paper (no auto-shrink).
