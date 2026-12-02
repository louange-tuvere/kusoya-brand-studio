# Installing the KUSOYA Brand Studio skill — instructions for the AI

If a user asks you (the AI assistant) to install or set up this skill, follow the section that matches your environment. Do every step yourself where you can, then confirm with the self-test at the end. When a step needs the user (an upload in a settings page, a private-repo login), tell them exactly what to click or run.

Repository: `https://github.com/<org>/kusoya-brand-studio` (the user gives the real URL; the repository is private, so cloning needs their GitHub access).

## A. Claude Code (terminal, desktop or web sessions with a shell)
1. **Choose where it goes:**
   - for this user, in every project: `~/.claude/skills/kusoya-brand-studio`;
   - for one project only: `<project>/.claude/skills/kusoya-brand-studio`.
2. **Get the files:**
   ```bash
   git clone https://github.com/<org>/kusoya-brand-studio.git ~/.claude/skills/kusoya-brand-studio
   # private repo without git credentials: gh repo clone <org>/kusoya-brand-studio ~/.claude/skills/kusoya-brand-studio
   # or, from a ZIP the user attached:  unzip kusoya-brand-studio.zip -d ~/.claude/skills/
   ```
   The folder must contain `SKILL.md` at its top level (`~/.claude/skills/kusoya-brand-studio/SKILL.md`). If the ZIP adds an extra parent folder (e.g. `kusoya-brand-studio-main/`), rename it to `kusoya-brand-studio`.
3. **Install the build tools:**
   ```bash
   bash ~/.claude/skills/kusoya-brand-studio/scripts/setup.sh
   ```
   This installs:
   - Python packages: playwright, python-pptx, cairosvg, pillow, pypdf, lxml;
   - Playwright's Chromium, if it is missing;
   - the bundled Poppins and Roboto fonts.

   Also install these system tools if they are missing (`setup.sh` tells you):
   - `poppler-utils`, for page previews;
   - LibreOffice, to check PPTX and DOCX files.
4. Start a new session, or reload skills, so the skill appears in the list. It is picked up automatically when the user mentions KUSOYA work.

## B. Claude apps (claude.ai web, desktop, mobile)
The user installs it; you cannot upload it for them.
1. Download the repository as a ZIP. On GitHub: **Code → Download ZIP**, or use the release ZIP.
2. Make sure the ZIP's top folder holds `SKILL.md`, not a nested copy.
3. In Claude: **Settings → Capabilities → Skills → Upload skill**, then choose the ZIP and switch it on. For a whole organisation, an admin adds it in the organisation settings.
4. Code execution / file creation must be on, because the skill renders PDFs and PowerPoints with code.
5. The first time the skill runs in a new sandbox, run `bash scripts/setup.sh` from the skill folder before building. Installing packages may need network access to PyPI; if it is blocked, tell the user.

If the upload is refused for size, offer a lighter build: remove `previews/brand-guidelines/` and downscale `assets/images/` to 1600 px.

## C. Any other AI or agent (no skills system)
Clone or unzip the repository into the working folder, then:
1. read `SKILL.md`;
2. follow it step by step: run `scripts/setup.sh` once, and import `scripts/kusoya.py` from that folder.

## Self-test (run after installing)
```bash
cd ~/.claude/skills/kusoya-brand-studio        # or wherever the skill folder is
python3 templates/starter_slides.py /tmp/kusoya_test_deck.pdf group
python3 templates/starter_a4.py /tmp/kusoya_test_a4.pdf support-services
```
Both commands print a PDF path and a `_preview.png`. Open the previews and check:
- the KUSOYA logo is visible;
- titles are in Poppins with the orange-dash underline;
- the A4 pages are green and white.

If fonts look like Arial, Chromium did not load them: check that `assets/fonts` exists and that paths have no `~` (the kit resolves absolute paths itself).

## Updating
```bash
cd ~/.claude/skills/kusoya-brand-studio && git pull
```
In the Claude apps, upload the new ZIP to replace the old skill.
