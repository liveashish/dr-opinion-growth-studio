# Topic research: what patients are actually asking

Goal each month: 12 to 15 scored topics per doctor, each with evidence. Never pick topics from imagination alone.

## Sources (use all that are connected)
1. **DataForSEO connector** (main demand data)
   - Tool names change between versions: list the connector's tools first and use what exists. Do not assume names.
   - Location: India (country) and, where the tool supports cities, Bhubaneswar / Odisha. Look up the exact location code or name with the connector's locations tool the first time and save it in `_shared/lessons.md`.
   - Language: English first. Also try Hindi and Odia queries where the tool allows.
   - Pull: Google SERP for 5 to 8 seed queries (gives People Also Ask, related searches, local pack), autocomplete / keyword suggestions, search volume for the shortlist.
   - Cost discipline: SERP calls are cheap, volume and ideas calls cost more. Batch keywords into one volume call. Stop at about 25 calls per doctor per month and note the count in research.md.
   - Local volumes are often tiny or zero. Zero volume does not mean nobody asks; People Also Ask and autocomplete still show real questions.
2. **Web search** (patient worries, language, fears)
   - Reddit (r/india, r/Odisha, r/bhubaneswar, r/AskDocs, condition subreddits), Quora, Indian health news, government advisories (heatwave, dengue).
   - Look for repeated fears and misunderstandings: costs, "is surgery really needed", side effects, recovery time, myths.
3. **Season and calendar**: `odisha-health-calendar.md` for the month ahead.
4. **The doctor**: topics they asked for in profile.md; topics they refused are excluded.
5. **History**: skip topics used in the last 3 months (history.md) unless they performed very well.

## Seed queries (build from profile)
service × location × modifier, adapted from local-keyword-research (localseoskills, MIT):
- condition / procedure: "angioplasty", "knee replacement", "thyroid nodule"
- location: Bhubaneswar, Cuttack, Odisha
- modifiers: "second opinion", "cost", "is it necessary", "recovery", "side effects", "best age", "symptoms", "when to see a doctor"

## Scoring (weights adapted from coreyhaines31/marketingskills content-strategy, MIT)
Score 1 to 10:
- Patient need (40%): how often it appears, how worried people are
- Specialty fit (30%): squarely in this doctor's work; a second opinion helps
- Search demand (20%): PAA / autocomplete presence, volume if any
- Ease (10%): can be explained correctly in one post or reel
Score = 0.4·need + 0.3·fit + 0.2·demand + 0.1·ease. Keep the top 8 to 10 for the month.

## research.md output (save to the month folder)
For each kept topic: topic, the exact patient question(s) found, source with link, score, chosen pillar and format. Add a short "skipped and why" list. This is what makes the content defensible when the doctor asks "why this topic?".
