#!/usr/bin/env python3
"""
Query any shot or episode's Pure-Reference Gemini Omni 1.2 Flash payload for Google Flow.
Usage:
  python3 video_pipeline/query_shot_payload.py EP01_SH01
  python3 video_pipeline/query_shot_payload.py EP01
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MASTER = json.loads((ROOT / "MASTER_SHOT_LIST.json").read_text(encoding="utf-8"))


def main():
    target = sys.argv[1].upper() if len(sys.argv) > 1 else "EP01_SH01"
    matches = [
        s for s in MASTER["shots"]
        if s["shot_id"].upper() == target or s["episode"].upper() == target
    ]
    if not matches:
        print(f"No shots found matching '{target}'", file=sys.stderr)
        sys.exit(1)

    for s in matches:
        print("=" * 82)
        print(
            f"{s['shot_id']} | {s['beat_type']} | {s['duration_sec']}s | "
            f"Omni 720p={s['credits_omni_720p']}cr | 360p Draft={s['credits_omni_360p_draft']}cr"
        )
        print(f"Voice Lock: {s['locked_voice_tag']} ({s['voice_style']})")
        print(f"Attach Ingredients ({s['ingredients_count']}/10):")
        for ing in s["ingredients"]:
            print(f"  - {ing['flow_tag']} -> {ing['path']}")
        print("-" * 82)
        print(s["google_flow_prompt"])
        print(f"\n[Talk-to-Edit Polish]: {s['omni_talk_to_edit_fix']}\n")


if __name__ == "__main__":
    main()
