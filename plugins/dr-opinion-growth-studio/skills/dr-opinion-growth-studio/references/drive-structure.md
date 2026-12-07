# Google Drive: the system's memory

Claude forgets between chats. Drive remembers. Always read before work, always save after.

## Folder layout
```
Dr Opinion Studio/
  _brand/
    brand.json            colours, logo file name, labels (copy of assets/brand.json, edited)
    logo.png              optional
  _shared/
    doctors.csv           master list (one row per doctor)
    odia-glossary.csv     approved Odia terms (grows every month)
    lessons.md            team corrections that apply to everyone (tone, words to avoid)
  <Doctor Name>/
    profile.md            the doctor profile card (template below)
    photo.jpg             professional photo (doctor's permission)
    history.md            one line per month: topics used, what performed
    2027-01/
      calendar.xlsx
      research.md
      posts/              P01.png, P02.png, R01.mp4 ...
      approval-pack.pdf
      report.pdf          (after month end)
```

## Saving files with the Drive connector
- Text files (md, csv, json): create with textContent and disableConversionToGoogleType = true, so they stay plain files you can read and update later.
- Images, PDF, xlsx: create with base64Content and the right contentMimeType (image/png, application/pdf, application/vnd.openxmlformats-officedocument.spreadsheetml.sheet). Leave conversion on for the xlsx only if the team wants it as a Google Sheet.
- Video (mp4) is often too large for the connector. Give the file to Amar in chat and ask him to drop it into the month's posts folder.
- The connector can usually only change files it created. Create everything through the connector, never ask Amar to create these files by hand.
- To update a text file: read it, change it, write the full new content with update_file.

## doctors.csv columns
`doctor_id,name,specialty,department,hospital,city,phone_for_patients,metricool_brand,gbp_status,languages,start_month,status`

## odia-glossary.csv columns
`english,odia,context,approved_by,date`
Example row: `angioplasty,ଆଞ୍ଜିଓପ୍ଲାଷ୍ଟି,procedure name (transliterated),team,2027-01-03`

## profile.md template
```
# <Dr. Full Name>
- Specialty / department:
- Qualifications (exactly as the doctor writes them):
- Registration (council + number, as the doctor writes it):
- Years of experience:
- Hospital / clinic and address:
- Consultation: Dr. Opinion video / in person / both; fee if public
- Languages spoken:
- Conditions and procedures the doctor wants to be known for (top 5):
- Topics the doctor does NOT want to talk about:
- Tone: (e.g. warm and simple / formal and precise)
- Patient phone or WhatsApp for posts:
- Photo file: photo.jpg (permission: yes/no)
- Channels: GBP (link), Instagram, Facebook, YouTube
- Metricool brand name:
- Notes from the doctor:
```
Only fill what the biodata or the doctor actually says. Leave unknown fields blank and list them as questions. Never invent qualifications, numbers or experience.
