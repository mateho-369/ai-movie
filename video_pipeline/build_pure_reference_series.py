#!/usr/bin/env python3
"""
Master Pure-Reference Series Compiler & Anti-Glitch Validator (v2.0)
Builds all 16 High-Dopamine Episodes (128 Veo 3.1 Ingredients-to-Video Prompts),
Reference Catalogs, Subtitles, Master Shot Lists, and Production Budget Estimates.
"""
import json
import os
import re
from pathlib import Path

from reference_catalog_data import (
    CHARACTER_REFS,
    LOCATION_REFS,
    OFFICIAL_POSTER_SPEC,
    PROP_REFS,
    VEHICLE_REFS,
)
from dopamine_episodes_part1 import EPISODES_PART_1
from dopamine_episodes_part2 import EPISODES_PART_2

ROOT = Path(__file__).resolve().parent.parent

ALL_REFS = CHARACTER_REFS + LOCATION_REFS + VEHICLE_REFS + PROP_REFS
TAG_TO_REF = {r["flow_tag"]: r for r in ALL_REFS}

BANNED_SLOW_PATTERNS = [
    r"\bslow\b",
    r"\bslowly\b",
    r"\bslower\b",
    r"\bdreamy\b",
    r"\bunhurried\b",
    r"\blingers\b",
    r"\bbarely audible\b",
    r"\bwhisper\b",
    r"\bwhispers\b",
]


def format_srt_ts(sec: float) -> str:
    ms = int(round(sec * 1000))
    hrs = ms // 3_600_000
    ms %= 3_600_000
    mins = ms // 60_000
    ms %= 60_000
    secs = ms // 1000
    ms %= 1000
    return f"{hrs:02d}:{mins:02d}:{secs:02d},{ms:03d}"


def build_veo_flow_prompt(ep_num: int, idx: int, shot: dict) -> str:
    """
    Constructs a zero-glitch, 1.0x real-time, normal-speech Veo 3.1 Ingredients-to-Video prompt.
    Verified against all 4 Google Flow failure modes:
      1. 'person 2' clone glitch -> Head-to-toe studio refs + explicit SUBJECT COUNT LOCK
      2. 'wrong walk' trajectory -> (that's where the camera is) + camera-relative vector + 1.0x real-time speed
      3. 'slow action / slow talk' -> Zero slow words + brisk physical verbs + 145 WPM normal conversational speech
      4. 'prominent people / audio fail' -> 'fictional original character, no celebrities, no prominent people' + colon speech
    """
    speaker_raw = shot["speaker"]
    dialogue_clean = shot["dialogue"].replace('"', "").strip()

    if "(VO)" in speaker_raw:
        char_name = speaker_raw.replace("(VO)", "").strip()
        speech_clause = (
            f"Off-screen voiceover by {char_name} speaking English at normal lively 1.0x real-life "
            f"conversational speed (145 WPM, crisp natural cadence, never sluggish) says: {dialogue_clean}"
        )
    else:
        speech_clause = (
            f"Live on-camera dialogue with accurate lip-sync — {speaker_raw} speaks English at normal "
            f"brisk 1.0x real-life conversational speed (145 WPM, natural human emotion and lively pacing, "
            f"never speaking at reduced tempo) and says: {dialogue_clean}"
        )

    prompt = (
        f"Vertical 9:16 photorealistic 35mm live-action K-drama cinema set in Phnom Penh "
        f"(fictional original character, no celebrities, no prominent people). "
        f"SUBJECT COUNT LOCK: {shot['subject_lock']}. "
        f"CAMERA & 1.0x REAL-TIME BLOCKING: {shot['camera']}. {shot['action']} "
        f"All body movement, footsteps, hand gestures, and head turns happen at crisp 1.0x real-life human speed "
        f"with natural physics and solid ground contact. "
        f"AUDIO & SPEECH: {speech_clause}. "
        f"Ambient sound: {shot['sfx']}. "
        f"Strictly zero burned-in subtitles, zero on-screen text, zero watermarks, zero extra background people."
    )

    for pat in BANNED_SLOW_PATTERNS:
        if re.search(pat, prompt, flags=re.IGNORECASE):
            raise ValueError(f"BANNED SLOW WORD '{pat}' found in EP{ep_num:02d}_SH{idx:02d}: {prompt}")

    return prompt


def main():
    episodes = EPISODES_PART_1 + EPISODES_PART_2
    assert len(episodes) == 16, f"Expected 16 episodes, got {len(episodes)}"

    # Save Reference Catalog & Generation Queue
    refs_dir = ROOT / "references"
    refs_dir.mkdir(exist_ok=True)

    ready_count = 0
    queued_batch_1 = []
    queued_batch_2 = []

    for r in ALL_REFS:
        full_p = ROOT / r["path"]
        if full_p.exists():
            r["status"] = "READY"
            ready_count += 1
        else:
            if r["status"] == "QUEUED_BATCH_1":
                queued_batch_1.append(r)
            else:
                queued_batch_2.append(r)

    poster_ready = (ROOT / OFFICIAL_POSTER_SPEC["path"]).exists()
    if poster_ready:
        OFFICIAL_POSTER_SPEC["status"] = "READY"
        ready_count += 1

    catalog_payload = {
        "project": "SECOND CHOICE (ជម្រើសទីពីរ)",
        "architecture": "Pure-Reference Ingredients-to-Video v2.0 (Zero Static Scene Keyframes)",
        "summary_counts": {
            "characters_and_outfits_total": len(CHARACTER_REFS),
            "locations_total": len(LOCATION_REFS),
            "vehicles_total": len(VEHICLE_REFS),
            "props_total": len(PROP_REFS),
            "official_poster": 1,
            "total_world_assets": len(ALL_REFS) + 1,
            "ready_on_disk_now": ready_count,
            "queued_next_turns": (len(ALL_REFS) + 1) - ready_count,
        },
        "characters": CHARACTER_REFS,
        "locations": LOCATION_REFS,
        "vehicles": VEHICLE_REFS,
        "props": PROP_REFS,
        "official_poster": OFFICIAL_POSTER_SPEC,
    }
    (refs_dir / "REFERENCE_CATALOG.json").write_text(
        json.dumps(catalog_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    remaining_queue = ([] if poster_ready else [OFFICIAL_POSTER_SPEC]) + queued_batch_1 + queued_batch_2
    (refs_dir / "ASSET_GENERATION_QUEUE.json").write_text(
        json.dumps(
            {
                "note": "Remaining optional auxiliary plates ready to generate in a single next batch if desired.",
                "remaining_queued_assets": remaining_queue,
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # Compile all 16 episodes
    all_master_shots = []
    ep_summaries = []
    total_series_sec = 0
    total_lite_clips = 0
    total_fast_clips = 0

    for ep in episodes:
        ep_num = ep["ep_num"]
        ep_code = f"EP{ep_num:02d}"
        ep_dir = ROOT / "series" / ep["slug"]
        ep_dir.mkdir(parents=True, exist_ok=True)

        # Clean any leftover old markdown files if needed before writing fresh ones
        shots_out = []
        t_cursor = 0.0
        srt_blocks = []
        ep_lite = 0
        ep_fast = 0

        for idx, sh in enumerate(ep["shots"], start=1):
            sh["shot"] = idx  # normalize 1..8
            ings = list(sh["ingredients"])
            opt_tag = sh.get("optional_swap_ingredient")

            # Auto-upgrade Night Market street scenes when @LOC13_NightMarket is READY
            if opt_tag == "@LOC13_NightMarket" and TAG_TO_REF["@LOC13_NightMarket"]["status"] == "READY":
                ings = ["@LOC13_NightMarket" if t == "@LOC05_RainyStreet" else t for t in ings]
                sh["action"] = sh["action"].replace("@LOC05_RainyStreet", "@LOC13_NightMarket")
                opt_tag = None
            elif (
                ep_num == 10
                and idx in (1, 2, 3, 4, 7, 8)
                and TAG_TO_REF["@LOC13_NightMarket"]["status"] == "READY"
            ):
                ings = ["@LOC13_NightMarket" if t == "@LOC05_RainyStreet" else t for t in ings]
                sh["action"] = sh["action"].replace("@LOC05_RainyStreet", "@LOC13_NightMarket")

            # Auto-promote READY Vehicles/Props/Locations into Slot 3 whenever shot has < 3 ingredients!
            if opt_tag and len(ings) < 3 and TAG_TO_REF[opt_tag]["status"] == "READY":
                if opt_tag not in ings:
                    # Insert vehicle/prop right before the location plate so order is [Char, Prop/Veh, Location]
                    ings.insert(len(ings) - 1, opt_tag)
                opt_tag = None

            assert 1 <= len(ings) <= 3, f"{ep_code}_SH{idx:02d} violates <=3 ingredient limit: {ings}"

            resolved_ings = []
            for tag in ings:
                assert tag in TAG_TO_REF, f"Unknown tag {tag} in {ep_code}_SH{idx:02d}"
                ref_obj = TAG_TO_REF[tag]
                assert (ROOT / ref_obj["path"]).exists(), f"Primary ingredient file missing on disk: {ref_obj['path']}"
                resolved_ings.append(
                    {
                        "flow_tag": tag,
                        "id": ref_obj["id"],
                        "name": ref_obj["name"],
                        "path": ref_obj["path"],
                    }
                )

            opt_info = None
            if opt_tag:
                opt_ref = TAG_TO_REF[opt_tag]
                opt_info = {
                    "flow_tag": opt_tag,
                    "id": opt_ref["id"],
                    "name": opt_ref["name"],
                    "path": opt_ref["path"],
                    "status": opt_ref["status"],
                    "swap_rule": (
                        f"Optional alternate Slot-3 reference ({opt_ref['status']}): {opt_tag} -> {opt_ref['path']} "
                        f"(always keep total attached ingredients <= 3)."
                    ),
                }

            flow_prompt = build_veo_flow_prompt(ep_num, idx, sh)
            dur = int(sh["dur"])
            t_start = t_cursor
            t_end = t_cursor + dur
            t_cursor = t_end

            if sh["model_tier"] == "Lite":
                ep_lite += 1
                total_lite_clips += 1
            else:
                ep_fast += 1
                total_fast_clips += 1

            shot_id = f"{ep_code}_SH{idx:02d}"
            shot_record = {
                "shot_id": shot_id,
                "episode": ep_code,
                "episode_title": ep["title"],
                "shot_number": idx,
                "duration_sec": dur,
                "time_window": f"{int(t_start):02d}s - {int(t_end):02d}s",
                "recommended_veo_model": f"Veo 3.1 - {sh['model_tier']}",
                "credits_lite": 10,
                "credits_fast": 20,
                "credits_recommended_hybrid": 10 if sh["model_tier"] == "Lite" else 20,
                "beat_type": sh["beat_type"],
                "era": ep["era"],
                "ingredients_count": len(resolved_ings),
                "ingredients": resolved_ings,
                "optional_prop_or_vehicle_upgrade": opt_info,
                "camera": sh["camera"],
                "subject_count_lock": sh["subject_lock"],
                "action_1x": sh["action"],
                "speaker": sh["speaker"],
                "dialogue": sh["dialogue"],
                "sfx": sh["sfx"],
                "google_flow_prompt": flow_prompt,
            }
            shots_out.append(shot_record)
            all_master_shots.append(shot_record)

            srt_blocks.append(
                f"{idx}\n"
                f"{format_srt_ts(t_start + 0.2)} --> {format_srt_ts(t_end - 0.2)}\n"
                f"{sh['speaker']}: {sh['dialogue']}\n"
            )

        ep_sec = int(t_cursor)
        total_series_sec += ep_sec
        ep_credits_all_lite = len(shots_out) * 10
        ep_credits_hybrid = ep_lite * 10 + ep_fast * 20
        ep_credits_all_fast = len(shots_out) * 20

        ep_summary = {
            "episode": ep_code,
            "slug": ep["slug"],
            "title": ep["title"],
            "khmer_title": ep["khmer_title"],
            "era": ep["era"],
            "hook_summary": ep["hook_summary"],
            "shot_count": len(shots_out),
            "duration_sec": ep_sec,
            "credits_all_lite": ep_credits_all_lite,
            "credits_hybrid_recommended": ep_credits_hybrid,
            "credits_all_fast": ep_credits_all_fast,
            "lite_shots": ep_lite,
            "fast_shots": ep_fast,
        }
        ep_summaries.append(ep_summary)

        # Write EPXX_episode_file.json
        ep_json = {
            **ep_summary,
            "workflow_mode": "Google Flow -> Ingredients to Video -> Portrait 9:16 -> x1 Output",
            "anti_glitch_version": "v2.0 (Full-Body Studio Refs + Subject Lock + 1.0x Physics + 145 WPM Normal Speech)",
            "shots": shots_out,
        }
        (ep_dir / f"{ep_code}_episode_file.json").write_text(
            json.dumps(ep_json, indent=2, ensure_ascii=False), encoding="utf-8"
        )

        # Write EPXX_subtitles.srt
        (ep_dir / f"{ep_code}_subtitles.srt").write_text("\n".join(srt_blocks), encoding="utf-8")

        # Collect unique ingredients needed for this episode
        unique_ep_ings = {}
        for s in shots_out:
            for ing in s["ingredients"]:
                unique_ep_ings[ing["flow_tag"]] = ing

        # Write One-by-One Copy-Paste Guide: EPXX_flow_prompts.md (and sync EPXX_episode_file.md & script.md)
        md_lines = [
            f"# 🎬 {ep_code} — {ep['title']} ({ep['khmer_title']})",
            "",
            f"- **Era:** {ep['era']}",
            f"- **Total Cuts:** `{len(shots_out)}` high-dopamine shots (`{ep_sec}s` crisp TikTok microdrama runtime)",
            f"- **Google Flow Settings:** `Video` · `Ingredients to Video` · `Portrait (9:16)` · `x1` Output",
            f"- **Credit Cost (`{ep_code}`):** All `Lite` = **`{ep_credits_all_lite}` credits** | Recommended `Hybrid` = **`{ep_credits_hybrid}` credits** | All `Fast` = **`{ep_credits_all_fast}` credits**",
            f"- **Story Hook:** {ep['hook_summary']}",
            "",
            "---",
            "",
            "## 📦 Step 0 — Upload Only These Clean Studio/Location References Into Your Flow Project",
            "",
            "| Flow Tag | Reference File (Upload to Flow) | Why It Never Glitches |",
            "| :--- | :--- | :--- |",
        ]
        for tag, info in unique_ep_ings.items():
            md_lines.append(
                f"| `{tag}` | `{info['path']}` | Clean head-to-toe studio / empty 9:16 plate (0 extra people) |"
            )

        md_lines.extend(
            [
                "",
                "---",
                "",
                "## 🚀 Step-by-Step One-by-One Shot Prompts (Copy & Paste Into Google Flow)",
                "",
            ]
        )

        for s in shots_out:
            ing_badges = " + ".join(
                f"`{i['flow_tag']}` (`{i['path'].split('/')[-1]}`)" for i in s["ingredients"]
            )
            md_lines.extend(
                [
                    f"### 🎯 {s['shot_id']} — {s['beat_type']} (`{s['duration_sec']}s` · `{s['time_window']}`)",
                    f"- **Attach Ingredients (`{s['ingredients_count']}/3`):** {ing_badges}",
                ]
            )
            if s["optional_prop_or_vehicle_upgrade"]:
                opt = s["optional_prop_or_vehicle_upgrade"]
                md_lines.append(
                    f"- **Optional Vehicle/Prop Slot:** `{opt['flow_tag']}` (`{opt['path']}`) — *{opt['status']}*"
                )
            md_lines.extend(
                [
                    f"- **Recommended Model:** `{s['recommended_veo_model']}` (`{s['credits_recommended_hybrid']}` credits) · Set clip duration to **`{s['duration_sec']}s`**",
                    f"- **Spoken Line (`1.0x` Normal Speed):** **{s['speaker']}:** *\"{s['dialogue']}\"*",
                    "",
                    "```text",
                    s["google_flow_prompt"],
                    "```",
                    "",
                ]
            )

        flow_md_text = "\n".join(md_lines)
        (ep_dir / f"{ep_code}_flow_prompts.md").write_text(flow_md_text, encoding="utf-8")
        (ep_dir / f"{ep_code}_episode_file.md").write_text(flow_md_text, encoding="utf-8")

        # Concise director's script.md
        script_lines = [
            f"# {ep_code}: {ep['title']} ({ep['khmer_title']}) — Director's Script (High-Dopamine v2.0)",
            "",
            f"**Era:** {ep['era']}  ",
            f"**Runtime:** `{ep_sec}s` (`{len(shots_out)}` cuts, `1.0x` real-time pacing, `145 WPM` natural dialogue)  ",
            f"**Synopsis:** {ep['hook_summary']}",
            "",
            "---",
            "",
        ]
        for s in shots_out:
            script_lines.extend(
                [
                    f"### {s['shot_id']} ({s['time_window']} · {s['duration_sec']}s) — {s['beat_type']}",
                    f"- **Refs:** {', '.join(i['flow_tag'] for i in s['ingredients'])}",
                    f"- **Camera:** {s['camera']}",
                    f"- **Action (1.0x):** {s['action_1x']}",
                    f"- **{s['speaker']}:** \"{s['dialogue']}\"",
                    "",
                ]
            )
        (ep_dir / "script.md").write_text("\n".join(script_lines), encoding="utf-8")

    # Save MASTER_SHOT_LIST.json & MASTER_SHOT_LIST.md
    master_payload = {
        "project": "SECOND CHOICE (ជម្រើសទីពីរ)",
        "architecture": "Pure-Reference Veo 3.1 Ingredients-to-Video v2.0",
        "total_episodes": 16,
        "total_shots": len(all_master_shots),
        "total_runtime_sec": total_series_sec,
        "total_runtime_min": round(total_series_sec / 60.0, 2),
        "credit_estimates": {
            "all_veo_3_1_lite_credits": len(all_master_shots) * 10,
            "hybrid_recommended_credits": total_lite_clips * 10 + total_fast_clips * 20,
            "all_veo_3_1_fast_credits": len(all_master_shots) * 20,
        },
        "episodes": ep_summaries,
        "shots": all_master_shots,
    }
    (ROOT / "MASTER_SHOT_LIST.json").write_text(
        json.dumps(master_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    master_md = [
        "# 📋 MASTER SHOT LIST — SECOND CHOICE (ជម្រើសទីពីរ) · Pure-Reference v2.0",
        "",
        f"- **Architecture:** 100% Pure-Reference (`Ingredients to Video`) — **Zero static scene pictures**",
        f"- **Total Episodes:** `16` | **Total Cuts:** `{len(all_master_shots)}` (`8` cuts/episode)",
        f"- **Total Series Runtime:** `{total_series_sec}s` (`{total_series_sec / 60:.1f} minutes` of zero-filler `1.0x` drama)",
        f"- **Total Credits:** `{len(all_master_shots) * 10}` (`All Lite`) · `{total_lite_clips * 10 + total_fast_clips * 20}` (`Hybrid Recommended`) · `{len(all_master_shots) * 20}` (`All Fast`)",
        "",
        "| Shot ID | Dur | Model | Ingredients (`<=3`) | Beat | Dialogue (`145 WPM` Normal Speed) |",
        "| :--- | :---: | :---: | :--- | :--- | :--- |",
    ]
    for s in all_master_shots:
        ings_str = ", ".join(f"`{i['flow_tag']}`" for i in s["ingredients"])
        master_md.append(
            f"| `{s['shot_id']}` | `{s['duration_sec']}s` | `{s['recommended_veo_model'].replace('Veo 3.1 - ', '')}` | {ings_str} | {s['beat_type']} | **{s['speaker']}:** {s['dialogue']} |"
        )
    (ROOT / "MASTER_SHOT_LIST.md").write_text("\n".join(master_md), encoding="utf-8")

    print(
        f"SUCCESS: Compiled 16 episodes, {len(all_master_shots)} zero-glitch shots, "
        f"{total_series_sec}s ({total_series_sec/60:.2f} min), "
        f"Ready refs={ready_count}/{len(ALL_REFS)+1} | "
        f"Lite={len(all_master_shots)*10}cr | Hybrid={total_lite_clips*10 + total_fast_clips*20}cr | Fast={len(all_master_shots)*20}cr"
    )


if __name__ == "__main__":
    main()
