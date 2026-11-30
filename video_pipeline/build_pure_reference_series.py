#!/usr/bin/env python3
"""
Master Pure-Reference Series Compiler & Real-Human Prompt Validator (v3.0 — Gemini Omni 1.2 Flash)
Builds all 24 Viral Micro-Drama Episodes (144 Omni 1.2 Flash Real-Human Prompts),
Locked Character Voice Profiles, Reference Catalogs, Subtitles, and Credit Estimates.
"""
import json
import re
import shutil
from pathlib import Path

from reference_catalog_data import (
    CHARACTER_REFS,
    LOCATION_REFS,
    OFFICIAL_POSTER_SPEC,
    PROP_REFS,
    VEHICLE_REFS,
)
from omni_episodes_act1 import OMNI_EPISODES_ACT1
from omni_episodes_act2 import OMNI_EPISODES_ACT2
from omni_episodes_act3 import OMNI_EPISODES_ACT3

ROOT = Path(__file__).resolve().parent.parent

ALL_REFS = CHARACTER_REFS + LOCATION_REFS + VEHICLE_REFS + PROP_REFS
TAG_TO_REF = {r["flow_tag"]: r for r in ALL_REFS}

VOICE_PROFILES = {
    "Matharo": {
        "voice_tag": "@Voice_Matharo",
        "flow_preset_hint": "Warm Grounded Young Adult Male (Natural Tenor-Baritone, 1.0x Conversational Pace)",
        "character_lock": "Create Flow Character 'Matharo' -> Select Voice: Warm natural young male voice -> Preview & Add to character",
    },
    "Aneya": {
        "voice_tag": "@Voice_Aneya",
        "flow_preset_hint": "Clear Expressive Young Adult Female (Natural Mid-Alto, 1.0x Conversational Pace)",
        "character_lock": "Create Flow Character 'Aneya' -> Select Voice: Clear warm young female voice -> Preview & Add to character",
    },
    "Piseth": {
        "voice_tag": "@Voice_Piseth",
        "flow_preset_hint": "Smooth Confident Low Baritone (Upper-Class Crisp Delivery)",
        "character_lock": "Create Flow Character 'Piseth' -> Select Voice: Smooth confident male baritone -> Add to character",
    },
    "Vuthy": {
        "voice_tag": "@Voice_Vuthy",
        "flow_preset_hint": "Energetic Friendly Young Male Tenor (Upbeat Best-Friend Cadence)",
        "character_lock": "Create Flow Character 'Vuthy' -> Select Voice: Lively friendly male tenor -> Add to character",
    },
    "Chariya": {
        "voice_tag": "@Voice_Chariya",
        "flow_preset_hint": "Crisp Candid Young Female Alto (Direct Best-Friend Delivery)",
        "character_lock": "Create Flow Character 'Chariya' -> Select Voice: Crisp direct female voice -> Add to character",
    },
    "Sreymom": {
        "voice_tag": "@Voice_Sreymom",
        "flow_preset_hint": "Poised Confident Female Mezzo (Sharp Pro Manager Tone)",
        "character_lock": "Create Flow Character 'Sreymom' -> Select Voice: Poised confident female mezzo -> Add to character",
    },
}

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

BANNED_OMNI_ANTI_PATTERNS = [
    r"\b35mm\b",
    r"\b50mm\b",
    r"\b85mm\b",
    r"\bf/1\.",
    r"\bISO\b",
    r'"',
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


def resolve_speaker_tag(speaker_raw: str, ingredients: list[str]) -> tuple[str, str]:
    base_name = speaker_raw.replace("(VO)", "").strip()
    for ing in ingredients:
        if ing.lower().startswith(f"@{base_name.lower()}"):
            return base_name, ing
    return base_name, base_name


def build_omni_human_prompt(ep_num: int, idx: int, shot: dict) -> tuple[str, str]:
    """
    Constructs an official-spec Gemini Omni 1.2 Flash Real-Human Camera prompt:
      1. Real-world candid camera optics (subtle breathing drift, shallow depth of field, zero mm/f-stop numbers)
      2. Affirmative subject & location locking (zero negative visual nouns that Omni 1.2 acts out)
      3. Biological human skin micro-texture, pores, subtle asymmetry, blinks & involuntary micro-motion
      4. Official Google Omni 1.2 speech syntax: unquoted text after a colon (prevents burned-in text!)
      5. Explicit Sound design + 'No music. In a single continuous shot.'
    """
    speaker_raw = shot["speaker"]
    dialogue_clean = shot["dialogue"].replace('"', "").strip()
    base_char, speaker_tag = resolve_speaker_tag(speaker_raw, shot["ingredients"])

    if "(VO)" in speaker_raw:
        speech_clause = f"In a {shot['voice_style']}, narrator {base_char} says: {dialogue_clean}"
    else:
        speech_clause = f"In a {shot['voice_style']}, {speaker_tag} says: {dialogue_clean}"

    prompt = (
        f"Vertical 9:16 real-camera footage. "
        f"{shot['only_subjects']}. "
        f"{shot['camera']}, subtle sensor grain, {shot['human_realism']}. "
        f"{shot['action']} "
        f"{speech_clause} "
        f"Sound design: {shot['sfx']}. No music. Single continuous shot."
    )

    for pat in BANNED_SLOW_PATTERNS:
        if re.search(pat, prompt, flags=re.IGNORECASE):
            raise ValueError(f"BANNED SLOW WORD '{pat}' found in EP{ep_num:02d}_SH{idx:02d}: {prompt}")

    for pat in BANNED_OMNI_ANTI_PATTERNS:
        if re.search(pat, prompt):
            raise ValueError(f"BANNED OMNI ANTI-PATTERN '{pat}' found in EP{ep_num:02d}_SH{idx:02d}: {prompt}")

    word_count = len(prompt.split())
    assert 55 <= word_count <= 135, f"Prompt word count {word_count} outside Omni sweet spot in EP{ep_num:02d}_SH{idx:02d}"

    talk_to_edit = (
        "Keep the characters, voices, dialogue, and blocking identical. "
        "Make skin texture raw and unretouched with visible pores, natural blinks, and authentic handheld camera lighting."
    )
    return prompt, talk_to_edit


def main():
    episodes = OMNI_EPISODES_ACT1 + OMNI_EPISODES_ACT2 + OMNI_EPISODES_ACT3
    assert len(episodes) == 24, f"Expected 24 episodes, got {len(episodes)}"

    refs_dir = ROOT / "references"
    refs_dir.mkdir(exist_ok=True)

    ready_count = 0
    for r in ALL_REFS:
        full_p = ROOT / r["path"]
        assert full_p.exists(), f"Missing reference file: {r['path']}"
        r["status"] = "READY"
        ready_count += 1

    assert (ROOT / OFFICIAL_POSTER_SPEC["path"]).exists(), "Missing official poster!"
    OFFICIAL_POSTER_SPEC["status"] = "READY"
    ready_count += 1

    catalog_payload = {
        "project": "SECOND CHOICE (ជម្រើសទីពីរ)",
        "architecture": "Pure-Reference Gemini Omni 1.2 Flash Real-Human Engine v3.0 (24 Viral Episodes)",
        "summary_counts": {
            "characters_and_outfits_total": len(CHARACTER_REFS),
            "locations_total": len(LOCATION_REFS),
            "vehicles_total": len(VEHICLE_REFS),
            "props_total": len(PROP_REFS),
            "official_poster": 1,
            "total_world_assets": len(ALL_REFS) + 1,
            "ready_on_disk_now": ready_count,
            "queued_next_turns": 0,
        },
        "voice_profiles": VOICE_PROFILES,
        "characters": CHARACTER_REFS,
        "locations": LOCATION_REFS,
        "vehicles": VEHICLE_REFS,
        "props": PROP_REFS,
        "official_poster": OFFICIAL_POSTER_SPEC,
    }
    (refs_dir / "REFERENCE_CATALOG.json").write_text(
        json.dumps(catalog_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    (refs_dir / "ASSET_GENERATION_QUEUE.json").write_text(
        json.dumps(
            {
                "note": "All 41/41 world reference plates + official poster are 100% READY on disk.",
                "remaining_queued_assets": [],
            },
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    # Clean old series/EP* directories so no stale 16-episode folders remain
    series_dir = ROOT / "series"
    series_dir.mkdir(exist_ok=True)
    for child in series_dir.iterdir():
        if child.is_dir() and child.name.startswith("EP"):
            shutil.rmtree(child)

    all_master_shots = []
    ep_summaries = []
    total_series_sec = 0
    total_omni_360_credits = 0
    total_omni_720_credits = 0
    total_smart_hybrid_credits = 0

    for ep in episodes:
        ep_num = ep["ep_num"]
        ep_code = f"EP{ep_num:02d}"
        ep_dir = series_dir / ep["slug"]
        ep_dir.mkdir(parents=True, exist_ok=True)

        shots_out = []
        t_cursor = 0.0
        srt_blocks = []
        ep_360 = 0
        ep_720 = 0
        ep_hybrid = 0
        ep_lite_count = 0
        ep_omni_count = 0

        assert len(ep["shots"]) == 6, f"{ep_code} must have 6 viral cuts, got {len(ep['shots'])}"

        for idx, sh in enumerate(ep["shots"], start=1):
            ings = list(sh["ingredients"])
            assert 1 <= len(ings) <= 6, f"{ep_code}_SH{idx:02d} has {len(ings)} ingredients (keep 1..6)"

            resolved_ings = []
            for tag in ings:
                assert tag in TAG_TO_REF, f"Unknown tag {tag} in {ep_code}_SH{idx:02d}"
                ref_obj = TAG_TO_REF[tag]
                resolved_ings.append(
                    {
                        "flow_tag": tag,
                        "id": ref_obj["id"],
                        "name": ref_obj["name"],
                        "path": ref_obj["path"],
                    }
                )

            flow_prompt, talk_to_edit = build_omni_human_prompt(ep_num, idx, sh)
            dur = int(sh["dur"])
            assert 4 <= dur <= 10, f"Keep {ep_code}_SH{idx:02d} in 4..10s single-rate Omni zone"
            t_start = t_cursor
            t_end = t_cursor + dur
            t_cursor = t_end

            cr_360 = dur * 1
            cr_720 = dur * 3
            if sh["model_tier"] == "Lite":
                cr_hyb = 10
                rec_model = "Omni 1.2 Flash (or Veo 3.1 - Lite 10cr)"
                ep_lite_count += 1
            else:
                cr_hyb = cr_720
                rec_model = "Omni 1.2 Flash (720p -> 1080p Free)"
                ep_omni_count += 1

            ep_360 += cr_360
            ep_720 += cr_720
            ep_hybrid += cr_hyb

            base_char, _ = resolve_speaker_tag(sh["speaker"], ings)
            voice_info = VOICE_PROFILES.get(base_char, {})

            shot_id = f"{ep_code}_SH{idx:02d}"
            shot_record = {
                "shot_id": shot_id,
                "episode": ep_code,
                "episode_title": ep["title"],
                "shot_number": idx,
                "duration_sec": dur,
                "time_window": f"{int(t_start):02d}s - {int(t_end):02d}s",
                "primary_model": "Omni 1.2 Flash",
                "recommended_veo_model": rec_model,
                "credits_omni_360p_draft": cr_360,
                "credits_omni_720p": cr_720,
                "credits_smart_hybrid": cr_hyb,
                "credits_lite": cr_360,
                "credits_fast": cr_720,
                "credits_recommended_hybrid": cr_hyb,
                "beat_type": sh["beat_type"],
                "era": ep["era"],
                "ingredients_count": len(resolved_ings),
                "ingredients": resolved_ings,
                "locked_voice_tag": voice_info.get("voice_tag", ""),
                "voice_style": sh["voice_style"],
                "camera": sh["camera"],
                "subject_count_lock": sh["only_subjects"],
                "human_realism_cues": sh["human_realism"],
                "action_1x": sh["action"],
                "speaker": sh["speaker"],
                "dialogue": sh["dialogue"],
                "sfx": sh["sfx"],
                "google_flow_prompt": flow_prompt,
                "omni_talk_to_edit_fix": talk_to_edit,
                "prompt_word_count": len(flow_prompt.split()),
            }
            shots_out.append(shot_record)
            all_master_shots.append(shot_record)

            srt_blocks.append(
                f"{idx}\n"
                f"{format_srt_ts(t_start + 0.15)} --> {format_srt_ts(t_end - 0.15)}\n"
                f"{sh['speaker']}: {sh['dialogue']}\n"
            )

        ep_sec = int(t_cursor)
        total_series_sec += ep_sec
        total_omni_360_credits += ep_360
        total_omni_720_credits += ep_720
        total_smart_hybrid_credits += ep_hybrid

        ep_summary = {
            "episode": ep_code,
            "slug": ep["slug"],
            "title": ep["title"],
            "khmer_title": ep["khmer_title"],
            "era": ep["era"],
            "hook_summary": ep["hook_summary"],
            "shot_count": len(shots_out),
            "duration_sec": ep_sec,
            "credits_omni_360p_draft": ep_360,
            "credits_smart_hybrid": ep_hybrid,
            "credits_omni_720p": ep_720,
            "credits_all_lite": ep_360,
            "credits_hybrid_recommended": ep_hybrid,
            "credits_all_fast": ep_720,
            "lite_shots": ep_lite_count,
            "omni_shots": ep_omni_count,
        }
        ep_summaries.append(ep_summary)

        ep_json = {
            **ep_summary,
            "workflow_mode": "Google Flow -> Omni 1.2 Flash -> Ingredients to Video (up to 10 refs + Voice Lock) -> Portrait 9:16 -> x1 Output",
            "human_realism_engine": "v3.0 (Unretouched Skin Pores + Natural Blinks + Subtle Handheld Drift + Unquoted Colon Dialogue + 1s Precision)",
            "shots": shots_out,
        }
        (ep_dir / f"{ep_code}_episode_file.json").write_text(
            json.dumps(ep_json, indent=2, ensure_ascii=False), encoding="utf-8"
        )
        (ep_dir / f"{ep_code}_subtitles.srt").write_text("\n".join(srt_blocks), encoding="utf-8")

        unique_ep_ings = {}
        for s in shots_out:
            for ing in s["ingredients"]:
                unique_ep_ings[ing["flow_tag"]] = ing

        md_lines = [
            f"# 🎬 {ep_code} — {ep['title']} ({ep['khmer_title']}) · Omni 1.2 Flash v3.0",
            "",
            f"- **Era:** {ep['era']}",
            f"- **Viral Micro-Drama Format:** `{len(shots_out)}` crisp cuts (`{ep_sec}s` golden TikTok/ReelShort retention length)",
            f"- **Google Flow Settings:** `Video` · Model: **`Omni 1.2 Flash`** · `Ingredients to Video` · `Portrait (9:16)` · `x1` Output",
            f"- **Credit Cost (`{ep_code}`):** `360p` Draft = **`{ep_360}` credits** | Smart Hybrid = **`{ep_hybrid}` credits** | Full `Omni 720p -> 1080p` = **`{ep_720}` credits**",
            f"- **Story Hook:** {ep['hook_summary']}",
            "",
            "---",
            "",
            "## 📦 Step 0 — Attach Only These Clean Reference Plates Into Your Flow Project",
            "",
            "| Flow Tag | Reference File (Upload to Flow) | Role in Omni 1.2 Flash |",
            "| :--- | :--- | :--- |",
        ]
        for tag, info in unique_ep_ings.items():
            md_lines.append(f"| `{tag}` | `{info['path']}` | Clean head-to-toe / empty 9:16 plate (0 extra people) |")

        md_lines.extend(
            [
                "",
                "---",
                "",
                "## 🚀 Step-by-Step Omni 1.2 Flash Real-Human Prompts (`Shot 1` → `Shot 6`)",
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
                    f"- **Attach Ingredients (`{s['ingredients_count']}/10`):** {ing_badges}",
                    f"- **Locked Character Voice:** `{s['locked_voice_tag']}` (*{s['voice_style']}*)",
                    f"- **Model & Duration:** **`Omni 1.2 Flash`** · Set clip duration to **`{s['duration_sec']}s`** (`720p` = `{s['credits_omni_720p']}` cr | `360p` draft = `{s['credits_omni_360p_draft']}` cr)",
                    f"- **Spoken Line (`1.0x` Natural Human Pace):** **{s['speaker']}:** *\"{s['dialogue']}\"*",
                    "",
                    "```text",
                    s["google_flow_prompt"],
                    "```",
                    f"- **🔧 Optional Talk-to-Edit Polish (if needed):** `{s['omni_talk_to_edit_fix']}`",
                    "",
                ]
            )

        flow_md_text = "\n".join(md_lines)
        (ep_dir / f"{ep_code}_flow_prompts.md").write_text(flow_md_text, encoding="utf-8")
        (ep_dir / f"{ep_code}_episode_file.md").write_text(flow_md_text, encoding="utf-8")

        script_lines = [
            f"# {ep_code}: {ep['title']} ({ep['khmer_title']}) — Director's Script (Omni 1.2 Flash v3.0)",
            "",
            f"**Era:** {ep['era']}  ",
            f"**Runtime:** `{ep_sec}s` (`{len(shots_out)}` cuts, real-human camera & micro-expression direction)  ",
            f"**Synopsis:** {ep['hook_summary']}",
            "",
            "---",
            "",
        ]
        for s in shots_out:
            script_lines.extend(
                [
                    f"### {s['shot_id']} ({s['time_window']} · {s['duration_sec']}s) — {s['beat_type']}",
                    f"- **Refs ({s['ingredients_count']}):** {', '.join(i['flow_tag'] for i in s['ingredients'])}",
                    f"- **Camera:** {s['camera']}",
                    f"- **Human Realism:** {s['human_realism_cues']}",
                    f"- **Action:** {s['action_1x']}",
                    f"- **{s['speaker']} ({s['locked_voice_tag']}):** \"{s['dialogue']}\"",
                    "",
                ]
            )
        (ep_dir / "script.md").write_text("\n".join(script_lines), encoding="utf-8")

    master_payload = {
        "project": "SECOND CHOICE (ជម្រើសទីពីរ)",
        "architecture": "Pure-Reference Gemini Omni 1.2 Flash Real-Human Engine v3.0 (24 Viral Micro-Episodes)",
        "primary_model": "Gemini Omni 1.2 Flash (Google Flow)",
        "total_episodes": len(episodes),
        "total_shots": len(all_master_shots),
        "total_runtime_sec": total_series_sec,
        "total_runtime_min": round(total_series_sec / 60.0, 2),
        "credit_estimates": {
            "omni_360p_draft_all_credits": total_omni_360_credits,
            "smart_hybrid_omni_plus_lite_credits": total_smart_hybrid_credits,
            "omni_720p_to_1080p_all_credits": total_omni_720_credits,
            "all_veo_3_1_lite_credits": total_omni_360_credits,
            "hybrid_recommended_credits": total_smart_hybrid_credits,
            "all_veo_3_1_fast_credits": total_omni_720_credits,
        },
        "voice_profiles": VOICE_PROFILES,
        "episodes": ep_summaries,
        "shots": all_master_shots,
    }
    (ROOT / "MASTER_SHOT_LIST.json").write_text(
        json.dumps(master_payload, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    master_md = [
        "# 📋 MASTER SHOT LIST — SECOND CHOICE (ជម្រើសទីពីរ) · Omni 1.2 Flash Real-Human v3.0",
        "",
        "- **Primary Engine:** **`Gemini Omni 1.2 Flash`** in Google Flow (`Ingredients to Video` · up to `10` refs + `5` Character Voices · `1s` precision)",
        f"- **Total Viral Micro-Episodes:** **`{len(episodes)}` Episodes** (`6` cuts/episode = **`{len(all_master_shots)}` Total Cuts**)",
        f"- **Total Series Runtime:** `{total_series_sec}s` (`{total_series_sec / 60:.1f} minutes` of real-human vertical cinema)",
        f"- **Total Credits Across All 24 Episodes:** `{total_omni_360_credits}` (`360p` Lightning Draft) · **`{total_smart_hybrid_credits}` (`Smart Hybrid`)** · **`{total_omni_720_credits}` (`100% Omni 1.2 Flash 720p -> Free 1080p`)**",
        "",
        "| Shot ID | Dur | Credits (`720p`) | Ingredients (`<=5`) | Beat | Spoken Line (`1.0x` Natural Pace) |",
        "| :--- | :---: | :---: | :--- | :--- | :--- |",
    ]
    for s in all_master_shots:
        ings_str = ", ".join(f"`{i['flow_tag']}`" for i in s["ingredients"])
        master_md.append(
            f"| `{s['shot_id']}` | `{s['duration_sec']}s` | `{s['credits_omni_720p']} cr` | {ings_str} | {s['beat_type']} | **{s['speaker']}:** {s['dialogue']} |"
        )
    (ROOT / "MASTER_SHOT_LIST.md").write_text("\n".join(master_md), encoding="utf-8")

    print(
        f"SUCCESS v3.0: Compiled {len(episodes)} viral episodes, {len(all_master_shots)} Omni 1.2 Flash real-human shots, "
        f"{total_series_sec}s ({total_series_sec/60:.2f} min), Ready refs={ready_count}/41 | "
        f"360p_Draft={total_omni_360_credits}cr | Smart_Hybrid={total_smart_hybrid_credits}cr | Full_Omni_720p={total_omni_720_credits}cr"
    )


if __name__ == "__main__":
    main()
