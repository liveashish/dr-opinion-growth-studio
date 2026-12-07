# Approval pack and monthly report

## Approval pack (scripts/build_approval_pack.py)
- One PDF per doctor per month: cover page with instructions in English and Odia, then one page per post (image, date, channel, both captions, yellow "please check" box for flags).
- Reels: include the cover slide image as the asset and note "video sent separately"; Amar sends the mp4 on WhatsApp too.
- Order: team review first (calendar flags resolved), then the PDF goes to the doctor.
- Amar records the reply in the calendar (Doctor approval column). Changes requested → fix only those posts, rebuild only those pages, send again.
- Save the PDF to the month folder.

## Monthly report (run after the 7th of the next month)
Structure adapted from garrettjsmith/localseoskills local-reporting (MIT), written for a busy doctor, one page if possible, no jargon:
1. **Summary** (3 lines): good or flat month, biggest win, one thing to improve.
2. **How patients found you on Google**: GBP views (Search, Maps), calls, direction requests, website clicks, month-over-month change.
3. **Social**: posts published, reach/views, saves and shares, best post (with image).
4. **Reviews**: new reviews, current rating, replies done.
5. **Ads** (if running): spend, clicks, calls, cost per click, what changed.
6. **Work done**: posts, reels, listings fixed.
7. **Next month**: top 3 actions, and anything the doctor needs to do (a photo, a short video, approve faster).
Make it as a PDF: render with a simple script using textlib (correct Odia if needed) or write it as a clean document. Save to the month folder and add one line to the doctor's history.md (topics used, best performer, key numbers).

## Honesty rules for reports
- Only numbers from Metricool or the platforms. Missing data = "not available".
- Do not claim patients or bookings came from a post unless the data shows it. Use "people called from your Google profile 18 times" not "we got you 18 patients".
