# Edit checklist (run on every render before a gate)

What a trained editor checks by reflex. The tools catch most of it; this is the part that needs eyes and judgment. Look at the evidence images in `qa/<ad>/` and the review page, then tick each line.

## Opening (0-3 s)
- [ ] Frame 1 is a usable still: face visible, sharp, not mid-blink, not mid-word mouth shape. If not, nudge `in` by a few frames.
- [ ] Text hook on screen from frame 1 (no fade-in), one or two lines, readable in the 360 px mobile frame.
- [ ] Spoken hook starts within the first 0.3 s of audio; no breath or "um" before it (tighten the `in` point).
- [ ] Opening shot and opening line are different from every other concept in the batch (QA opening diversity).

## Cuts and rhythm
- [ ] Every cut lands on a word boundary or a breath, never inside a word (check caption pages against the timeline).
- [ ] Jump cuts alternate framing (`zoom` 1.0 vs 1.08-1.12) so they read as intentional; no two identical framings back to back.
- [ ] No pause longer than about 0.4 s inside a sentence (use `tighten`); no clipped breaths (keep 0.12 s).
- [ ] A visual change every 2-4 s in the first 10 s; B-roll shows exactly what the voice says at that moment.
- [ ] No B-roll or picture-in-picture covers the speaker's face during the hook or the CTA.
- [ ] QA seam checks clean: no click at a cut, no repeated word across a cut (a surviving retake), no breathy lull over 0.5 s. Fix in the EDL (`tighten`, move the cut, cover with a card), never by hand.
- [ ] Punches (if any) land on the stressed word, at most 3-5 per 30 s.
- [ ] QA "cut lands in speech" clean: no seam where the audio is hot on both sides. If flagged, move the cut or raise `snap_cuts` for that clip.
- [ ] QA "pacing" clean: no gap over 4 s without a visual event in the first 10 s, or over 6 s after; SFX not denser than one per 2 s, never two within 0.4 s.
- [ ] Hook payoff: a hook that promised structure ("3 truths") structures the body and pays off before the CTA (Fraser Cottrell, V10).
- [ ] Step through every cut: the background must not move. Takes from one recording share one crop (`lock_crop`); a wall that shifts a few pixels on each cut reads as a glitch once the frame is zoomed in (Bruce, 2026-12-10). QA: "one crop per camera setup".
- [ ] Read the caption pages as a list: no page holds words from two takes or two sentences, none shows under 0.35 s, numbers are numerals ("97 bucks", "15"), and the first and last word of every take is there (compare with `tools/timeline.py`).
- [ ] Line up every graphic element and sound with `tools/timeline.py`: each lands on its word (within about 0.3 s), the price most of all.
- [ ] In a split layout, look at one frame for the backdrop colour (white captions need a dark surface) and step through each cut for a blank speaker band.
- [ ] No repeated frame at a cut or at the start: compare neighbouring frames across each seam (the picture must change on every frame while he is moving). In a split layout compare the speaker band, not the static board.
- [ ] Audio level 0.1 s each side of every in and out point: no word chopped. One frame at each in point: eyes open.
- [ ] A pause where he is listening or reacting stays in (`tighten: 0, snap: 0` on that take). Look at the frames before trimming any silence.
- [ ] Caption pages leave at the cut; where the automatic breaks split a phrase, set `caption_pages` by hand.

## Text and graphics
- [ ] Every text element sits inside the safe zone (QA geometry) and is readable at 360 px wide.
- [ ] Captions never overlap the lower third, a callout, or the hook text. Timing of the lower third moved if needed.
- [ ] Caption spelling: brand name, city names and trade words correct (`captions.fixes`), numbers labeled "(example)" unless real.
- [ ] Callouts appear when the word is spoken, not before.
- [ ] Split sections: the speaker band and the stage never swap mid-idea; every stage card is `position: stage`; back to full frame for the CTA.
- [ ] Captions came from the source transcripts (`--captions source`), not a re-transcribed cut; sentiment colours only on words that earn them.
- [ ] No render WARNING about a graphic "drawn at N% size": every card is at 85% or more (`fit` in the render file). Shorten the content instead.
- [ ] A graphic that types itself (search bar, form) is complete at least 1.3 s before it leaves; QA "every graphic element stays up long enough" shows no FAIL.
- [ ] QA "audio and video same length" passes (the audio is trimmed to the timeline after loudness).
- [ ] Cards above the head pop in place (no rise through the hair). The closing graphic is still on screen on the last frame.
- [ ] Example numbers carry "(example)" inside the card; nothing imitates a real phone notification, Google result or review badge; no star row next to a review request.
- [ ] Graphic colours match the brand values on a frame of the export (HD colour matrix, file tagged bt709).
- [ ] End card: exact action ("Tap Learn More"), local identifier if relevant, 2-3 s, brand colors, logo if available.

## Sound
- [ ] Voice clear and consistent across clips (no level jumps between takes; if there are, split the clip and set per-clip gain or re-record).
- [ ] Music under the voice at all times (duck audible), stops or fades on the end card, never a hard stop.
- [ ] The music track is longer than the video (check where the track's own fade-out starts). A short track gets a second overlapping pass; the bed never goes silent mid-video.
- [ ] SFX below the voice, used sparingly, on a visual event.
- [ ] Loudness within target (QA), true peak at or under -1 dBTP.
- [ ] Music level read from `render.json` (`music.under_voice_lu`): the bed is barely there under speech. Voice does not sound over-compressed.
- [ ] QA "audio and video same length" passes.
- [ ] Sound-off test: the ad makes complete sense muted. Eyes-closed test: the audio alone makes sense.

## Truth and compliance
- [ ] `tools/lint_copy.py` run: no FAIL rows; every WARN resolved or justified at the gate.
- [ ] Compliance checklist in `reference/compliance.md` passed line by line.
- [ ] Message match: video promise, copy, CTA and destination all say the same thing.

## Statics
- [ ] One-second test at 360 px; hook biggest, then trade and city, then offer, then proof.
- [ ] At most 3 text elements and 2 stacked concepts; headline on two lines with one highlighted word.
- [ ] Any quote, screenshot or number is real and permitted.

## Timing and sync (added 2026-12-11, after the tennis vlog)
- [ ] Sync measured on the finished file: each clip's raw audio lines up with the final within one frame (33 ms). A drift that grows clip by clip means the clips were joined with sound and picture of different lengths.
- [ ] No clip's sound was shifted with `adelay` or start padding; any title card is its own clip.
- [ ] Every graphic and sound effect is tied to the source time of the word or event it belongs to, and was re-derived after the last trim.
- [ ] Every stamp or card is up at least 1.4 s; counters and status labels appear on change and leave.
- [ ] Every sound effect has a cause the viewer can see; the same sound is never used for two different things.
- [ ] No cut lands inside a word (lint clip edges against word timings).
- [ ] Any score, count or total on screen was rebuilt from the transcript and matches what the viewer saw.
- [ ] A replay or zoom shows the exact thing that was called out, checked on the frame.
- [ ] Two-person or sports footage keeps both people in frame during play.

## Before the gate
- [ ] Fresh-eyes review ran (SKILL.md Stage 6) and every timestamped defect it found is fixed or answered.
- [ ] Session log in `BATCH.md` updated: what was tried in this render pass, what worked, what to avoid.
- [ ] Proxy or final watched end to end once at phone size.
- [ ] `exports/<ad>.render.json` matches the EDL (nothing silently skipped).
- [ ] Notes from the previous gate are all applied and logged in `LEARNINGS.md`.
- [ ] Every revision is a new EDL version (`_v2`, `_v3`), never an overwrite; the review page notes carry timestamps ("Stamp time").
- [ ] For every note from the gate, write the evidence row: note, time, which EDL key changed, which rule in the skill should have prevented it.
