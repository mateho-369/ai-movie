#!/usr/bin/env python3
"""
Automated FFmpeg Episode Assembler for AI Video Agents.
Once an AI Video Agent renders shot clips to:
  renders/EP01/EP01_SC01_SH01.mp4 .. EP01_SC01_SH09.mp4
(and optional separate voice clips to renders/EP01/audio/EP01_SC01_SH01.mp3),
run:
  python3 video_pipeline/assemble_episodes_ffmpeg.py --ep EP01
  python3 video_pipeline/assemble_episodes_ffmpeg.py --all --burn-subs
Outputs 1080x1920 9:16 24fps H.264 + AAC episode masters in renders/final_episodes/.
"""
import argparse
import json
import os
import subprocess
import sys


def assemble_episode(ep_meta, shots, repo_root, burn_subs=False):
    ep = ep_meta["episode"]
    clip_dir = os.path.join(repo_root, "renders", ep)
    out_dir = os.path.join(repo_root, "renders", "final_episodes")
    norm_dir = os.path.join(clip_dir, "_normalized")
    os.makedirs(out_dir, exist_ok=True)
    os.makedirs(norm_dir, exist_ok=True)

    missing = [s["shot_id"] for s in shots if not os.path.exists(os.path.join(clip_dir, f"{s['shot_id']}.mp4"))]
    if missing:
        print(f"[{ep}] Skipping — waiting for rendered MP4 clips: {', '.join(missing)}")
        return False

    concat_list_path = os.path.join(norm_dir, "concat.txt")
    concat_entries = []

    for s in shots:
        sid = s["shot_id"]
        raw_mp4 = os.path.join(clip_dir, f"{sid}.mp4")
        ext_audio = None
        for ext in (".mp3", ".wav", ".m4a"):
            cand = os.path.join(clip_dir, "audio", f"{sid}{ext}")
            if os.path.exists(cand):
                ext_audio = cand
                break

        norm_mp4 = os.path.join(norm_dir, f"{sid}_norm.mp4")
        dur = str(s["duration_sec"])
        vf = "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=24,format=yuv420p"

        if ext_audio:
            cmd = [
                "ffmpeg", "-y", "-i", raw_mp4, "-i", ext_audio,
                "-t", dur, "-vf", vf,
                "-map", "0:v:0", "-map", "1:a:0",
                "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
                norm_mp4,
            ]
        else:
            # Keep native Veo3/Kling audio if present, otherwise add silent stereo track so concat never fails
            probe = subprocess.run(
                ["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index", "-of", "csv=p=0", raw_mp4],
                capture_output=True, text=True,
            )
            has_audio = bool(probe.stdout.strip())
            if has_audio:
                cmd = [
                    "ffmpeg", "-y", "-i", raw_mp4,
                    "-t", dur, "-vf", vf,
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-c:a", "aac", "-ar", "48000", "-ac", "2", "-b:a", "192k",
                    norm_mp4,
                ]
            else:
                cmd = [
                    "ffmpeg", "-y", "-i", raw_mp4,
                    "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=48000",
                    "-t", dur, "-vf", vf,
                    "-map", "0:v:0", "-map", "1:a:0",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                    "-c:a", "aac", "-b:a", "192k",
                    norm_mp4,
                ]
        subprocess.run(cmd, check=True)
        concat_entries.append(f"file '{norm_mp4}'")

    with open(concat_list_path, "w", encoding="utf-8") as f:
        f.write("\n".join(concat_entries) + "\n")

    stitched_mp4 = os.path.join(out_dir, f"{ep}_{ep_meta['folder'].split('/', 1)[1]}.mp4")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", concat_list_path, "-c", "copy", stitched_mp4],
        check=True,
    )

    if burn_subs:
        srt_path = os.path.join(repo_root, ep_meta["folder"], f"{ep}_subtitles.srt")
        subbed_mp4 = stitched_mp4.replace(".mp4", "_SUBTITLED.mp4")
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", stitched_mp4,
                "-vf", f"subtitles={srt_path}:force_style='FontSize=14,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,BorderStyle=3,Outline=1,MarginV=38'",
                "-c:v", "libx264", "-crf", "18", "-c:a", "copy", subbed_mp4,
            ],
            check=True,
        )
        print(f"[{ep}] Exported subtitled master -> {subbed_mp4}")
    else:
        print(f"[{ep}] Exported master -> {stitched_mp4}")
    return True


def main():
    ap = argparse.ArgumentParser(description="Stitch rendered shot MP4s into full 1080x1920 9:16 episodes.")
    ap.add_argument("--ep", help="Single episode code (e.g. EP01)")
    ap.add_argument("--all", action="store_true", help="Assemble all available episodes EP01..EP16")
    ap.add_argument("--burn-subs", action="store_true", help="Also export burned-in Khmer+English subtitled MP4")
    args = ap.parse_args()

    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    with open(os.path.join(repo_root, "MASTER_SHOT_LIST.json"), "r", encoding="utf-8") as f:
        master = json.load(f)

    targets = master["episodes"]
    if args.ep:
        targets = [e for e in targets if e["episode"].upper() == args.ep.upper()]
        if not targets:
            sys.exit(f"Episode not found: {args.ep}")
    elif not args.all:
        ap.print_help()
        return

    for ep_meta in targets:
        ep_shots = [s for s in master["shots"] if s["episode"] == ep_meta["episode"]]
        assemble_episode(ep_meta, ep_shots, repo_root, burn_subs=args.burn_subs)


if __name__ == "__main__":
    main()
