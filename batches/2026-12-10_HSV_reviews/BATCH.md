# Batch 2026-12-10_HSV_reviews

Market: HSV | Offer: reviews | Started: 2026-12-10

Update this file at every gate so any future session can resume exactly here.

Diagnosis (Gate 1, one or two sentences: why the current ads win or lose and what this batch fixes):
Launch batch for the Google review offer; no review ads have run yet, so there is no data. Strategy, research and scripts were done in the AuburnSEO-LLC repo (see brief/00_campaign_brief.md); this batch edits the footage filmed 2026-12-10.

**Ad 1 hero v7 APPROVED (Bruce, 2026-12-10). Resume here: Ads 2 v1 and 3 v1 sent for review (exports/AL_reviews_97_goodwork_myth_30s_9x16_v1.mp4, exports/AL_reviews_97_neverleave_qualifier_31s_9x16_v1.mp4); Ad 5 v1 sent for review (built on Fable; exports/AL_reviews_97_money_promise_36s_9x16_v1.mp4); landing page video also to be built on Fable (Bruce); Ad 4 tier list on hold (Bruce adds audio and a screen recording); then the landing page video.** Ad 1: (exports/AL_reviews_97_dontwanttohear_warning_26s_9x16_v7.mp4, EDL work/edl/AL_reviews_97_dontwanttohear_warning_26s_9x16_v7.yaml; phone preview work/probe/v5/Ad1_v7_preview.mp4). Default combo is now Alabama (brief, LEARNINGS). Read brief/00_campaign_brief.md, brief/scripts/, brief/09_shotlist.md, work/selects.md and LEARNINGS.md first.

| Stage | Output | Gate | Status |
|---|---|---|---|
| 1 Research | done in AuburnSEO-LLC (marketing/training) | GATE 1 | done elsewhere |
| 2 ICP + angles | done in AuburnSEO-LLC | GATE 2 | done elsewhere |
| 3 Offer + message | brief/00_campaign_brief.md | GATE 3 | done elsewhere |
| 4 Hooks + scripts | brief/scripts/*.txt, brief/09_shotlist.md | GATE 4 | approved by Bruce, filmed 2026-12-10 |
| 5 Ingest + rough cut | work/inventory.csv, work/selects.md, work/cuts/ | GATE 5 | done for Ad 1 (6 raws copied and checked, all transcribed); other ads not cut |
| 6 Full edit | first hero ad in exports/ | GATE 6 | Ad 1 v7 shown, waiting for OK |
| 7 Copy package | exports/*_copy.md | (with gate 8) | not started |
| 8 QA + delivery | qa/REPORT.md | GATE 7 | not started |
| 9 Launch plan | brief/10_launch.md | none | not started |

## Notes from Bruce at each gate

- 2026-12-10, Ad 1 v1/v2: text was over his head; captions below the chin or above the head. No end screen: end right after the spoken CTA (the platform has its own button). Fewer words on cards ("We reply to every review for you" is too long). All first-review ads target Alabama contractors, no city names. Applied in v2/v3; rules in LEARNINGS.md.
- 2026-12-10, Ad 1 v3/v4: cut the walk-in and throat clear at the start; still camera (no zoom-ins); add tasteful sound effects and a very quiet music bed; more polished graphics like his 3 reference reels (Instagram), few words; captions a little lower; nothing may cover any part of his head; no cursive fonts; no Higgsfield needed if the look can be built here. Applied in v4/v5.
- 2026-12-10, Ad 1 v5: too many pops, the $97 sound annoying; fewer sounds, some computer clicks; music slightly louder. Applied in v6 (5 sounds, music 20 LU under).
- 2026-12-10, Ad 1 v6: opening captions higher and flowing oddly, rest fine; music still inaudible, try 10 LU under. Applied in v7.
- 2026-12-10, Ad 1 v7: approved ("Wow, version 7 looks really good"). Do the rest; hold the tier list (he adds audio and a screen recording of making the tier list); each ad genuinely different (own song, own graphic styles), logos welcome; post a preview of each ad as it is done; stop before the last ad so he can switch the model to Fable.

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

