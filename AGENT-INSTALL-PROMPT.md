# Copy-paste prompts

## 1. For a coding agent (Claude Code, Codex, Cursor, Gemini CLI): installs automatically

```
Install the "dr-opinion-growth-studio" skill from https://github.com/liveashish/dr-opinion-growth-studio.

If you are Claude Code, run:
  claude plugin marketplace add liveashish/dr-opinion-growth-studio
  claude plugin install dr-opinion-growth-studio@dr-opinion-marketplace
Otherwise: clone the repo to a temporary folder and copy
plugins/dr-opinion-growth-studio/skills/dr-opinion-growth-studio
into your skills directory (Claude Code personal skills: ~/.claude/skills/).

Then verify:
1. Run python3 <skill folder>/scripts/check_env.py and show me the output. It must print READY.
2. Run bash tools/test.sh from the cloned repo and confirm it ends with "ALL OK".
3. List what the skill does in 5 short bullets.
If anything fails, show me the exact error and the fix you suggest. Do not change the skill's files.
```

## 2. For Claude.ai (after uploading the zip): first-run setup

Claude.ai cannot install a skill by itself; upload `dist/dr-opinion-growth-studio.zip` first (INSTALL.md, section A). Then paste this in the "Dr. Opinion Studio" Project:

```
Use the Dr. Opinion Growth Studio skill.
1. Run the environment check and tell me if it is READY.
2. Check which connectors I have: Google Drive, Metricool, DataForSEO, Canva. For any missing one, tell me in one line what it is for and how to add it.
3. Set up the Google Drive folders and starter files.
4. Tell me the next step in one short sentence.
Go one step at a time and keep your messages short.
```

## 3. For Claude.ai: monthly run (Amar)

```
Use the Dr. Opinion Growth Studio skill. Prepare <Doctor name>'s content for <Month Year>.
```

## 4. For Claude.ai: onboard a new doctor (Amar, with the biodata attached)

```
Use the Dr. Opinion Growth Studio skill. Onboard this doctor from the attached biodata and prepare their first month.
```
