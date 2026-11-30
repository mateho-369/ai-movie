#!/usr/bin/env python3
"""
Query any shot or episode's Pure-Reference Veo 3.1 payload for Google Flow.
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
        print("=" * 78)
        print(f"{s['shot_id']} | {s['beat_type']} | {s['duration_sec']}s | {s['recommended_veo_model']}")
        print("Attach Ingredients (<=3):")
        for ing in s["ingredients"]:
            print(f"  - {ing['flow_tag']} -> {ing['path']}")
        if s.get("optional_prop_or_vehicle_upgrade"):
            opt = s["optional_prop_or_vehicle_upgrade"]
            print(f"  - [Optional Vehicle/Prop Slot]: {opt['flow_tag']} -> {opt['path']} ({opt['status']})")
        print("-" * 78)
        print(s["google_flow_prompt"])
        print()


if __name__ == "__main__":
    main()
