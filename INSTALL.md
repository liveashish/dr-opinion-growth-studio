# Install and set up

## A. Claude.ai (Amar's Pro account): main path

Claude.ai has no command to install a skill from GitHub; a person uploads the zip once. Updates are the same: upload the new zip.

1. **Download the zip**: open `dist/dr-opinion-growth-studio.zip` on GitHub and click "Download raw file". (Private repo: you must be signed in to GitHub with access, or ask Ashish to send the zip.)
2. **Turn on code execution**: claude.ai > Settings > Capabilities > turn ON "Code execution and file creation" (may be labelled "Create and edit files").
3. **Upload the skill**: Customize > Skills > "+" > "Create skill" > "Upload a skill" > choose the zip. It appears in the list; make sure its toggle is ON.
4. **Create a Project** called "Dr. Opinion Studio" and work inside it.
5. **Connect the tools** (Customize > Connectors). Each one opens its own sign-in window; never paste passwords or keys into chat.

| Connector | Type | Notes |
|---|---|---|
| Google Drive | Directory connector | Sign in with the Dr. Opinion Google account |
| Metricool | Directory connector ("Metricool Social Media Management") | Starter plan (5 brands). One brand per doctor. Connect Drive and Google Ads inside Metricool too |
| DataForSEO | Custom connector (URL from dataforseo.com/seo-mcp-server) | Needs a DataForSEO account with balance ($50 minimum, pay per request) |
| Canva | Directory connector | Optional, Canva Pro |

6. **First run**: in the Project, type:
   > Use the Dr. Opinion Growth Studio skill. Run the environment check, then set up the Google Drive folders.

   It must report READY and create a `Dr Opinion Studio` folder in Drive.
7. **First doctor**: upload a doctor's biodata and type:
   > Onboard this doctor and prepare their first month.

**Updating**: download the new zip, then in Customize > Skills delete the old version and upload the new one (custom skills are private to the account that uploaded them).

## B. Claude Code

```bash
claude plugin marketplace add liveashish/dr-opinion-growth-studio
claude plugin install dr-opinion-growth-studio@dr-opinion-marketplace
```
Inside a session the same works as `/plugin marketplace add ...` and `/plugin install ...`. The skill is then available as `/dr-opinion-growth-studio:dr-opinion-growth-studio`, and Claude also picks it up automatically from its description.

- Private repo: your machine's git must already have access (for example `gh auth login`), because Claude Code clones the repo.
- Update: `claude plugin marketplace update dr-opinion-marketplace`, then reinstall or restart.
- Requirements for the scripts: Python 3 with Pillow (Raqm text engine, needs the system `libfribidi`), ffmpeg (or the `imageio-ffmpeg` Python package), fonttools, openpyxl. `scripts/check_env.py` checks and installs what it can.

## C. Other agents (Cursor, Codex, Gemini CLI, etc.)
Copy `plugins/dr-opinion-growth-studio/skills/dr-opinion-growth-studio/` into the agent's skills folder (for Claude Code personal skills: `~/.claude/skills/`). Or paste the prompt in [AGENT-INSTALL-PROMPT.md](AGENT-INSTALL-PROMPT.md).

## Troubleshooting
| Problem | Fix |
|---|---|
| check_env says "Odia text shaping is OFF" | The sandbox lacks libfribidi. Make English images only, put Odia text in via Canva, tell Ashish |
| Upload in Claude.ai fails | The zip must contain the `dr-opinion-growth-studio/` folder with `SKILL.md` inside (it does if you downloaded it from `dist/`) |
| Skill does not trigger | Say "Use the Dr. Opinion Growth Studio skill" at the start, and check the toggle is ON |
| Drive says it cannot edit a file | The Drive connector can only change files it created. Let the skill create files; do not create them by hand |
| Video will not upload to Drive | Large files: download the MP4 from the chat and drop it into the month's `posts` folder |
