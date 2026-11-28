#!/usr/bin/env python3
"""
CLI helper for AI Video Agents & automation scripts reading this GitHub repository.
Examples:
  python3 video_pipeline/query_shot_payload.py --shot EP06_SC01_SH03
  python3 video_pipeline/query_shot_payload.py --ep EP01
  python3 video_pipeline/query_shot_payload.py --export-jsonl veo3 --out renders/veo3_jobs.jsonl
  python3 video_pipeline/query_shot_payload.py --export-jsonl kling --out renders/kling_jobs.jsonl
  python3 video_pipeline/query_shot_payload.py --export-jsonl tts --out renders/tts_jobs.jsonl
"""
import argparse
import json
import os
import sys


def main():
    ap = argparse.ArgumentParser(description="Query or export AI Video + Talking prompts from MASTER_SHOT_LIST.json")
    ap.add_argument("--shot", help="Single shot ID (e.g. EP06_SC01_SH03)")
    ap.add_argument("--ep", help="Episode code (e.g. EP01 .. EP16)")
    ap.add_argument("--export-jsonl", choices=["veo3", "kling", "tts"], help="Export batch JSONL for all 144 shots")
    ap.add_argument("--out", help="Output path for --export-jsonl (defaults to stdout)")
    args = ap.parse_args()

    repo_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    with open(os.path.join(repo_root, "MASTER_SHOT_LIST.json"), "r", encoding="utf-8") as f:
        master = json.load(f)

    shots = master["shots"]
    if args.shot:
        matches = [s for s in shots if s["shot_id"].upper() == args.shot.upper()]
        if not matches:
            sys.exit(f"Shot not found: {args.shot}")
        print(json.dumps(matches[0], ensure_ascii=False, indent=2))
        return

    if args.ep:
        matches = [s for s in shots if s["episode"].upper() == args.ep.upper()]
        if not matches:
            sys.exit(f"Episode not found: {args.ep}")
        print(json.dumps(matches, ensure_ascii=False, indent=2))
        return

    if args.export_jsonl:
        lines = []
        for s in shots:
            if args.export_jsonl == "veo3":
                rec = {
                    "shot_id": s["shot_id"],
                    "episode": s["episode"],
                    "image": s["keyframe_file"],
                    "aspect_ratio": "9:16",
                    "duration_sec": s["kling_seedance_params"]["duration_sec"],
                    "lip_sync_mode": s["lip_sync_mode"],
                    "prompt": s["veo3_native_talking_prompt"],
                }
            elif args.export_jsonl == "kling":
                rec = {
                    "shot_id": s["shot_id"],
                    "episode": s["episode"],
                    "visual_prompt": s["i2v_visual_prompt"],
                    **s["kling_seedance_params"],
                }
            else:
                rec = {
                    "shot_id": s["shot_id"],
                    "episode": s["episode"],
                    "lip_sync_mode": s["lip_sync_mode"],
                    "voice_id": s["voice_id"],
                    "voice_delivery": s["voice_delivery"],
                    "speaker": s["speaker"],
                    "text_km": s["dialogue_km"],
                    "text_en": s["dialogue_en"],
                    "duration_target_sec": s["duration_sec"],
                }
            lines.append(json.dumps(rec, ensure_ascii=False))

        payload = "\n".join(lines) + "\n"
        if args.out:
            os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
            with open(args.out, "w", encoding="utf-8") as f:
                f.write(payload)
            print(f"Wrote {len(lines)} {args.export_jsonl} jobs to {args.out}")
        else:
            sys.stdout.write(payload)
        return

    ap.print_help()


if __name__ == "__main__":
    main()
