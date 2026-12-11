# QA report

Automated checks below. MANUAL rows must be checked by eye in each ad's folder and marked in this file before delivery.

## AL_reviews_97_dontwanttohear_warning_26s_9x16_v8.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 25.667s, audio 25.700s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 49.7 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 25.70s vs 26s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.5 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 25.7s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 36 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 58.9% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 29.4% of the height, hair starts at about 31.4% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | PASS | 15 visual events before the end card, 0.58 per second |
| sound effects not too busy | PASS | 5 effects, 0.19 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -22.5 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_goodwork_myth_30s_9x16_v2.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 30.300s, audio 30.300s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 65.8 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 30.30s vs 30s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.8 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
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
| captions clear of the chin | PASS | lowest chin at 58.9% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 29.5% of the height, hair starts at about 30.5% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | PASS | 19 visual events before the end card, 0.63 per second |
| sound effects not too busy | PASS | 5 effects, 0.17 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -21.4 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_neverleave_qualifier_31s_9x16_v2.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 31.167s, audio 31.200s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 57.2 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 31.20s vs 31s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 31.2s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 50 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 59.2% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 28.2% of the height, hair starts at about 30.3% |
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

## AL_reviews_97_tierlist_ranking_52s_9x16_v1.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | WARN | video 51.833s, audio 51.900s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 195 kbps (min 128) |
| file size | PASS | 53.4 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 51.90s vs 52s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.8 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 51.9s (keep under 60s so every placement is eligible) |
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
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-4.5s (4.5s), 7.8-12.1s (4.3s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 9 effects, 0.17 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.7 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_money_promise_36s_9x16_v2.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1440x2560 (9:16); accepted [(1440, 2560), (1080, 1920)] |
| audio and video same length | PASS | video 35.933s, audio 35.900s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 197 kbps (min 128) |
| file size | PASS | 60.9 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 35.93s vs 36s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 35.9s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 49 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| captions clear of the chin | PASS | lowest chin at 59.4% of the height, captions start at 60.6% |
| graphics clear of the hair | PASS | graphics end at 27.7% of the height, hair starts at about 30.0% |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 1.4-5.5s (4.1s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 5 effects, 0.14 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.0 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## AL_reviews_97_landingpage_howitworks_117s_16x9_v1.mp4

| check | status | detail |
|---|---|---|
| container | PASS | mov,mp4,m4a,3gp,3g2,mj2 |
| video codec | PASS | h264 |
| pixel format | PASS | yuv420p |
| resolution | PASS | 1920x1080 (16:9); accepted [(2560, 1440), (1920, 1080)] |
| audio and video same length | PASS | video 117.267s, audio 117.300s |
| square pixels | PASS | SAR 1:1 |
| constant frame rate | PASS | r=30.000 avg=30.000 |
| audio codec | PASS | aac |
| audio channels | PASS | 2 ch |
| audio sample rate | PASS | 48000 Hz |
| audio bitrate | PASS | 192 kbps (min 128) |
| file size | PASS | 38.6 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 117.30s vs 117s in filename |
| integrated loudness | PASS | -14.2 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.8 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| every graphic element stays up long enough | PASS | ok: each element is up 1.3 s or more |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 117.3s long-form 16:9; the 60 s placement rule does not apply |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 103 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | WARN | quiet stretches at 4.8s (0.7s), 10.7s (0.5s), 14.5s (0.7s), 28.4s (0.7s), 33.9s (0.7s), 43.9s (0.8s); tighten or cover with a graphic |
| one crop per camera setup | PASS | every take from the same recording uses the same crop, so the background holds still across cuts |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.3-5.0s (4.7s), 6.8-10.8s (4.0s), 21.1-28.6s (7.5s), 35.2-42.0s (6.7s), 44.3-53.5s (9.2s) (limit 4 s in the first 10 s, 6 s after) |
| music level relative to the voice | PASS | bed set 16 LU under the voice (measured voice -20.4 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## Opening diversity

- PASS: no two ads open on near-identical frames.
