# Metricool (publishing and analytics)

## What the connector can do
Listed tools (check the live tool list; names can change): createScheduledPost, updateScheduledPost, getScheduledPosts, getBrandSettings, getBestTimeToPostByNetwork, getAnalyticsAvailableMetrics, getAnalyticsDataByMetrics.
- Works on every Metricool plan; plan limits still apply. Starter (5 brands) is the plan in use. Free accounts cannot schedule more than 20 posts.
- It can see folders and files from Google Drive and Canva accounts connected to Metricool. Use that to attach images: upload the image to the doctor's Drive month folder first, then reference it when scheduling.
- It does not create ad campaigns (do that in the Metricool app, see google-ads.md).

## Scheduling rules
1. Only rows marked Team review = OK and Doctor approval = Approved in the calendar.
2. Find the doctor's brand with getBrandSettings (brand name = doctor name). Never post to the wrong brand: confirm the brand name with Amar once per session.
3. One createScheduledPost per channel per post (GBP, Instagram, Facebook, YouTube), with the channel's caption and the right image size.
4. Before scheduling, show Amar a short table (date, time, channel, post ID) and get a clear "yes". Then schedule.
5. After scheduling, call getScheduledPosts to confirm they exist, then update the calendar column "Scheduled in Metricool" to Yes.
6. If attaching media fails through the connector, tell Amar exactly which file to attach in the Metricool app; schedule the text, mark the row "media to attach".
7. Reels: the mp4 must be in Drive (Amar may need to upload it). Add licensed music in the Instagram app or Metricool if desired.

## Analytics for the monthly report
- First call getAnalyticsAvailableMetrics for the brand and network to see what exists; then getAnalyticsDataByMetrics for the month.
- GBP: views on Search and Maps, website clicks, calls, direction requests, search keywords (some GBP metrics lag 5 to 6 days, so run the report after the 7th).
- Instagram/Facebook/YouTube: reach, views, saves, shares, follows, top posts.
- Google Ads: spend, impressions, clicks, CTR, CPC, conversions.
- Never estimate a missing number. Write "not available" and why.
