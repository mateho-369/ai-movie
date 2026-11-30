#!/usr/bin/env python3
"""
Assemble downloaded Google Flow Veo 3.1 MP4 clips into full 9:16 vertical episodes.
Expects rendered clips in: renders/EP01/EP01_SH01.mp4 .. EP01_SH08.mp4
Usage:
  python3 video_pipeline/assemble_episodes_ffmpeg.py --episode EP01
"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def assemble_episode(ep_code: str):
    master = json.loads((ROOT / "MASTER_SHOT_LIST.json").read_text(encoding="utf-8"))
    shots = [s for s in master["shots"] if s["episode"] == ep_code.upper()]
    if not shots:
        raise SystemExit(f"Unknown episode: {ep_code}")

    renders_dir = ROOT / "renders" / ep_code.upper()
    out_dir = ROOT / "renders" / "assembled"
    out_dir.mkdir(parents=True, exist_ok=True)

    missing = []
    clip_paths = []
    for s in shots:
        p = renders_dir / f"{s['shot_id']}.mp4"
        if not p.exists():
            missing.append(str(p.relative_to(ROOT)))
        else:
            clip_paths.append(p)

    if missing:
        print(f"[{ep_code}] Waiting for {len(missing)}/{len(shots)} clips in renders/{ep_code}/:")
        for m in missing:
            print(f"  - {m}")
        return

    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as tf:
        for cp in clip_paths:
            tf.write(f"file '{cp.resolve()}'\n")
        concat_list = tf.name

    out_mp4 = out_dir / f"{ep_code.upper()}_SECOND_CHOICE_1080x1920.mp4"
    cmd = [
        "ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list,
        "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium",
        "-c:a", "aac", "-b:a", "192k",
        str(out_mp4),
    ]
    subprocess.run(cmd, check=True)
    print(f"Assembled -> {out_mp4}")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--episode", default="EP01", help="Episode code e.g. EP01")
    args = ap.parse_args()
    assemble_episode(args.episode)
