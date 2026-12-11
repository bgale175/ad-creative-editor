#!/usr/bin/env python3
"""Print the timeline of an EDL without rendering: where every clip and every spoken word lands.

Use it to place graphics and sounds on the exact word before a render (a render costs minutes, this costs seconds).
It runs the same pause tightening, skips and cut snapping as tools/render.py, so the times match the finished ad.

Usage:
    .venv/bin/python tools/timeline.py batches/<id>/work/edl/<ad>.yaml            # clips and words
    .venv/bin/python tools/timeline.py <edl> --json                               # machine-readable
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import render  # noqa: E402


def timeline(edl_path: Path) -> dict:
    cfg = render.load_config()
    edl = render.load_edl(edl_path, None)
    for c in edl["clips"]:
        info = render.probe(c["path"])
        c["vstream"], c["astream"] = render.video_stream(info), render.audio_stream(info)
    render.apply_editor_defaults(edl, cfg)
    keep = float(edl.get("tighten_keep") or (cfg.get("edit") or {}).get("tighten_keep") or render.DEFAULTS["tighten_keep"])
    tr = render.batch_dir_of(edl_path) / "work" / "transcripts"
    t, clips = 0.0, []
    for n, c in enumerate(edl["clips"], 1):
        ranges = [(c["in"], c["out"])] if c.get("still") else render.cut_ranges(c, keep, cfg)
        words = []
        wj = tr / f"{Path(c['src']).stem}.words.json"
        src_words = []
        if wj.exists():
            d = json.loads(wj.read_text())
            src_words = d["words"] if isinstance(d, dict) else d
        at = t
        for a, b in ranges:
            for w in src_words:
                mid = (w["start"] + w["end"]) / 2
                if a <= mid < b:
                    words.append({"word": w["word"].strip(), "at": round(t + max(w["start"], a) - a, 3), "end": round(t + min(w["end"], b) - a, 3)})
            t += b - a
        clips.append({"n": n, "src": c["src"], "at": round(at, 3), "duration": round(t - at, 3),
                      "ranges": [[round(a, 3), round(b, 3)] for a, b in ranges], "words": words})
    return {"name": edl.get("name"), "duration": round(t, 3), "clips": clips}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("edl")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    tl = timeline(Path(a.edl))
    if a.json:
        print(json.dumps(tl, indent=1))
        return 0
    for c in tl["clips"]:
        cut = "" if len(c["ranges"]) == 1 else f"  ({len(c['ranges']) - 1} pause(s) shortened)"
        print(f"--- clip {c['n']} at {c['at']:.2f}s for {c['duration']:.2f}s  src {c['ranges'][0][0]:.2f}-{c['ranges'][-1][1]:.2f}{cut}")
        print("    " + " ".join(f"{w['word']}@{w['at']:.2f}" for w in c["words"]))
    print(f"total {tl['duration']:.2f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
