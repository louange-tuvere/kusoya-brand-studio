# KUSOYA Brand Studio — a Claude skill

One skill that lets Claude produce **any KUSOYA Limited branded document**, for the group or any subsidiary, with every asset included:

- presentations and client decks (PDF + editable PowerPoint), short POC summaries
- A4 company profiles
- proposals, letters, invoices, receipts, delivery notes, acknowledgements
- job cards, printed forms and tracking documents
- email signatures, social posts, video guidance

Claude works out what you are making, loads the right instructions, and **when a document type has several designs, asks you to choose one — with one recommended for your purpose** and previews to compare.

## Install
Full steps (for people **and** for the AI assistant doing it) are in **[INSTALL.md](INSTALL.md)**. In short:
- **Claude Code:** `git clone <repo-url> ~/.claude/skills/kusoya-brand-studio && bash ~/.claude/skills/kusoya-brand-studio/scripts/setup.sh`
- **Claude apps:** download the ZIP → Settings → Capabilities → Skills → Upload skill.
- Or simply tell Claude: *"Install the KUSOYA Brand Studio skill from <repo-url>"* — it will follow INSTALL.md.

Then just ask, e.g. *"Make a 10-slide KUSOYA pitch for [client]"*, *"Redesign the attached proposal to our standards"*, *"Create the Kusoya Academy company profile"*.

## What is inside
| Folder | Contents |
|---|---|
| `SKILL.md` | The router: detect the document type → ask once (design choice + recommendation) → build → check → deliver |
| `references/` | `brand-core.md` (source of truth: colours, arms, naming rules), `company-facts.md` (approved general content: services, products, certifications), one spec per document type |
| `assets/` | Logos (all variants + subsidiary lockups), pattern (8 colours), Poppins + Roboto, 1,500 Lucide icons, service photos, Solid J. screens and device mockups — indexed in `assets/INDEX.md` |
| `scripts/` | `kusoya.py` (HTML→PDF kit: fonts, colours, logos, icons, smooth gradients, renderer, previews), `kusoya_pptx.py` (editable PowerPoint kit), `setup.sh` |
| `templates/` | Starter slide deck and A4 document scripts, Word letterhead and stationery, HTML email signatures |
| `examples/` | Generic build scripts behind approved designs (reference code) |
| `previews/` | Images of every approved design and style, used to show options; brand guideline pages; social posts |

## Keeping it up to date
- Change a fact once in `references/brand-core.md` or `company-facts.md` — every document follows.
- Add a new design: put a generic build script in `examples/` (no client or staff data), a preview in `previews/<type>/`, and add it to the options table in `SKILL.md` and the type's reference.
- Replace or add photos in `assets/images/` and describe them in `assets/INDEX.md`.

## Privacy
By design the skill contains **no client names, locations, company figures, or names/portraits of leaders and staff** — Claude asks the user for these each time. Service photos of staff at work are included; keep the repository private if those should not be public.

## Licences
Brand assets © KUSOYA Limited — internal use only. Fonts: Poppins and Roboto, SIL Open Font License (`assets/fonts`). Icons: Lucide, ISC (`assets/icons/LICENSE-lucide.txt`).

---
Maintained by Brand Management, KUSOYA Limited — Louange Kambale Tuvere, UI/UX and Brand Lead.
