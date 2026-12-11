# Review pack

For a reviewer who did not make this edit. Look for: an animation that plays twice, a graphic that flashes
for a split second, text that lands too late to read, a graphic on the face or mouth, a word said twice, lips out of sync,
a cut inside a word (seams.json: both sides louder than -26 dB), a loudness jump in loudness_curve.csv.

- strip_*.png: 8 frames at 10 fps from 0.3 s before each cut, graphic entrance and B-roll start
- loudness_curve.csv: momentary loudness every 0.5 s
- seams.json: audio level 20 ms either side of every cut
Return a list of defects as `time | what | fix`.
