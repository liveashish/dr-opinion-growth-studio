# One-time setup (do this with Amar once)

Explain each step in plain words. Do one step, confirm it worked, then the next.

## 1. Claude settings (Amar's Pro account)
- Settings > Capabilities: turn ON "Code execution and file creation" (also shown as "Create and edit files"). The skill's scripts need it.
- Customize > Skills: the skill zip is uploaded here (already done if you are reading this).
- Create one Claude Project called "Dr. Opinion Studio". Do all doctor work inside it.

## 2. Connectors (Customize > Connectors)
| Connector | Why | How |
|---|---|---|
| Google Drive | Doctor memory: profiles, glossary, images, calendars, reports | Directory connector. Sign in with the Dr. Opinion Google account. |
| Metricool | Schedule posts to GBP, Instagram, Facebook, YouTube; analytics; Google Ads results | Directory connector "Metricool Social Media Management". Works on any Metricool plan; buy Starter (5 brands) for Drive/Canva integration and reports. |
| DataForSEO | Real patient questions: People Also Ask, autocomplete, search volume for India | Add custom connector with DataForSEO's MCP URL (see dataforseo.com/seo-mcp-server). Needs a DataForSEO account with balance ($50 minimum deposit, pay per request). |
| Canva | Optional one-off designs Amar wants to edit by hand | Directory connector. Canva Pro. |

Never paste passwords or API keys into the chat. Connectors sign in through their own window.

## 3. Metricool
- One Metricool **brand per doctor** (brand name = doctor name).
- In each brand connect: the doctor's Google Business Profile, Instagram, Facebook page, YouTube (whatever exists).
- Connect Google Drive inside Metricool (Starter plan or above) so it can pick images from Drive.
- Google Ads: connect the Google Ads account inside Metricool (admin access needed).

## 4. Google Drive folder
Run the "Set up Drive" step in SKILL.md. The skill creates the folders and starter files itself.
Files must be created by the Claude Drive connector, because the connector may refuse to edit files it did not create.

## 5. Check the sandbox
Run `python scripts/check_env.py`. It must say READY. If it says Odia shaping is OFF, do not make Odia images; tell Amar and the team (fallback: Odia text in Canva).
