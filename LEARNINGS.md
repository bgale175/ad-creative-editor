# Learnings

Running memory across batches. Re-read before every stage.

Format for each entry:
- **YYYY-MM-DD | batch | source** (Bruce's correction / ad results / QA)
  - What happened:
  - Why it matters:
  - Rule going forward:

## Rules in force

- **Safe zones are law on ads.** About 95% of viewers are on mobile Facebook and Instagram Reels, where the app UI covers the top 14%, bottom 35% and 6% each side of a 9:16 frame. Every graphic, caption and CTA goes inside the clear area; QA fails anything that crosses. Long-form or pre-sale videos after the click can be looser. (Bruce, 2026-11-11 and 2026-11-17)
- **Price is part of the ad name, early.** `{market}_{offer}_{price}_{angle}_{hooktype}_{length}s_{ratio}_v{n}`, with `noprice` when the ad states none. Files, folders and results all sort by it. (Bruce, 2026-11-17)
- **Bruce's take picks win** over the selects tool: "keeper" on camera, a pick at the selects gate, or a note in chat. (Bruce, 2026-11-17)

- **One edit approved before any variation (Bruce, 2026-12-10).** Each ad is edited first as one hero in the default combo (Alabama, $97, "you don't pay", 15+ jobs qualifier) and shown at Gate 6. Only after Bruce says he likes it do the swap takes go in, one dimension at a time, and only the versions a test calls for, never every combination. Any note on a variant goes back into the hero EDL so every version inherits it. Bruce: "will you do one variation at a time to make sure i like the edit before swapping all the different variations"

- **Bruce marks bad takes, not good ones (Bruce, 2026-12-10 shoot).** On the Dec 10 shoot he did not say "keeper". He said "no" or "nope", either cutting into a line or right after finishing it, to mean "reject that take, I'm redoing the line". So: any take followed or cut off by a stand-alone "no"/"nope" is rejected; a take with no "no"/"nope" after it counts as approved, and when a line has several approved takes, prefer the last one before he moved on. Script words are not marks: "No setup fee. No contract." and "you don't pay" are lines, not rejections. Strip every "no"/"nope" mark out of the audio and captions.

- **Text never on the face (Bruce, 2026-12-10, Ad 1 v1).** Captions and cards stay below the chin or above the head. Full-frame shots put the face centre at 43% (`edit.face_y`), which needs zoom room: waist-up 4K footage uses `base_zoom: 1.2` in the EDL. Captions max 3 words per page so they stay on one line under the chin. Cards over a full-frame face are out; use one short label above the head (`position: top`). Bruce: "I don't like how it's blocking my head."
- **No end screen (Bruce, 2026-12-10).** The ad ends right after the spoken CTA ("Tap Learn More below..."). Facebook and Instagram show their own button, so no `end_card`, no outro, no CTA pill. QA warns if an end card is present.
- **Fewer words on screen (Bruce, 2026-12-10).** One idea per label, 2-3 words where possible ("Customers asked", "Reviews answered"), never a sentence like "We reply to every review for you". The on-screen hook is the callout only ("*Alabama* contractors"); the spoken line and captions carry the rest.
- **First-review ads target Alabama contractors (Bruce, 2026-12-10).** Every hero shown for review uses the Alabama callout, never a city (no Huntsville, no Auburn). City versions are variants, only after the hero is approved and only if a test calls for them. Ad names start with `AL_`.
- **Open on the first word (Bruce, 2026-12-10, Ad 1 v3).** No walking into frame, throat clearing or settling in before the hook line. The first frame is him talking.
- **Still camera (Bruce, 2026-12-10).** No zoom alternation, punch-ins or settle push-ins on cuts: "stop making the camera shake... keep it still". Config `edit.auto_alternate_zoom: no`, `settle_cuts: 0`, no `punches`. The graphics carry the motion.
- **His whole head stays clear (Bruce, 2026-12-10, "very important").** No graphic, label or caption may touch any part of his head, hair included. Talking-head shots run at the full camera frame (`base_zoom: 1.0`, head at about 37-55% of the height on the studio setup), graphics live between the top safe line and 33% (`reel` plates scale themselves down to fit), captions sit under the chin.
- **Reel style (Bruce's three reference reels, 2026-12-10).** Graphics look like his references: white or dark rounded cards, app-icon tiles, pills, checklists with dots, star rows, count-ups, one idea each, popping in on the word. Use the `reel` plate type (tools/plates/reel.html); notes in brand/DESIGN.md, reference 8.
- **No cursive (Bruce, 2026-12-10).** Print fonts only, anywhere on screen: no serif italic or script accent words. Accent words change color, not font.
- **Captions plain white, one line, a little lower (Bruce, 2026-12-10).** Style `clean` (no colored word boxes), 3 words max, baseline right at the bottom safe line.
- **Every caption page on one line and readable (Bruce, 2026-12-10, Ad 1 v6: "at the start... they're a little higher... and it flows weird").** A page that wraps to two lines climbs onto the chin, so clean pages cap at 20 characters (captions.chunk `max_chars`). A page never crosses a sentence end, and a page on screen under 0.35 s joins or borrows a word from its neighbour. Check the hook's word timings by ear or waveform: the transcriber put "Alabama contractors" 0.3 s early, before he spoke.
- **Sound: few effects, quiet bed (Bruce, 2026-12-10, on Ad 1 v5: "too many popping sounds... kind of overwhelming").** About 5 effects in a 25 s ad, each on a moment that earns it: a pop on the first big graphic and on the payoff, a soft computer click on a strike, a message arriving, a reply. Never a sound on the price (the $97 ding was "annoying"). `reel` plates are silent by default; list each sound in the EDL `sfx:`. Mixkit files in audio/sfx (audio/SOURCES.md). Music bed 10 LU under the voice: 22 and 20 LU were inaudible to him on a phone ("I can't hear it... make it 10 LU under my voice").
- **Audio sync: trust the engine (Bruce, 2026-12-10).** He asked not to spend time measuring sync frame by frame.
- **Ad 1 v7 is the approved house template (Bruce, 2026-12-10: "Wow, version 7 looks really good").** Every later ad keeps its rules (captions, graphics above the head, sounds, music level, no end card) unless Bruce changes one.
- **Each ad looks genuinely different (Bruce, 2026-12-10).** Graphics and sounds may repeat, but each ad gets its own song, its own card style and accent colour (Ad 1 white cards and orange, Ad 2 dark glass and lime, Ad 3 brand blue with numbered steps) and at least two graphic types the others do not use. Real logos when a platform is named (full-colour Google G, ChatGPT/OpenAI mark: tools/plates/icons/brand).
- **Measure the head per clip (2026-12-10, Ad 3).** Framing changes between clips: IMG_6976/6977 put the hair top near 35-37%, IMG_6979 near 32%. Measure on a rendered frame (the storyboard tiles exaggerated it), from every take, before placing graphics and set `zone_bottom` on each `reel` plate to sit above that clip's head.
- **Get what helps from the web (Bruce, 2026-12-10).** He gave blanket permission to pull logos, sounds and songs through his browser when they make an ad look or convert better. Log every file in audio/SOURCES.md or the icon folder with its licence.
- **Caption pages break at phrase edges (2026-12-10, Ad 5; follows Bruce's "make sure all the auto captions flow well").** A page should not end on a word that belongs to the next phrase ("single review for / you."). Set `caption_phrase_breaks: true` in the EDL: a trailing connector (a, the, for, to, your, you, every...) moves to the next page when it fits. Off by default so the approved Ad 1 v7 captions do not change on a re-render.
- **Scripted repeats (2026-12-10, Ad 5).** "More reviews, more calls. More calls, more jobs." is a written line, not a leftover retake. List such phrases under `allow_repeats:` in the EDL so QA does not fail them.
- **A graphic that lands on the last word of a line needs time (2026-12-10, Ad 5).** The "jobs" tile popped 0.5 s before its plate ended and flashed by. Let the plate run through the pause after the line (at least 1 s after its last element appears).
- **When a pause is trimmed, every later plate and sound moves too (2026-12-10, Ad 5).** Re-run the timeline (scratch `tl.py`, or read the render's clip map) and shift the `at:` values after the trim.

## Winning patterns (from live results)

(none yet)

## Losing patterns (from live results)

(none yet)

## Log

- **2026-11-23 | engine | self-caught process failure**
  - What happened: after the 20-video training pass, the full test run reported 1 failed, 61 passed, and the merge into main went ahead because only the last line of output (the exit code of `tail`) was checked. The failing test was real: a synthesized click sound produced a -0.6 dBTP peak after AAC encoding, over the -1.0 ceiling.
  - Why it matters: Bruce's standing order is never merge red; a peak over the ceiling can be flagged or squashed by Meta.
  - Rule going forward: before any merge, read the pytest summary line itself ("N passed" with no "failed"), not the exit code of a pipe. Fixed the cause: softer click attack, limiter ceiling 1.0 dB under the true-peak maximum.

- **2026-11-17 | engine | Bruce's correction**
  - What happened: the naming convention had no price part; price variants were being folded into the angle part.
  - Why it matters: Bruce sorts and judges ads by offer price first; a buried price makes the upload folder and the results table hard to read.
  - Rule going forward: price is the third part of every ad name; `tools/variants.py`, `tools/deliver.py`, `tools/metrics.py` and QA all use it.
- **2026-11-17 | engine | Bruce's reminder**
  - What happened: Bruce asked to confirm the Meta safe zones are saved as a rule, mobile first.
  - Why it matters: nearly all his viewers are on mobile Reels where the UI covers part of the frame.
  - Rule going forward: safe zones stay a hard QA check on every ad; written into visual-style.md and the rules above.
