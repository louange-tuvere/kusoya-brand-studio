---
name: kusoya-brand-studio
description: Create or update any KUSOYA Limited branded deliverable — presentations and client decks (PDF + editable PPTX), A4 company profiles, proposals, letters, invoices, receipts, delivery notes, acknowledgements, job cards, printed forms, email signatures and social posts — for the group or any subsidiary (Kusoya Tech, Support Services, Real Estate, Academy, Advisory). Use whenever the user mentions KUSOYA/Kusoya, its subsidiaries or products (Solid J., Soli-Space, BuildWise, Tap & Go, E-Learning, SoliRoom, ESG Hub, Safeguard), or asks to redesign, rebrand or "bring to our standards" a document for KUSOYA. Bundles the logos, pattern, fonts, icons, photos, approved company facts, design specs with style options, build scripts and previews.
---

# KUSOYA Brand Studio

> **Installing or setting up this skill?** Follow `INSTALL.md` (Claude Code, Claude apps, other agents, plus a self-test). Before the first build in any new environment, run `bash scripts/setup.sh` from this folder.

Everything needed to produce on-brand KUSOYA documents is in this folder. It holds **no client list, locations, company figures or names of leaders and staff**: ask the user for those. **Never ask the user to upload logos, the pattern, fonts or icons**: they are in `assets/`. Ask only for what only the user has: their content, client details, figures, names, signatures, and photos that are not bundled.

## Step 1 — Work out what the user is making
Read the request, the attachments and any pasted email. Then pick the matching reference and read it **in full** before designing.

| The user is making… | Read | Previews |
|---|---|---|
| A deck: company profile, client or tender deck, pitch, POC or short summary, internal report, training deck, event deck; or updating a deck a colleague sent | `references/presentation.md` | `previews/presentation/` |
| A printed/PDF **company profile** (A4 brochure, "not a presentation") | `references/company-profile-a4.md` | `previews/company-profile-a4/` |
| A **proposal**, quotation narrative, tender response document | `references/proposal.md` | — (described in the reference) |
| A **letter** (recommendation, confirmation, notice) or the letterhead | `references/letter.md` | `previews/letter/` |
| An **invoice** | `references/invoice.md` | `previews/invoice/` |
| A **receipt** | `references/receipt.md` | `previews/receipt/` |
| A **delivery note** | `references/delivery-note.md` | `previews/delivery-note/` |
| An **acknowledgement of receipt** | `references/acknowledgement.md` | `previews/acknowledgement/` |
| A **job card** or service sheet | `references/job-card.md` | `previews/job-card/` |
| Another **printed form** (tracking document, checklist, register, log) | `references/forms-and-trackers.md` | `previews/forms/` |
| An **email signature**, **social post**, or **video** guidance | `references/email-signature-and-social.md` | `previews/email-signature/`, `previews/social-posts/` |

Always also read **`references/brand-core.md`**. It is the source of truth for colours, names, titles and wording, and it **overrides** anything older. When the document needs facts about KUSOYA (services, products, certifications), read **`references/company-facts.md`**. **This skill deliberately contains no client list, locations, staff figures or names of leaders**: ask the user for them (or use what they attach) and never invent them.

If the request fits none of the rows, apply `brand-core.md` with the closest reference, and say which one you adapted.

## Step 2 — Ask once, recommend a design
Before building, send **one** message with numbered questions (≤ 8), each with a suggested default. Skip anything the content already answers. If nothing essential is missing, don't ask: start building.

**If the document type has more than one design, the first question is the design choice.** List the options with one line each, mark **one as recommended** with a short reason based on the user's purpose, and attach or point to the preview images.

| Type | Options | Recommend |
|---|---|---|
| Presentation | 1 Corporate · 2 Bold · 3 Minimal · 4 Technical · 5 Bold blocks · 6 Photo bands · 7 Soft rounded | Use the rules in `presentation.md` §3.2. Short version: formal/client/tender → **Corporate**; launch/event → **Bold**; board/short update → **Minimal**; system demo → **Technical**; marketing/"more colourful" → **Photo bands** (or **Bold blocks** if they want it dark); training/HR → **Soft rounded** |
| A4 company profile | A Editorial · B Brochure · C Binder index | Technical/premium or group → **A**; service/people-led → **B**; long catalogue → **C**. Two profiles side by side → give them **different** designs |
| Proposal | 1 Classic · 2 Executive · 3 Compact | Standard bid → **Classic**; large or strategic bid → **Executive**; small quote or renewal → **Compact** |
| Invoice | Simple · Designed | **Simple** (the approved default); Designed only on request |
| Letterhead / letter | Option A (final) | No choice: use the final letterhead |

Example: "Which style? I recommend **1 Corporate** — structured and formal, which suits a bank tender. Options: 1 Corporate · 2 Bold · 3 Minimal · 4 Technical · 5 Bold blocks · 6 Photo bands · 7 Soft rounded (previews attached)."

Other questions that usually matter:
- Group or which subsidiary? This decides the colours (brand-core §2.1).
- Audience or client name, as the client spells it.
- Date shown on the cover.
- Length.
- Language.
- Output: PDF first by default; offer Word or PPTX after.
- Any photo the user should supply, such as the client's building.

If the user says "go ahead" or is away: use the recommended design and the defaults, put placeholders where something is missing, and list every assumption in the hand-off.

**Updating an existing document.** When the user forwards a file with change requests (often an email from a colleague):
- treat each request as a numbered to-do, and do all of them;
- bring the rest to the KUSOYA standard;
- fix brand drift: old names or titles, "Solid IFMS", "cleaning" for housekeeping, inactive arms, page numbers out of order;
- report each change at the end.

## Step 3 — Build
1. **Set up** once per machine: `bash scripts/setup.sh` installs Playwright Chromium, python-pptx, cairosvg, Pillow and pypdf, and installs the bundled fonts.
2. **Import the kit** in your build script:
   ```python
   import sys; sys.path.insert(0, '<this skill folder>/scripts')
   from kusoya import *                     # css_base, C, SUB, sub(), CONTACT, logo(), pattern(), image(), icon(), ease(), render_pdf(), preview()
   from kusoya_pptx import Deck            # editable PowerPoint with the same 1920×1080 coordinates
   ```
3. **Assets:** see `assets/INDEX.md` for every logo, pattern colour, photo, portrait, screen and mockup, with what each shows.
4. **Start from the real code:** `examples/README.md` lists the build script behind each approved design. Read the matching one for measurements and CSS, but take paths from the kit and facts from the references.
5. **Templates:** `templates/` holds the Word letterhead, the stationery (.docx) and the email signature (.html), ready to fill.
6. **Render and look:** run `preview(pdf)` (or convert a PPTX/DOCX with LibreOffice) and **look at every page** before delivering. Check:
   - overflow and collisions;
   - underlines;
   - connectors on diagrams;
   - chart proportions;
   - page numbers in order;
   - names spelled right;
   - smooth gradients.

## Step 4 — Deliver
- **PDF first.** Then offer the editable version (PPTX for decks, DOCX for documents), or make it straight away when asked. Keep the two in parity.
- **Files to keep:** if the user wants them on their computer, save them to their folder. Otherwise attach them.
- Name files as the user does, or `KUSOYA_<Client>_<Topic>_<YYYY-MM>.pdf`.
- **Short hand-off:**
  - what was made: pages or slides, the design used;
  - each requested change, marked done;
  - what is still needed: placeholders, the client photo, licence numbers;
  - anything you wrote or assumed that they should check.

  No long recap.

## Rules that always apply (details in brand-core.md)
- **Facts:** never invent facts, clients, figures, certifications or quotes.
- **Colours:**
  - Group: Blue #004589 + Orange #F95C38.
  - One subsidiary: neutrals + that subsidiary's colour only, except proposals and formal stationery, which keep Blue and Orange with a light subsidiary touch.
  - Tech #00A9B7 · Support Services #035135 · Real Estate #F95C38 · Academy #004589 · Advisory #743042.
  - Capital and Impact Hub are not active arms.
- **Type and underline:** Poppins for titles, Roboto for text. A signature underline (accent dash plus line) under every title.
- **Presentations:** always start with a Cover and end with "Thank you" plus the contacts. **Proposals and formal documents never end with "Thank you".**
- **Wording:**
  - "a subsidiary of KUSOYA Limited", "Backed by KUSOYA Limited".
  - People's names and titles exactly as the user gives them; the group head is "Group CEO".
  - "Solid J." (not "Solid IFMS").
  - "housekeeping" (not "cleaning") for the service line.
  - Client names exactly as the client writes them.
- **Gradients and shadows:** smooth, many-stop gradients; soft or no shadows.
- **Page numbers:** "n / N" bold black, bottom right, on documents.
