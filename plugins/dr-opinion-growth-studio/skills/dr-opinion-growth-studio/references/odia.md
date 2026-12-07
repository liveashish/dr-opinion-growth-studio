# Odia language: write, self-check, flag

Claude's Odia is usable but not perfect, especially for medical words. The process below catches meaning errors and broken rendering. It cannot fully catch Odia that is correct but sounds unnatural, so the team's native reader checks flagged lines.

## 1. Write English first, then Odia
Write and finalise the English version. Then write the Odia from it (adapt, do not translate word by word). Keep sentences short; Odia readers on phones prefer short lines.

## 2. Use the glossary
- Read `_shared/odia-glossary.csv` before writing. Glossary terms are mandatory.
- Medical term not in the glossary: prefer the common spoken word if one clearly exists (ଛାତି ଯନ୍ତ୍ରଣା for chest pain). For technical terms (angioplasty, MRI, biopsy) transliterate into Odia script and add the English in brackets on first use: ଆଞ୍ଜିଓପ୍ଲାଷ୍ଟି (Angioplasty). Add every new term to the flags column.
- Brand and names stay in English letters: Dr. Opinion, dropinion.in, doctor names unless the doctor gives an Odia spelling.

## 3. Back-translate and compare
For every Odia block: translate it back into English without looking at the original, then compare with the English master. Any change in meaning (missing warning, changed number, different body part, stronger claim) → fix the Odia and re-check. Record "back-translation OK" or the issue in the flags column.

## 4. Self-check list (each Odia block)
- Script: only Odia letters plus English brand words, digits, punctuation. No mixed-up Bengali or Devanagari letters (they look similar: check for characters outside U+0B00 to U+0B7F that are not Latin, digits or punctuation).
- Numbers: use English digits (0-9) in captions for clarity; Odia digits only in designed images if the team prefers. Be consistent within one post.
- Full stop: Odia danda ( । ) at sentence end in Odia text.
- Honorific, respectful form for the reader: ଆପଣ, -ନ୍ତୁ endings (କରନ୍ତୁ, ଦେଖାନ୍ତୁ).
- No literal English idioms.

## 5. Rendering check (automatic)
scripts/render_post.py refuses to render if Odia shaping is off or a character cannot be drawn, and lists the problem. Never work around it by switching to the basic layout: that produces broken conjuncts (ଦ୍ୱି shows as ଦ୍ ୱି).

## 6. Flags
Put anything uncertain in the calendar "Odia check flags" column and the approval-pack flags, in plain words: "Check Odia word for jaw (ଜହ୍ନ)". The reviewer then checks only those lines.

## 7. Learning loop
When the team or doctor corrects Odia, add the corrected term to odia-glossary.csv (english, odia, context, approved_by, date) and any general rule to _shared/lessons.md. Read both every month.
