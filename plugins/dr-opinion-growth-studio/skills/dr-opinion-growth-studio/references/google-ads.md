# Google Ads (drafted by Claude, launched by Amar inside Metricool)

Metricool can create Google Ads Search and Display campaigns (Ads > Create campaign) and pause, reactivate or remove them; the Metricool connector itself only reads analytics. So Claude writes the full campaign sheet, and Amar copies it into Metricool.

## Campaign sheet to produce (save as `<month>/google-ads-draft.md`)
1. **Goal**: calls and booking clicks for second opinions / consultations.
2. **Type**: Search (start here). Display only later for awareness.
3. **Location**: radius around the doctor's practice (start 15 km around Bhubaneswar; widen for rare specialties like oncology to all Odisha). Location option: people in or regularly in the area.
4. **Budget**: as agreed with Dr. Opinion (write the daily amount = monthly / 30.4). Say plainly that small budgets give few clicks; check real cost-per-click in the first week and adjust.
5. **Ad groups**: 2 to 3, each one theme (e.g. "second opinion angioplasty", "cardiologist consultation", "chest pain doctor").
6. **Keywords per ad group** (8 to 15, phrase match "..."): service × location × modifier, from research.md. Include Odia-English mixed searches people really type (e.g. "heart doctor bhubaneswar").
7. **Negative keywords** (account level): free, job, jobs, vacancy, salary, course, college, admission, MBBS, NEET, pdf, wikipedia, meaning, notes, government scheme (unless relevant), medicine price, tablet, home remedy, video, song.
8. **Responsive search ad** per ad group: 15 headlines (max 30 characters each, count them) and 4 descriptions (max 90 characters each). Include the specialty, Bhubaneswar, "second opinion", "senior specialist", the booking action. No superlatives that cannot be proven ("best", "No.1"), no guarantees, no prices unless published.
9. **Assets**: call asset (patient phone), sitelinks (Find a specialist, How a second opinion works, Contact), location asset if GBP is linked.
10. **Landing page**: the doctor's dropinion.in page or the Dr. Opinion booking page. Check it loads and shows how to book.
11. **What Amar does in Metricool**: step-by-step clicks list, then send a screenshot back to Claude for a check.

## Google Ads policy notes
- India: prescription drugs cannot be promoted in ads or landing pages. Keep ads about consultations and second opinions, never about medicines.
- Healthcare ads are reviewed; a disapproval usually names the reason. Fix the wording and resubmit.

## Monthly ads review (in the report)
From Metricool analytics: spend, impressions, clicks, CTR, CPC, conversions (calls/bookings if tracked). Recommend: pause keywords with spend and no clicks after 2 weeks, add new negatives from the search terms, move budget to the best ad group.
