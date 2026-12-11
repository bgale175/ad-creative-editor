# QA report

Automated checks below. MANUAL rows must be checked by eye in each ad's folder and marked in this file before delivery.

## AL_reviews_97_dontwanttohear_warning_26s_9x16_v9.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 25.800s, audio 25.815s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 49.5 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 25.82s vs 26s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.9 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 25.8s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 37 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 58.4% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 29.3% of the height, hair starts at about 30.9% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | WARN | sample jumps at 14.37s (0.52); add tighten_keep or move the cut |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | PASS | 14 visual events before the end card, 0.54 per second |
| sound effects not too busy | PASS | 5 effects, 0.19 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -22.4 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_goodwork_myth_30s_9x16_v3.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 30.267s, audio 30.275s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 65.3 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 30.27s vs 30s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.8 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | WARN | graphic at 4.7s: last element up only 1.30s; graphic at 9.5s: last element up only 1.15s; graphic at 19.5s: last element up only 1.12s; bring it in sooner, hold the graphic longer, or start the next one later |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 30.3s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 42 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 58.8% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 29.5% of the height, hair starts at about 30.7% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | PASS | 18 visual events before the end card, 0.59 per second |
| sound effects not too busy | PASS | 5 effects, 0.17 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -21.4 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_neverleave_qualifier_31s_9x16_v3.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 31.100s, audio 31.090s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 55.0 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 31.10s vs 31s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.5 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | WARN | graphic at 6.8s: last element up only 1.27s; bring it in sooner, hold the graphic longer, or start the next one later |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 31.1s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 49 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 58.9% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 28.2% of the height, hair starts at about 30.6% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-4.2s (4.2s), 6.8-11.4s (4.6s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 5 effects, 0.16 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.8 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_tierlist_ranking_53s_9x16_v2.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 53.200s, audio 53.210s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 195 kbps (min 128) |
| file size | PASS | 53.5 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 53.21s vs 53s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 53.2s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 66 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-4.5s (4.5s), 7.9-12.2s (4.3s), 22.6-29.5s (6.9s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 10 effects, 0.19 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.7 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_money_promise_36s_9x16_v3.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 36.100s, audio 36.090s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 197 kbps (min 128) |
| file size | PASS | 58.4 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 36.10s vs 36s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | WARN | graphic at 22.9s: last element up only 1.23s; bring it in sooner, hold the graphic longer, or start the next one later |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 36.1s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 47 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 59.2% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 27.7% of the height, hair starts at about 29.5% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 1.4-5.5s (4.1s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 5 effects, 0.14 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -19.9 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_landingpage_howitworks_117s_16x9_v2.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1920x1080 (16:9); accepted [(2560, 1440), (1920, 1080)] |
| audio and video same length | PASS | video 116.567s, audio 116.570s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 193 kbps (min 128) |
| file size | PASS | 36.7 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 116.57s vs 117s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.6 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 116.6s long-form 16:9; the 60 s placement rule does not apply |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 101 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | WARN | quiet stretches at 4.8s (0.7s), 14.4s (0.7s), 28.3s (0.7s), 33.9s (0.6s), 43.8s (0.8s), 48.4s (0.6s); tighten or cover with a graphic |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-5.0s (5.0s), 6.8-10.8s (4.0s), 21.0-28.6s (7.5s), 35.1-41.9s (6.7s), 44.2-53.4s (9.2s) (limit 4 s in the first 10 s, 6 s after) |
| music level relative to the voice | PASS | bed set 16 LU under the voice (measured voice -20.4 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_tierlist_ranking_54s_9x16_v3.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 54.300s, audio 54.310s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 196 kbps (min 128) |
| file size | PASS | 55.1 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 54.31s vs 54s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 54.3s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 66 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | WARN | quiet stretches at 5.7s (0.6s), 13.6s (0.5s); tighten or cover with a graphic |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-4.5s (4.5s), 8.0-12.7s (4.7s), 23.5-30.6s (7.1s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 10 effects, 0.18 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.7 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## Opening diversity

- PASS: no two ads open on near-identical frames.
