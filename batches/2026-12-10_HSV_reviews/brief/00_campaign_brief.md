# Campaign brief: Google review offer launch ads (batch 2026-12-10_HSV_reviews)

Read this first. Stages 1 to 4 (research, ICP, offer, hooks, scripts) were done in the AuburnSEO-LLC repo, not here; this file carries what the edit needs. Source of truth for the offer: AuburnSEO-LLC `docs/review-engine/00-master-plan.md`; scripts: AuburnSEO-LLC `marketing/video/scripts.md` (v2) and `filming-plan.md`; marketing rules: AuburnSEO-LLC `marketing/training/principles.md`. If that repo is open alongside, it wins over this summary.

## Footage
Filmed 2026-12-10, Audio Room, Innovation and Research Commons (Auburn University library). iPhone rear camera, 4K, 30 fps, HDR off, vertical 9:16, waist-up framing so the edit can punch in and crop to 4:5. Bruce checked video and audio on site.
- Full-take scripts: `brief/scripts/*.txt` (one spoken line per line; feed one file at a time to `tools/selects.py --script`).
- Swap takes: `brief/09_shotlist.md`.
- **Take marks:** Bruce said "no" or "nope" to reject a take (cutting in or right after the line). Unmarked takes are approved; the last approved take of a line is the default. Never "keeper". Script words "No setup fee. No contract." are lines, not marks.

## The offer (say only this)
- Done-for-you Google review requests and replies for contractors. After a job the owner or office types the customer's name and number into one form; the customer gets a text with a link to the Google review box; 2 more reminders over the week (3 texts over 7 days), stopping on tap, reply or STOP; every review gets a reply. Past customers can be entered on the same form.
- $97/month, $0 setup, month to month, cancel anytime, no charge until it's live.
- Refund promise (Terms 2.6, Section 7.10): enter 50 customers in the first 21 days (past customers count); if not one new Google review comes in by day 30, every dollar back. Ads say "And if it doesn't work, you don't pay" or the 30-day promise hook; **any refund or 30-day line gets the on-screen text "Details on the page"**.
- Destination: Learn More to https://auburnseo.com/googlereviews (landing page video, then booking a 20-minute call). Conversion event: booked call. CRM: GoHighLevel.

## Hard rules for every edit
1. **Sell the outcome, not the tool:** more reviews, more calls, more jobs, chosen over the competitor. No software on screen (no workflows, dashboards, GHL). Features only as proof of how.
2. **No low-quality-lead bait:** never make price the headline or a "cheap" graphic; keep the 15+ jobs qualifier where the script has it.
3. **Claims:** never a review count, a ranking position, "#1", "guaranteed" or a results timeframe. Approved wording: "help you rank higher on Google and ChatGPT". On-screen numbers only with their source: Ad 1 "150 reviews vs 12 reviews (example)"; Ad 3 during Three "89% expect the owner to reply (BrightLocal, 2026)"; hook H-02 "47%, BrightLocal 2026"; landing page "47% won't use a business with fewer than 20 reviews" and "74% only trust reviews from the last 3 months" (BrightLocal, 2026). Any example Google listing is labeled "example".
4. **Raw and native:** natural delivery, bold captions, no music (or very quiet on the landing page video). Polished loses to unpolished for this buyer.
5. **Safe zones:** nothing in the top 14%, bottom 35% or 6% each side of the 9:16 frame.
6. **One approved hero per ad before any variation** (LEARNINGS.md). Variations one dimension at a time, only what a test needs.

## Edit order and default combo
Default hero combo (Bruce, 2026-12-10, replaces Huntsville): **Alabama contractors**, $97, "you don't pay", 15+ jobs qualifier where the script has one. No city names on any first-review ad; Huntsville and Auburn are variants only. Ad names start with `AL_`.
1. Ad 1 hero (Bruce's proven negative hook; camera set-down open). Gate 6 with Bruce.
2. Ads 2, 3, 5 heroes, then Ad 4 once the tier board and phone inserts exist.
3. Landing page video (laid back, about 2:30; phone inserts at the form, text, review box and reply; [CUT: DUST] line in, can come out; [CUT: TESTIMONIAL] slot empty).
4. Variations after approval: location (Alabama / Auburn / none), price ($120 / $80, used only if the price changes), promise wording, terms line, qualifier, AI-name, hook bank openers.
Launch plan (AuburnSEO filming-plan.md section 3): 4 ads live at $30 to $40 a day in one campaign and one ad set, judged at 7 days or about $120 spend, whichever is later; the rest in reserve.

## Per-ad notes from the scripts
- Ad 1: open by setting the camera down, then straight to the lens; on screen "150 reviews vs 12 reviews (example)". About 35 s.
- Ad 2: phone insert of a demo text on the "type in the name" line (cutaway 2-05 until the screen recording exists). About 35 s.
- Ad 3: labels One, Two, Three on screen; the 89% stat during Three. About 40 s.
- Ad 4: split screen, Bruce on top (selfie), tier board below, each tile drops into its tier as he says it. About 55 s. Needs the tier board recording first.
- Ad 5: no "Details on the page" pill (Bruce, 2026-12-10); the refund conditions go in the primary text. About 40 s.

## Where the files live (Bruce, 2026-12-10)
- Raw footage: Google Drive, My Drive > AuburnSEO > Ads > Reviews Campaign 12-10-26 (on the Mac: `~/Library/CloudStorage/GoogleDrive-*/My Drive/AuburnSEO/Ads/Reviews Campaign 12-10-26`). Copy it into `raw/2026-12-10/` before editing; never edit from the Drive folder and never change the Drive originals. After copying, check the file count matches and every file opens with ffprobe (an upload still in progress shows up missing or short).
- Finished ads: `tools/deliver.py` copies them to `.../Reviews Campaign 12-10-26/Finished ads/<batch id>/` (config `delivery.copy_to`).
- Take library (Bruce, 2026-12-10: keep every variation and hook usable later): after transcribing, run `tools/takes.py` on the footage so every approved take (all swap takes, hooks and full takes) is its own file named by its first words, and copy that folder to `.../Reviews Campaign 12-10-26/Takes/`. Rejected ("no"/"nope") takes can be skipped. Keep `batches/2026-12-10_HSV_reviews/work/` (transcripts and edit recipes) on the Mac: it is not in git.

## Landing page video: edited differently from the ads (Bruce, 2026-12-10)
It plays on auburnseo.com/googlereviews after the click, not in a feed. Bruce wants it horizontal; it was filmed vertical (9:16, 4K, waist up). Laid back, about 2:30, no music or very quiet, slower pacing than the ads (don't tighten every pause), lighter captions, no ad safe zones (16:9 has its own lighter zone for player controls), the 60 s ad rule off.
- **Main deliverable: 16:9 (1920x1080).** The page's player is 16:9 today (`.vsl`, aspect-ratio 16/9, in AuburnSEO-LLC `site/public/googlereviews.html`).
- **Two ways to get 16:9 from vertical footage. Render a 20 s test of each (the intro and the first stat) and let Bruce pick before cutting the whole video:**
  - **A. Tight crop:** a 16:9 band around his face from the 2160 px wide frame is about 2160x1215, so a head-and-shoulders shot at full 1080p. Simple, looks like a normal VSL.
  - **B. Split layout:** the vertical speaker as a panel on the left third, the right two thirds carry the graphics: the stat cards (47% fewer than 20 reviews, 74% last 3 months, BrightLocal 2026), numbered steps (type the name, the text goes out, reminders stop on tap or reply, every review answered), the price card ($97/month, no setup fee) and the refund line with "Details below". During the phone demos (form, Text 1, review box, reply) the phone recording takes the main area in a phone frame and his face sits in a corner inset (`speaker_inset`).
  - A mix is fine too: crop A for talking stretches, layout B whenever a graphic or phone demo is on screen.
- **Also render a 4:5 phone version** from the same EDL. About 95% of visitors are on phones, where a 16:9 player is only about 220 px tall; once both exist, the page can play the 4:5 file on phones and the 16:9 on desktop (a small site change in AuburnSEO-LLC, Bruce's OK first).
- Phone demo inserts are recorded later at home; until then leave the slots marked in the EDL and cut the talking parts first. [CUT: DUST] stays in (can come out), [CUT: TESTIMONIAL] slot stays empty.
- Edit it after the ads (it is not in the launch-critical path until the ads are approved), unless Bruce asks for it first.
