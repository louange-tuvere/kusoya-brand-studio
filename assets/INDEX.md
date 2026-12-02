# Asset index

All paths are relative to `assets/`. Use the kit helpers: `logo()`, `pattern()`, `image()`.

## Logos (`logos/`)
Built from the approved artwork. Do **not** use the original KUSOYA-LOGO.svg (live-text wordmark, clipped icon).

| File | Use |
|---|---|
| `kusoya_horizontal_colour.png` | Main logo on white / light |
| `kusoya_horizontal_white.png` | On Blue, dark, coloured or photo backgrounds |
| `kusoya_horizontal_black.png` | One-colour / print on light |
| `kusoya_stacked_colour.png`, `kusoya_stacked_white.png` | Stacked logo (hub diagrams, square spaces) |
| `kusoya_icon_<colour|white|black|blue|orange|teal|green|burgundy>.png` | Icon alone (favicon, Thank-you slide, small spaces). `colour` = Blue + Orange |
| `kusoya_wordmark_<blue|white|black|...>.png` | Wordmark alone (pair with an icon of the same family) |
| `kusoya-<tech|support-services|real-estate|academy|advisory>_lockup_<colour|white|subsidiary-colour>.png` | Subsidiary lockups: KUSOYA logo + divider + arm name (Roboto). `subsidiary-colour` = icon in the arm colour, wordmark black |
| `kusoya-signature-logo.png`, `kusoya-signature-icon.png` | Small logos sized for email signatures |

## Pattern (`pattern/`)
`kusoya_pattern_<white|lightgray|blue|orange|black|teal|green|burgundy>.png` (transparent PNG, smooth gradients) and `kusoya_pattern_original.png`. Use at 10–60 % opacity, once per page, off an edge or corner.

## Fonts (`fonts/`)
Poppins (Regular, Medium, SemiBold, Bold TTF + web subsets incl. ExtraBold) and Roboto (variable TTF + web subsets). Open Font License. `kusoya.install_fonts()` installs them locally.

## Icons (`icons/`)
Lucide v0.454 names. A few newer names are missing (e.g. `brush-cleaning`): use `sparkles` or `spray-can` for housekeeping. Check with `ls assets/icons | grep <word>`.
Lucide outline icons (ISC licence), 1,500+ SVGs named by concept, e.g. `building-2`, `shield-check`, `wrench`, `leaf`, `recycle`, `users`, `hard-hat`, `clipboard-check`, `map-pin`, `phone`, `mail`, `globe`, `at-sign`. Use `icon(name, size, colour)`.

## Photos, screens, mockups (`images/`)
No staff portraits are bundled: ask the user for portraits of anyone featured.
Prefix tells the arm: `support_`, `realestate_`, `academy_`, `advisory_`, `tech_`, `group_`, `building_`.

| File | Shows | Size |
|---|---|---|
| `images/photos/building_office-tower-dusk.jpg` | Modern office tower at dusk, lights on (covers, back pages; group / Real Estate) | 1920×1080 |
| `images/photos/support_housekeeping.jpg` | Housekeeper in KUSOYA uniform cleaning an office (Support Services, housekeeping) | 2000×1333 |
| `images/photos/support_staff-briefing.jpg` | Supervisor briefing a team in a training room | 2000×1333 |
| `images/photos/support_pest-control.jpg` | Worker on a ladder treating a building eave (pest control and hygiene) | 1333×2000 |
| `images/photos/support_landscaping.jpg` | Gardener in blue uniform trimming a lawn edge (landscaping) | 2000×1333 |
| `images/photos/support_landscaping-gardener.jpg` | Gardener trimming a hedge (landscaping and gardening) | 2000×1129 |
| `images/photos/support_reception.jpg` | Receptionist welcoming a visitor at a front desk (reception) | 1408×768 |
| `images/photos/support_waste-bins.jpg` | Staff member carrying waste bags to collection (waste management) | 2000×1333 |
| `images/photos/support_recycling-bins.jpg` | Four colour-coded recycling bins (small, 640 px) | 640×640 |
| `images/photos/support_cleaning-team.jpg` | Support Services team group photo in blue uniforms outdoors | 2000×1002 |
| `images/photos/realestate_engineering.jpg` | Two technicians working on electrical panels (engineering) | 1408×768 |
| `images/photos/realestate_facilities-management.jpg` | Technician with a tablet checking a plant room (facilities management) | 1408×768 |
| `images/photos/realestate_fit-out.jpg` | Two technicians fitting an office glass partition (fit-out) | 1408×768 |
| `images/photos/realestate_technical-maintenance.jpg` | Technician servicing a rooftop AC unit (technical maintenance) | 2000×1333 |
| `images/photos/realestate_technical-team.jpg` | Technical team briefing in a meeting room, orange vests | 1408×768 |
| `images/photos/realestate_ac-installation.jpg` | Technician in KUSOYA vest installing an AC unit on a ladder | 2000×1333 |
| `images/photos/realestate_engineer-inspection.jpg` | Technician in hard hat filling an inspection form | 2000×1333 |
| `images/photos/realestate_partition-fit-out.jpg` | Technician installing a glass/aluminium partition (portrait) | 1333×2000 |
| `images/photos/academy_training-session.jpg` | Classroom training session with screen (Academy) | 2000×1333 |
| `images/photos/academy_graduates-group.jpg` | Group photo of Academy participants with KUSOYA banners | 2000×1392 |
| `images/photos/advisory_audit.jpg` | Engineer and technician reviewing data on a laptop (audit) | 1408×768 |
| `images/photos/advisory_audit-site.jpg` | Site audit, two men with clipboard | 2000×1333 |
| `images/photos/advisory_engineering-consultancy.jpg` | Engineering consultancy meeting over drawings | 1408×768 |
| `images/photos/group_client-meeting.jpg` | Networking at a client event (portrait) | 843×1264 |
| `images/photos/group_staff-portrait.jpg` | KUSOYA staff member in front of a banner (portrait) | 1219×2000 |
| `images/photos/tech_staff-with-tablet.jpg` | Kusoya Tech staff member holding a tablet at an event stand (portrait) | 1333×2000 |
| `images/screens/solidj_laptop-screen.png` | Solid J. dashboard screenshot, laptop size (put inside the laptop mockup) | 2400×1501 |
| `images/screens/solidj_tablet-screen.png` | Solid J. screenshot, tablet size | 1640×2360 |
| `images/screens/solidj_phone-screen.png` | Solid J. screenshot, phone size (iPhone) | 860×1864 |
| `images/screens/solidj_phone-screen-android.png` | Solid J. screenshot, phone size (Android) | 960×2080 |
| `images/mockups/laptop_mockup-solidj.png` | Laptop mockup with Solid J. on screen (screen area x188-1411, y61-827: paste any screenshot there) | 2400×2400 |
| `images/mockups/tablet_mockup-solidj.png` | Tablet mockup with Solid J. | 1749×2400 |
| `images/mockups/phone_mockup-solidj.png` | Phone mockup with Solid J. | 2000×2000 |
| `images/mockups/devices_mockup-solidj-maintenance.png` | Laptop + tablet + phone mockups, Solid J. maintenance | 2400×2400 |
| `images/mockups/phone_blank-frame.png` | Blank phone frame (put any app screen inside) | 2000×2000 |
| `images/objects/kusoya_hard-hat-white.png` | White KUSOYA hard hat, transparent background (HSE panels) | 1470×1247 |

**Not bundled:** client building photos and client logos. Ask the user for them, or use a contained logo on white / a tasteful placeholder (presentation.md §9).
