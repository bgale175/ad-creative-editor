# QA report

Automated checks below. MANUAL rows must be checked by eye in each ad's folder and marked in this file before delivery.

## AL_reviews_97_neverleave_qualifier_31s_9x16_v1.mp4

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
| file size | PASS | 53.4 MB |
| name follows the convention | PASS | market_offer_price_angle_hooktype_Ns_ratio_vN |
| length vs name | PASS | 31.20s vs 31s in filename |
| integrated loudness | PASS | -14.3 LUFS (target -14.0 +/-1) |
| true peak | PASS | -1.7 dBTP (max -1.0) |
| black frames | PASS | none |
| sound in first 0.5s | PASS | ok |
| one graphic per region at a time | PASS | ok |
| graphics stay up long enough to read | PASS | ok |
| headline on frame 1 | WARN | no hook_text in the EDL; the text hook must be on screen from frame 1 |
| duration for all placements | PASS | 31.2s (keep under 60s so every placement is eligible) |
| ends on the spoken CTA (no end card) | PASS | no outro screen |
| captions inside safe zone | PASS | 51 pages in the caption band (container bounded by the safe zone) |
| caption pages readable | PASS | ok |
| caption pages max 2 lines | PASS | ok |
| face in hook (first 1.5s) | PASS | found |
| face in CTA (last 2s before end card) | PASS | found |
| flash frames (10 fps scan) | PASS | none |
| no frozen stretch over 3s | PASS | none |
| no breathy lulls over 0.5s | PASS | ok |
| no clicks at cuts | PASS | ok |
| cut lands in speech | PASS | ok: every cut sits in a pause |
| no repeated words across cuts | PASS | ok |
| pacing: a visual change every few seconds | WARN | nothing changes on screen during 0.0-4.2s (4.2s), 6.8-11.4s (4.6s) (limit 4 s in the first 10 s, 6 s after) |
| sound effects not too busy | PASS | 4 effects, 0.13 per second |
| music level relative to the voice | PASS | bed set 10 LU under the voice (measured voice -20.8 LUFS) |
| Contact sheet: no black frames, flashes, cropped faces, leftover timecode or watermarks | MANUAL | look at the images in this folder |
| Safe-zone frames: every caption, headline, logo and CTA sits outside the red areas | MANUAL | look at the images in this folder |
| First frame works as a still: clear subject, readable hook text, would stop a scroll | MANUAL | look at the images in this folder |
| Caption text matches the transcript word for word; no typos; sync within ~2 frames | MANUAL | look at the images in this folder |
| Brand colors correct (#3B96F6 / #E55B13); text readable in mobile360 frames | MANUAL | look at the images in this folder |
| Compliance checklist (skill reference/compliance.md) passed line by line | MANUAL | look at the images in this folder |

## Opening diversity

- PASS: no two ads open on near-identical frames.
