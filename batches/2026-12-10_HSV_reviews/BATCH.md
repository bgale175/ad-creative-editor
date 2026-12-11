# Batch 2026-12-10_HSV_reviews

Market: HSV | Offer: reviews | Started: 2026-12-10

Update this file at every gate so any future session can resume exactly here.

Diagnosis (Gate 1, one or two sentences: why the current ads win or lose and what this batch fixes):
Launch batch for the Google review offer; no review ads have run yet, so there is no data. Strategy, research and scripts were done in the AuburnSEO-LLC repo (see brief/00_campaign_brief.md); this batch edits the footage filmed 2026-12-10.

**CURRENT (2026-12-11, after the third review): Ad 1 `AL_reviews_97_dontwanttohear_warning_26s_9x16_v9`, Ad 2 `AL_reviews_97_goodwork_myth_30s_9x16_v3`, Ad 3 `AL_reviews_97_neverleave_qualifier_31s_9x16_v3`, Ad 4 `AL_reviews_97_tierlist_ranking_53s_9x16_v2`, Ad 5 `AL_reviews_97_money_promise_36s_9x16_v3`, landing page `AL_reviews_97_landingpage_howitworks_117s_16x9_v2` (EDLs in work/edl/, exports in exports/, phone previews in work/probe/v7/). Waiting on Bruce's notes on these, then: the 4:5 phone cut of the landing page video, the copy package (Stage 7, refund conditions in the primary text), final QA and delivery. Older history follows.**

**Ad 1 hero v7 APPROVED (Bruce, 2026-12-10). Resume here: after Bruce's review notes (hooks that pop, no "Details on the page", nothing flashes by, 15% tighter framing) the current versions are Ad 1 v8, Ad 2 v2, Ad 3 v2, Ad 5 v2 (exports/AL_reviews_97_*_v8.mp4 and *_v2.mp4, previews in work/probe/v5/), sent for review. Next: the landing page video (built on Fable; 16:9 main cut, 20 s framing tests first, 4:5 phone cut, "AUBURN SEO" watermark bottom corner, calm song). Ad 4 tier list on hold (Bruce adds audio and a screen recording).** Ad 1: (exports/AL_reviews_97_dontwanttohear_warning_26s_9x16_v7.mp4, EDL work/edl/AL_reviews_97_dontwanttohear_warning_26s_9x16_v7.yaml; phone preview work/probe/v5/Ad1_v7_preview.mp4). Default combo is now Alabama (brief, LEARNINGS). Read brief/00_campaign_brief.md, brief/scripts/, brief/09_shotlist.md, work/selects.md and LEARNINGS.md first. Later the same day: captions sat on his chin at the new zoom, so all four ads were re-rendered through the new framing guard (head about 5% higher). Landing page video: Bruce picked the side layout; full cut is work/edl/AL_reviews_97_landingpage_howitworks_117s_16x9_v1.yaml (16:9), a 4:5 phone version comes after his notes.**

| Stage | Output | Gate | Status |
|---|---|---|---|
| 1 Research | done in AuburnSEO-LLC (marketing/training) | GATE 1 | done elsewhere |
| 2 ICP + angles | done in AuburnSEO-LLC | GATE 2 | done elsewhere |
| 3 Offer + message | brief/00_campaign_brief.md | GATE 3 | done elsewhere |
| 4 Hooks + scripts | brief/scripts/*.txt, brief/09_shotlist.md | GATE 4 | approved by Bruce, filmed 2026-12-10 |
| 5 Ingest + rough cut | work/inventory.csv, work/selects.md, work/cuts/ | GATE 5 | done for Ad 1 (6 raws copied and checked, all transcribed); other ads not cut |
| 6 Full edit | all five ads and the landing page video in exports/ | GATE 6 | Ad 1 v7 approved; current versions (line above) sent 2026-12-11, waiting for notes |
| 7 Copy package | exports/*_copy.md | (with gate 8) | not started |
| 8 QA + delivery | qa/REPORT.md | GATE 7 | not started |
| 9 Launch plan | brief/10_launch.md | none | not started |

## Notes from Bruce at each gate

- 2026-12-10, Ad 1 v1/v2: text was over his head; captions below the chin or above the head. No end screen: end right after the spoken CTA (the platform has its own button). Fewer words on cards ("We reply to every review for you" is too long). All first-review ads target Alabama contractors, no city names. Applied in v2/v3; rules in LEARNINGS.md.
- 2026-12-10, Ad 1 v3/v4: cut the walk-in and throat clear at the start; still camera (no zoom-ins); add tasteful sound effects and a very quiet music bed; more polished graphics like his 3 reference reels (Instagram), few words; captions a little lower; nothing may cover any part of his head; no cursive fonts; no Higgsfield needed if the look can be built here. Applied in v4/v5.
- 2026-12-10, Ad 1 v5: too many pops, the $97 sound annoying; fewer sounds, some computer clicks; music slightly louder. Applied in v6 (5 sounds, music 20 LU under).
- 2026-12-10, Ad 1 v6: opening captions higher and flowing oddly, rest fine; music still inaudible, try 10 LU under. Applied in v7.
- 2026-12-10, Ad 1 v7: approved ("Wow, version 7 looks really good"). Do the rest; hold the tier list (he adds audio and a screen recording of making the tier list); each ad genuinely different (own song, own graphic styles), logos welcome; post a preview of each ad as it is done; stop before the last ad so he can switch the model to Fable.
- 2026-12-11, third review ("Do one more review of all the ads... go crazy"): no notes on a specific ad except the tier list: "there's no pause or ai lady that says google reviews as I look to the side... find clip of me doing the full think where I look to the side while she says Google reviews and I then say also say 'Google reviews' after her and then explain". The take was there (IMG_6980 324.40 to 335.52); an earlier trim had cut the pause and her line. Restored in Ad 4 `53s_v2`.

## Session log

What was tried on each render pass, so later sessions do not repeat dead ends (Mr. Paid Social, V17).

| Date | Ad | Tried | Result | Keep or avoid |
|---|---|---|---|---|
| 2026-12-10 | Ad 1 v1 | split layout with compare and list cards on the stage | stage cards were placed by their TOP edge at 31%, so tall cards hung into the speaker band under the captions | fixed in the engine (`_center`, stage centre 35%); split dropped for this look anyway |
| 2026-12-10 | Ad 1 v1 | trusted transcript word starts for cut points | "The" and "After" were stamped 0.5 s before the voice, leaving lulls | check silencedetect at each in-point before rendering |
| 2026-12-10 | Ad 1 v2 | full frame, face_y 0.43 at base_zoom 1.2, captions 3 words, top labels at size 0.04 | captions under the chin, labels clear of the hair | keep |
| 2026-12-10 | Ad 1 v3 | render hung at 100% CPU for 10+ min | unbounded `apad` after amix never ends in ffmpeg 9 with 3+ inputs (seam audio and the mix) | fixed: `apad=whole_dur=<total>`; a render takes about 2.5 min again |
| 2026-12-10 | Ad 1 | camera set-down hook takes (1-05 to 1-08) | not filmed; the 0.7 s turn after walking from the tripod stands in | ask Bruce whether to film a real set-down later |
| 2026-12-10 | Ad 1 v4 | reel plates at base_zoom 1.2 | cards covered his hair and forehead (head top at about 28%) | avoid: zoomed framing with graphics above the head |
| 2026-12-10 | Ad 1 v5 | full camera frame (base_zoom 1.0), reel plates limited to 14.5-33% with a head guard, clean captions, Mixkit SFX + Sleepy Cat bed at 22 LU under | head clear in every frame, QA 0 FAIL | keep |
| 2026-12-10 | engine | remux of the crossfaded audio used -shortest with -c:v copy | dropped the last 1-3 video frames (decode order) | fixed: no -shortest there |
| 2026-12-10 | Ad 1 v6 | 5 hand-placed sounds (2 pops, 3 clicks), reel plates silent, bed 20 LU under | QA sound and music PASS | keep |
| 2026-12-10 | Ad 1 v7 | one-line caption pages (20 chars), no sentence-crossing or flash pages, hook word timings fixed from the waveform, sentence ends added after "this" and "for you" in IMG_6976 transcript, bed 10 LU under | QA captions and music PASS | keep |
| 2026-12-10 | Ad 2 v1 | dark glass + lime, form card, Google G, typing sfx, Lo-Fi 04 | first render overlapped hook and plate 2 by 0.08 s (graphics.lead_s cues plates early); hook shortened to 1.6 s, QA 0 FAIL | keep |
| 2026-12-10 | Ad 3 v1 | brand blue numbered steps, iPhone notification, Google + ChatGPT tiles, message sfx, Lo-Fi 02 | storyboard made the head look higher (27%) than the render (32%); zone_bottom 0.25 shrank graphics too much, 0.30 fits, QA 0 FAIL | keep |
| 2026-12-10 | Ad 5 v1 | emerald on white, Google-style search bar and results list, progress stepper, replied list, Digital Clouds | QA first failed 'more calls' as a retake (scripted repeat; allow_repeats added); the jobs tile flashed (plate extended); a trimmed pause moved later plates 0.22 s; final QA 0 FAIL | keep |
| 2026-12-10 | engine | caption_phrase_breaks (opt-in) | pages no longer end on a dangling connector when the move fits; Ads 1-3 unchanged | keep |
| 2026-12-10 | Ads 1, 2, 3, 5 | Bruce's review: hooks on a card or block, pill removed, every element up 1.4 s or more (retimed by script), base_zoom 1.15 (1.10 on IMG_6979) with the hair line held, Ad 3 logo graphic held through "ChatGPT." | see QA rows per ad | keep |
| 2026-12-10 | engine | QA check "every graphic element stays up long enough" (render sidecar records last_in per plate) | fails under 1.0 s, warns under 1.3 s | keep |
| 2026-12-10 | engine | framing guard: the render measures the face in every take, moves the frame up until the lowest chin clears the caption line, and sets the floor for graphics above the hair; QA checks "captions clear of the chin" and "graphics clear of the hair" | holding only the hair line at zoom 1.15 put captions on the chin (63-65% vs captions at 60.6%); guard moved Ad 5 up 5.0% | keep; never frame by eye |
| 2026-12-10 | landing page | 20 s layout tests at 16:9: side layout (speaker panel left, stage right, dark captions on the stage) vs tight full-frame crop | Bruce picked the side layout ("this one is really good") | keep side; tight crop leaves no room for graphics |
| 2026-12-10 | engine | split: {style: side} for 16:9, caption_position: stage, caption_max_words / caption_max_chars, tighten_keep, music.under_voice_lu, watermark | caption class "stage" clashed with the plate wrapper class and hid the captions; renamed to "instage" | keep |
| 2026-12-10 | engine | lock_crop: takes from one source file share one crop (median face position); QA check "one crop per camera setup" | per-take face crops at zoom 1.15 moved the wall up to 56 px (Ad 1) and 75 px (Ad 2) of 1080 on a cut | keep; never per-take crops on a locked-off shot |
| 2026-12-10 | Ad 3 v2 | first locked-crop render: one false face reading (chin at 98%) made the guard move the frame up 45% | fixed with steady_faces (outlier filter) and a 12% cap; re-render moved 2.1%, checks pass | avoid trusting a single detection; keep the filter |
| 2026-12-10 | Ads 1, 2, 3, 5 | re-rendered with locked crop and framing guard | wall moves 0.1-0.8 px across cuts (was up to 56-75 px); chin 59.4-59.7% vs captions 60.3-60.6% (guard now samples 8 frames a second and keeps 1.6% clear, after Ad 5 came within 0.4%); graphics end above the hair in all four | keep |
| 2026-12-10 | landing page v1 | full 1:57 side-layout cut rendered; stage graphics at scale 1.04 wrapped the title and stats, set to 0.92 | 0 FAIL; WARN lulls and pacing are the intended laid-back pace | keep 0.92; wait for Bruce's notes before the 4:5 version |
| 2026-12-10 | Ad 4 v1 (tier list) | board as one 52 s reel plate over a vertical split; generated voice lines as timed sfx; first render used `backdrop: {style: light}` with a bg colour | backdrop came out white (white captions unreadable, Bruce saw it), one blank band frame at a cut, voice 3.5 dB under Bruce, true peak -0.4 dBTP | fixed: `style: plain` backdrop, band holds its first frame, voice levelled, peak re-checked after encoding; keep |
| 2026-12-10 | all videos | full review: plates and sounds against `tools/timeline.py` word times, caption pages read as a list | found "$97 bucks", "fifteen", two dropped caption words (Ad 1), pages crossing takes, 0.14 s pages, Ad 3 with four sounds, Ad 5 price 0.4 s late | fixed and re-rendered; keep the checklist lines added today |
| 2026-12-11 | engine | third review: BT.709 colour conversion and tags; frame-exact cuts (picture cut to whole frames, joined picture reset to time 0); per-clip `gain_db`; `caption_pages`; captions leave at real cuts; `band_shift`; `watermark.corner: panel-br`; render warns when a graphic is drawn under 85% size | repeated frames 11 to 0 on the tier list band, 0 on every ad; tier colours within 1 of the brand values | keep; tests added for each |
| 2026-12-11 | Ad 4 `53s_v2` | listening pause restored (clip 6 `tighten: 0, snap: 0`), `google.wav` at 22.66, held "Google reviews" card, titles no longer overlap, hook callout on a coral block | he looks to the side while she reads it, then says it | keep; never trim a reaction pause |
| 2026-12-11 | Ads 1, 2, 3, 5 | measured graphic scale per plate: cards were shrunk to 61-75% to clear his hair after the 1.15 zoom | content shortened (tighter rows, badge on the card edge, smaller tiles); every plate at 87% or more | avoid tall stacks above the head; watch the render WARNING |
| 2026-12-11 | Ads 1, 2, 5 | price plate faded out during "you don't pay" (plate ended on the cut with a 0.28 s exit) | exit fade off, plate holds to the cut | keep: a plate that ends on a cut gets `.wrap.leave { animation: none; }` |
| 2026-12-11 | Ad 2 v3 | form card with the "That's it" tick beside it (to avoid any shrink) | cramped, card off centre | avoid. A badge on the card's bottom edge covered the phone number (also avoid). Final: values left-aligned, the tick sits in the empty right side of the name row |
| 2026-12-11 | landing page v2 | music: `mixkit-443.mp3` plays 92 s, the video is 117 s, so the bed was silent from 92 s and restarted for the last 3 s | two overlapping passes of the track (second from 16 s in, 4 s crossfade at 58 s) | check track length against the video every time |
| 2026-12-11 | landing page v2 | title on frame 1, "The fix / I built a system" card, phone in on "you or someone else", review-reply card in on "Lastly,", "Is this allowed?" heading, shield instead of the Google G, bigger notes, watermark in the panel's bottom right, booking card held to the last frame, closed-eye cut-ins moved 0.09 s, 0.45 s of dead air trimmed | stage never empty on a spoken line | keep |
| 2026-12-11 | tooling | queue scripts that wait with `pgrep -f pattern`: a wrapper shell whose own command line contains the pattern matches itself and never proceeds | run the script by path, build the pattern from two strings | avoid heredocs with the pattern in the launching command |
| 2026-12-11 | engine | audio came out up to 0.1 s longer than the picture (loudnorm pads to 100 ms blocks) | `atrim` to the timeline length after loudness; all six within 0.015 s | keep; the frame-exact test now checks it |
| 2026-12-11 | engine | the new `fps` grid filter in front of the speaker-inset split deadlocked ffmpeg (0% CPU forever; the full test run hung on it) | split first, put each branch on the grid after the split | keep; never put `fps` before a split whose other branch is read later. None of this batch's ads use speaker insets |
| 2026-12-11 | Ad 5 v3 | QA FAIL: typed search bar and name bar finished 0.45 s and 0.25 s before the graphic left; price card overlapped the closing pill by 0.24 s | typing starts sooner and runs faster, name bar comes in on the cut, price ends on the cut, replied chips sooner | keep: typed text must be complete 1.3 s before its graphic leaves |
| 2026-12-11 | Ad 5 v3 | replied card and name bar faded out during his last word before the cut | exit fade off on both, they hold to the cut | keep |
| 2026-12-11 | QA | all six finals: 0 automated FAIL; full test suite 79 passed | previews in `work/probe/v7/` | done |
| 2026-12-11 | Ads 1, 3, landing page | QA WARN: last element of a graphic up 1.1 to 1.3 s | "jobs" tile, day pills and "I built a system" brought in sooner | keep |
| 2026-12-11 | Ad 4 v2 | one held frame at 17.47 s (first frame of the listening pause, he is nearly still) | left as is | not visible at speed |
| 2026-12-11 | Ad 1 v9 | QA WARN "sample jump at 14.37 s" | checked the waveform: it is a consonant inside the word before the cut, not a click | no change |
