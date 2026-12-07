# Dr. Opinion Growth Studio

A Claude skill that runs monthly marketing for doctors listed on [Dr. Opinion](https://dropinion.in) (Bhubaneswar, Odisha): topic research, content calendar, Google Business Profile posts, Instagram/Facebook posts, reels, English and Odia captions with self-checks, a WhatsApp approval pack, Metricool scheduling, review replies, Google Ads drafts and monthly reports.

Built for a non-technical operator working in Claude.ai, with Google Drive as memory.

## Install

| Where | How | Time |
|---|---|---|
| **Claude.ai (web / desktop app)** | Upload `dist/dr-opinion-growth-studio.zip` in Customize > Skills | 2 min |
| **Claude Code** | `claude plugin marketplace add liveashish/dr-opinion-growth-studio` then `claude plugin install dr-opinion-growth-studio@dr-opinion-marketplace` | 1 min |
| **Any agent** | Paste the prompt from [AGENT-INSTALL-PROMPT.md](AGENT-INSTALL-PROMPT.md) | 1 min |

Full steps, connector setup and troubleshooting: [INSTALL.md](INSTALL.md).

## What is inside

```
.claude-plugin/marketplace.json        Claude Code marketplace (one plugin)
plugins/dr-opinion-growth-studio/
  .claude-plugin/plugin.json
  skills/dr-opinion-growth-studio/
    SKILL.md                           workflows: setup, onboard doctor, monthly run, schedule, reviews, report, ads
    references/                        research, content system, writing rules, Odia checks, GBP, ads, Metricool, Drive layout
    scripts/                           render_post.py, make_reel.py, build_calendar.py, build_approval_pack.py, check_env.py
    assets/                            brand.json, Noto Sans Oriya + Noto Sans fonts (OFL)
dist/dr-opinion-growth-studio.zip      upload file for Claude.ai
tools/build.sh                         rebuild the zip after editing the skill
tools/test.sh                          smoke test all scripts
tests/specs/                           sample inputs (fictional doctor)
```

## Tool stack it expects
Google Drive (memory), DataForSEO (patient questions and search demand), Metricool Starter (posting to GBP / Instagram / Facebook / YouTube, analytics, Google Ads), Canva Pro (optional). See INSTALL.md.

## Develop
1. Edit files under `plugins/dr-opinion-growth-studio/skills/dr-opinion-growth-studio/`.
2. `bash tools/test.sh` (needs Python 3 with Pillow + Raqm, ffmpeg; the script installs missing Python packages).
3. `bash tools/build.sh` to refresh the Claude.ai zip.
4. Bump `version` in `plugins/dr-opinion-growth-studio/.claude-plugin/plugin.json`, note it in CHANGELOG.md, commit.

## Credits
Adapted from MIT-licensed skills (garrettjsmith/localseoskills, coreyhaines31/marketingskills, social-media-skills/skills, AgriciDaniel/claude-seo) and Google Noto fonts (OFL). Details in the skill's `NOTICE.md`.
