# Examples — build scripts behind approved designs (generic ones only)

Reference code from the sessions that produced the approved designs in `previews/`. Client-specific and people-specific scripts were removed on purpose.
They point to old absolute paths (`/home/claude/kusoya/...`): reuse their layout, measurements and CSS, but take paths and helpers from `scripts/kusoya.py` and facts from `references/`.

| File | Produced | Preview |
|---|---|---|
| `slides-4-styles-tech-overview.py` | One Kusoya Tech deck in presentation styles 1–4 (subsidiary colour rule) | `previews/presentation/style-1..4-*.jpg` |
| `slides-subsidiary-test-decks.py` | 5-slide subsidiary decks (neutrals + subsidiary colour) | — |
| `pptx-render-backgrounds.py` | Pre-rendering a photo + smooth gradient (or pattern) background to an image for an editable PPTX | — |
| `letterhead-options-base.py` (shared CSS/colours), `letterhead-final.py` | Letterhead options and the final letterhead + Word header/footer layers | `previews/letter/` |
| `invoice-design.py`, `invoice-simple.py`, `receipt-simple.py`, `acknowledgement.py` | Stationery on the letterhead base (PDF + Word layers) | `previews/invoice`, `receipt`, `acknowledgement` |
| `job-card-general.py`, `job-card-sanitary-bin.py` | Printed job cards (A4 two-page, one-page, 4-per-A4) | `previews/job-card/` |
| `word-html-to-blocks.py` | Converting an HTML body into blocks for a docx-js Word builder | — |

For new work start from `templates/starter_slides.py` (16:9 decks) and `templates/starter_a4.py` (A4 documents), which already use the kit.
