# The monthly content system

Structure ideas adapted from social-media-skills/skills (content-calendar, batch-content-plan, seasonal-and-moment-marketing; MIT) and coreyhaines31/marketingskills (social; MIT).

## Cadence per doctor per month (sized to what a busy doctor will approve)
| Channel | Count | Language (decided) |
|---|---|---|
| Google Business Profile posts | 4 (one a week) | English, plus one short Odia line |
| Instagram + Facebook posts (same post, both) | 8 (two a week) | Odia first, English caption below |
| Reels / Shorts (same video, IG + YouTube + FB) | 2 | Odia on-screen text, English subtitles line |
Total: 14 pieces. Reserve 2 of the 8 social slots (about 25%) as "reactive": filled in the month for news, weather alerts, outbreaks. Mark them REACTIVE in the calendar.

## Pillars (pick 3 to 4 per doctor; signature pillar gets the most slots)
1. **Know your symptoms**: when a symptom needs a doctor, red flags, what is usually harmless.
2. **Before you decide**: understanding a planned test or procedure, questions to ask, when a second opinion helps. (Signature pillar for Dr. Opinion.)
3. **Myths and facts**: common local beliefs, corrected kindly.
4. **Living with it**: daily care, diet, recovery, prevention.
5. **Season and occasion**: Odisha weather and festivals, health days (see odisha-health-calendar.md).

## Weekly skeleton (fill-in-the-blanks, not invent-from-scratch)
| Week | GBP | Social 1 | Social 2 | Reel |
|---|---|---|---|---|
| 1 | Before you decide | Know your symptoms (tip) | Myths and facts | Reel 1 (symptoms or decision) |
| 2 | Know your symptoms | Patients ask (question) | REACTIVE / season | |
| 3 | Season and occasion | Before you decide (question) | Living with it (tip) | Reel 2 (myth or living with it) |
| 4 | Living with it | Myths and facts | REACTIVE / doctor's choice | |
Spread posting days: GBP Monday or Tuesday, social Tuesday/Thursday/Saturday, reels Wednesday or Sunday evening. Replace with Metricool's best-time data once a doctor has 2 months of history (getBestTimeToPostByNetwork).

## One named series per doctor
A recurring slot people recognise, e.g. "Second Opinion Saturday" (one common decision explained) or "ଡାକ୍ତରଙ୍କ ପରାମର୍ଶ" (doctor's advice). Keep it in the same weekly slot.

## Repurposing: one topic, several pieces
Top topic of the month becomes: reel (5 slides) → carousel-style post from the same slides → GBP post (shorter, English) → caption Q&A. This keeps quality high and work low.

## Template choice (scripts/render_post.py)
| Content | Template | Size |
|---|---|---|
| Symptoms / tips / living with it | tip | portrait (IG/FB), gbp (GBP) |
| Patient question | question | portrait / gbp |
| Myth vs fact | myth_fact | square or portrait |
| Health day / season | awareness (with date_label) | portrait / gbp |
| Reel slides | cover → point (x3 or x4) → cta | reel |
| Second opinion invitation | cta | portrait |
Text limits that look good: headline up to about 12 words, bullets 3 to 4 of up to 9 words each, answer up to 35 words. The renderer shrinks text to fit but long text looks crowded; cut words instead.

## Monthly calendar file
Build with scripts/build_calendar.py (sheets: Calendar, Topic research, How to use). Every row: date, channel, language, pillar, format, topic, keyword or patient question, hook, both captions, asset file, Odia flags.
