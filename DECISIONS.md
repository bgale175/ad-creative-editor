# Decisions

Every major creative or strategy decision, with its evidence. One row per decision.

Evidence types: `own-data` (Bruce's ad results), `swipe` (competitor ad seen in Ad Library, with link or screenshot path), `playbook:<fact id>`, `research` (URL + date), `Bruce` (his call at a gate).

Concept type: `new` = a genuinely different concept; `iteration` = a variant of an existing concept (say which).

| Date | Batch | Decision | Concept type | Evidence | Expected effect |
|---|---|---|---|---|---|
| 2026-11-05 | (engine) | Build the editor as EDL yaml + ffmpeg render (tools/render.py) with ASS caption styles, instead of Remotion-first or a hosted render API. Remotion stays optional for motion graphics. | new | research (docs/2026-11-05_agentic-editor-research-and-plan.md); playbook:agentic_editing_recipe | Every revision is a small diff to the EDL; renders are free, local, and reproducible; one EDL yields 9:16 and 4:5. |
| 2026-11-23 | (engine) | Not adopting Eddie AI (paid MCP editor, credits per hour of footage) after reading its Claude guide; built its three transferable ideas free and local instead: timeline export to Premiere, Resolve and Final Cut (`tools/export_timeline.py`), topic search across transcripts (`tools/find.py`), filler and repeat removal (`tools/fillers.py`, `captions.drop_fillers`). | new | research (https://www.heyeddie.ai/learn/eddie/how-to-edit-video-with-claude, read 2026-11-23); Bruce | Every cut can be finished by hand in an NLE; interview footage can be mined by topic; ums never reach the ad. No per-hour cost. |
| 2026-11-23 | (engine) | At Bruce's budget, run few data buckets: produce 5-6 concepts, run 4-8 live ads or a few flexible 3-2-2 ads, keep the rest for side tests. Volume grows with budget. | new | research (Sergio C V15, Professor Charley T V14 vs Ben Heath V12, Sabri Suby V13; brand/DESIGN.md training library); playbook:small_budget_fair_test | Each live ad gets enough spend to be judged; no starved winners. |
| 2026-11-23 | (engine) | Kill and crown only after 7 days on 7-day rolling numbers, after an account-wide CPM and CTR check; frequency never judged alone. | new | research (Sabri Suby V13, Professor Charley T V14); playbook:evaluation_window, creative_fatigue | Fewer false kills on small samples and seasonal swings. |
| 2026-11-23 | (engine) | Instant Forms route clear non-fits to a closing screen and verify phones; report cost per qualified lead. | new | research (Ben Heath V12); playbook:instant_form_disqualify | Meta stops optimizing toward junk leads; slower learning accepted only for clear non-fits. |
| 2026-11-23 | (engine) | A fresh-eyes subagent with no edit history reviews every cut from a review pack before Bruce sees it; a session log records dead ends. | new | research (Mr. Paid Social V17 second-model QA and session logs, free version with Claude) | Fewer defects reach Bruce; repeated mistakes drop. |

## 2026-12-10 - Reel-style graphics are built in-house, no Higgsfield
- **Decision:** Bruce's three reference reels are code-rendered motion graphics (Remotion, HyperFrames, FFmpeg and Claude Code are named on screen), so the look is built as the `reel` plate type in tools/plates.py, not with Higgsfield or another paid generative tool.
- **Evidence:** the reels' own on-screen tool names; Ad 1 v5 rendered with the new plates.
- **Bruce asked:** "do I need to connect Higgsfield and buy credits... If not, prove to me you can do it well." Ad 1 v5 is the proof, waiting for his verdict.

## 2026-12-10 - Landing page video uses the side layout at 16:9
- **Decision:** the landing page video is cut at 16:9 with Bruce in a rounded portrait panel on the left and graphics plus captions on a clean light stage beside him (`split: {style: side}`), not a full-frame crop of the vertical footage.
- **Evidence:** two 20 s tests rendered from the same takes. The tight 16:9 crop is a close-up with room only for small graphics next to his hair; the side layout keeps him chest-up with his hands and gives every graphic a full-size, readable stage where nothing can touch his head.
- **Bruce said:** "this one is really good" (the side test).

## 2026-12-10 - Framing is measured, never set by eye
- **Decision:** every render runs a framing guard (face measured in every take): the frame moves up until the lowest chin clears the caption line, and graphics above the head end above the measured hair line. QA fails a caption on the chin or a graphic on the hair.
- **Evidence:** at `base_zoom: 1.15` with only the hair line held, the chin reached 62.7-65.0% of the frame in Ads 1, 2, 3 and 5 while captions start at 60.6% and cannot go lower (bottom safe line). After the guard: Ad 5 chin at 59.7%, graphics end at 29.2%, hair at about 30.7%.
- **Bruce said:** "the caption is cutting off my chin again... We really have to make sure this doesn't happen every single time" and "my head should be a little higher up on the screen".

## 2026-12-10 - Ad 4 is a tier list video with the board on screen throughout
- **Decision:** `AL_reviews_97_tierlist_ranking_52s_9x16_v1` (new concept): a TierMaker-style board fills the top half from frame 1 to the end, Bruce in the band below. A generated woman's voice reads door hangers and flyers, paying for leads, Facebook ads and referrals; Bruce ranks each (D, C, B, A) and names Google reviews S tier himself. After the list the board stays and its title line carries the problem, the fix, the price and the CTA. Own song (Mixkit 738 Hip Hop 02), five sounds (a pop per item landing, a chime on S tier), no sound on the $97, no end screen.
- **Evidence:** Bruce's native-content idea from `marketing/video/ideas.md` (tier list with Google reviews in S tier) and his on-camera note in IMG_6980 ("I'm going to have an AI voice read them out. Like someone's reading them out to me"); TierMaker colours and proportions measured on tiermaker.com the same day. Untested as an ad format in his account: it is a test, not a proven pattern.
- **Bruce said:** "make sure it stays on the screen for most of it. Make it look like tier maker" and "just make one yourself actually if you are able to".

## 2026-12-10 - Full review pass of every finished video
- **Decision:** every graphic, sound and caption page of Ads 1, 2, 3, 5 and the landing page video was lined up against the word times, and each cut and graphic was looked at on frames. Fixes applied and re-rendered: captions "97 bucks" (was "$97 bucks") and "15" (was "fifteen"), two missing caption words on Ad 1, pages break at sentence ends, pages before a pause hold 0.6 s, Ad 3 gets its fifth sound, Ad 5's $97 lands as he says it (was 0.4 s late), landing page calls and jobs tiles closer to their words.
- **Evidence:** `tools/timeline.py` word times against each EDL's plate times; QA reports; contact sheets.
- **Bruce said:** "Do another full comprehensive review of all ads so far to make sure everything is tweaked perfectly... Don't make any mistakes".

## 2026-12-11 - Third review pass: engine fixes and new versions of all six videos
- **Decision:** a deeper pass on every finished video (frame-by-frame at each cut, audio level at each cut edge, caption pages, graphic sizes, colours, music length) plus seven fresh-eyes reviewers. Fixed in the engine: graphic colours (HD matrix, tagged), frame-exact cuts (no repeated frames), per-clip `gain_db`, captions leave at a cut and can be broken by hand (`caption_pages`), headroom in the tier list band (`band_shift`), a warning when a graphic is drawn under 85% size, a watermark position inside the speaker panel. New versions: Ad 1 v9, Ad 2 v3, Ad 3 v3, Ad 4 `53s_v2` (listening pause and the "Google reviews" voice line back), Ad 5 v3, landing page v2 (music now runs the whole video, title on frame 1, booking card held to the end, new card on "I built a system").
- **Evidence:** repeated-frame scan (11 in the old tier list band, 0 now), tier label colours read from an export frame (S #FE7E7E against #FF7F7F), audio level tables at each cut, the music track's level profile (silent from 92 s), measured graphic scale per plate (61 to 75% on five cards before, 87% or more after), contact sheets of every new render.
- **Bruce said:** "Do one more review of all the ads to see if you can improve or need to do anything... go crazy" and, on the tier list, "there's no pause or ai lady that says google reviews as I look to the side... find clip of me doing the full think where I look to the side while she says Google reviews and I then say also say 'Google reviews' after her and then explain".
- **Final checks (2026-12-11, 02:50):** QA on all six finals: 0 automated FAIL. Repeated frames: 0 on Ads 1, 2, 3, 5; one held frame on Ad 4 at 17.47 s (he is nearly still, left). Audio and picture end within 0.015 s on all six after trimming the loudness padding. Full test suite: 79 passed. QA caught and the pass fixed: Ad 5's typed search and name bars finishing 0.25 to 0.45 s before they left, and its price card overlapping the closing pill. The test suite caught a deadlock the frame-grid change introduced in the speaker-inset path (not used by this batch), fixed before merging.
- **Open for Bruce:** refund conditions must be in the primary text of each ad that says "you don't pay" (copy package not started); a small "Full terms below" note now sits under the refund pill on the landing page video; "Tap Learn More" pills on Ads 2, 3 and 5 against the "no CTA pill" note; Google and OpenAI marks used as platform labels; AI-voice disclosure for Ad 4 at upload.

