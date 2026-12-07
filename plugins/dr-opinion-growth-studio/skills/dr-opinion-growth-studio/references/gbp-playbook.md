# Google Business Profile, reviews and listings (for doctors in India)

Adapted from garrettjsmith/localseoskills (gbp-optimization, gbp-posts, review-management, local-citations; MIT) and AgriciDaniel/claude-seo (seo-local; MIT), corrected for India and current GBP features.

## Current GBP features (check every quarter, Google changes things)
- GBP chat/messaging was turned off on 31 Jul 2024. Do not plan anything around messaging.
- In Dec 2025 Google stopped showing GBP Q&A in Maps in favour of an AI "Ask" feature. Do not plan Q&A seeding. Put common questions into posts and the description instead.
- Posts (Update, Event, Offer), photos, reviews and replies, services, attributes, booking/appointment link still work.

## One-time setup checklist per doctor (onboarding)
1. Decide the listing type: an individual practitioner listing for the doctor at their practice location, or the clinic listing. Never create a duplicate if one exists; claim it instead.
2. Name: exactly the doctor's real name (e.g. "Dr. Ananya Mishra"). No keywords in the name; Google suspends for that.
3. Primary category: the most specific one (e.g. Cardiologist, Oncologist, Orthopedic surgeon, Dermatologist, Psychiatrist). Add 1 to 3 secondary categories only if true.
4. Address, phone, hours: same everywhere (see NAP below). Use a number that is answered.
5. Appointment link: the Dr. Opinion booking page for that doctor.
6. Description (750 characters): who the doctor is, conditions treated, hospital, languages, Bhubaneswar, that second opinions are available through Dr. Opinion. Facts from profile.md only.
7. Services: list main consultations and procedures in plain words.
8. Photos: professional headshot, clinic exterior and interior, team (with permission). Real photos only.
9. Then start weekly posts.
Write this as a checklist document for Amar with the exact text ready to paste.

## Weekly GBP posts
See writing-rules.md. Every post has an image (gbp size), one CTA, the specialty and city mentioned once.

## Review replies (Amar replies inside Metricool's inbox)
- Reply to every review within 2 days; negative ones within the same day.
- **Never confirm or deny that the reviewer is a patient and never mention any medical detail**, even if the reviewer did. This protects patient privacy.
- Positive: thank them, mention the kind of care in general terms, keep it short, vary wording.
  Example: "Thank you for your kind words. We are glad the consultation was helpful. Wishing you good health."
- Negative: thank, acknowledge, apologise for the experience, take it offline with a contact, never argue.
  Example: "Thank you for sharing this. We are sorry your experience fell short. Please call us at <number> so we can understand and help."
- Do not offer anything in exchange for reviews. Ask every patient the same way (not only happy ones), with the doctor's Google review link.

## NAP consistency and Indian directories
NAP = Name, Address, Phone. It must be identical (same spelling, same number) everywhere.
Priority order for listings:
1. Google Business Profile
2. Practo
3. Justdial
4. Lybrate
5. Sulekha
6. Facebook page
7. Apple Business Connect (Apple Maps)
8. Bing Places (powers some AI assistants)
9. Hospital website doctor page and dropinion.in profile
Audit steps (adapted from local-citations): search "<doctor name> <city>" and "<doctor name> <phone>"; list every listing with URL and current NAP; mark correct/wrong/duplicate; fix wrong ones on the highest-traffic sites first; merge or report duplicates. Give Amar a table: site, link, what is wrong, exact correct text.

## Website schema (for later, when doctor pages are updated)
Physician schema for each doctor with medicalSpecialty, address, telephone, url, image, and sameAs links to Practo/GBP. MedicalClinic for the clinic. Hand this to the developer.
