# 🎬 AGENTS.md — AI Video Generation Agent Protocol for `SECOND CHOICE (ជម្រើសទីពីរ)`

Welcome, AI Video Agent! This repository is pre-engineered from top to bottom so you can generate a **broadcast-quality, 100% continuity-locked, lip-synced 16-Episode Vertical `9:16` K-Drama Movie Series** with zero guesswork.

---

## 1. Read Order Before Generating Any Video Clip

1. **`STORY_BIBLE.md`** — Locked visual style, character face/hair/outfit sheets (`CHAR_01`–`CHAR_06` across `2018`, `2024`, `2026`), architectural location locks (`LOC_01`–`LOC_10`), recurring prop states (`PROP_01`–`PROP_10`), and 180-degree camera axes.
2. **`VOICE_AND_LIPSYNC_BIBLE.md`** — Character voice cast profiles (`VOICE_01`–`VOICE_06`), pitch/timbre/emotion rules, and **Lip-Sync vs Voiceover separation rules**.
3. **`MASTER_SHOT_LIST.json`** — Single source of truth containing all **144 chronological shots (`#001` → `#144`)** across `EP01`–`EP16`, including:
   - `keyframe_file` (`768×1376` `9:16` starting image plate — **ALWAYS** pass this as your Image-to-Video start frame!)
   - `lip_sync_mode` (`"ON_CAMERA_SPEAKING"` | `"VOICEOVER_LIPS_CLOSED"` | `"NO_SPEECH_AMBIENT"`)
   - `voice_id`, `voice_delivery`, `dialogue_km`, `dialogue_en`
   - `i2v_visual_prompt` (pure visual motion + micro-acting + lens physics for Kling / Seedance / Runway / Hailuo)
   - `veo3_native_talking_prompt` (single-pass Video + Spoken Dialogue + Foley prompt for Veo 3 / Sora 2 / Kling Audio)
   - `kling_seedance_params` (structured camera vectors, motion intensity `2–5`, CFG lock, negative motion guard)
4. **Per-Episode Packages (`series/EP01_...` → `series/EP16_...`):**
   - `EPXX_video_prompts.json` & `EPXX_video_prompts.md` — Ready-to-run video & talking prompts for the 9 shots of that episode.
   - `EPXX_subtitles.srt` — Pre-timed bilingual Khmer + English subtitles ready for FFmpeg / CapCut / Premiere.

---

## 2. The 6 Golden Rules for Maximum AI Video Quality ("Zero Drift, Perfect Talk")

### Rule 1 — ALWAYS Generate Image-to-Video (`I2V`) from `keyframe_file`
Never generate raw Text-to-Video (`T2V`) from scratch. Every `series/EPXX_.../shots/EPXX_SCXX_SHXX.png` keyframe is already 12-point QC-verified for face identity, era-accurate hair, outfit, height ratio, prop state, and Phnom Penh architecture.
- Attach `keyframe_file` as `image_start` (first frame).
- If your engine supports multi-reference character ingredients (e.g., **Seedance 2.0**, **Kling Elements**, **Veo Ingredients**, **Vidu Reference**), also attach the paths in `references_used` (`/characters/...` + `/locations/...`).

### Rule 2 — OBEY `lip_sync_mode` Strictly (Prevents Wrong Mouth Movement!)
The #1 flaw in AI story movies is characters moving their mouths during internal narration (`VO`), or staying stone-lipped during spoken lines. Check `lip_sync_mode` on every shot:
- **`ON_CAMERA_SPEAKING`:** Animate natural, subtle lip and jaw articulation on **ONLY** the named `on_screen_speaker` matching the dialogue line. Listening characters in two-shots keep their lips closed and react with eyes/head nods.
- **`VOICEOVER_LIPS_CLOSED`:** The audio line is internal narration (`MATHARO (VO)`) or silent thought (`(THOUGHT)`). **Keep every character's mouth gently closed on video!** Express emotion purely through eye micro-movements, blinking, breathing, and body posture, then layer the narrator TTS track over the clip.
- **`NO_SPEECH_AMBIENT`:** Pure visual action / architectural establishing shot. Ambient foley + musical score only.

### Rule 3 — Keep Motion Intensity Disciplined (`2/10` to `5/10`)
High AI motion sliders (`>6/10`) cause facial morphing, extra fingers, and warped props. Use the exact `motion_intensity_1_to_10` value in `kling_seedance_params`:
- `CU` / `ECU` / `MACRO` / `GRAPHIC` shots → **Motion `2–3 / 10`** (micro-expressions, natural blink once per 3.5s, subtle breathing, shallow DOF rack).
- `MS` / `MCU` / `OTS` dialogue shots → **Motion `3–4 / 10`** (natural speaking gestures, gentle hair/rain physics, slow dolly push).
- `WS` / `MFS` walking or rain-run shots → **Motion `4–5 / 10`** (smooth steady tracking, clean footstep cadence).

### Rule 4 — Respect Two-Speaker Turn-Taking in Multi-Character Shots
Six shots feature rapid back-and-forth exchanges (`ANEYA & MATHARO`, `ANEYA & SREYMOM`, `SREYMOM & VUTHY`). Split the 5-second clip cleanly: Speaker A speaks in `0.0s–2.4s`, Speaker B responds in `2.5s–4.8s` (exact split cues are written inside `veo3_native_talking_prompt`).

### Rule 5 — Preserve Color-Arc & Sound Atmosphere
Match foley and color grade to the episode's `mood`:
- `EP01` (`2018`): Warm nostalgic amber gold, distant school bell, soft breeze, quiet footsteps on terrazzo stairs.
- `EP02`–`EP04` (`2024` Romance): Warm violet RGB / golden street string-lights, gentle rain pattering on black umbrella, ice clinking in boba cups.
- `EP05`–`EP06` (`2024` Betrayal): Cold desaturated steel gray-blue, heavy rainstorm downpour, distant low thunder, muffled heartbreak piano.
- `EP07`–`EP11` (`2025–2026` Rebuild & Trials): Crisp black-and-teal modern contrast, arena crowd roar, mechanical keyboard clicks, night neon rain.
- `EP12`–`EP16` (`2026` Full Circle & Finale): Return to warm 5:00 PM golden hour halation, warm sun-shower rain, soaring acoustic piano & strings.

### Rule 6 — Automated CLI Query & FFmpeg Episode Assembly
Use the built-in CLI tools in `video_pipeline/`:
```bash
# Inspect any shot or episode's complete AI Video + Talking JSON payload:
python3 video_pipeline/query_shot_payload.py --shot EP06_SC01_SH03
python3 video_pipeline/query_shot_payload.py --ep EP01

# Export batch JSONL jobs for Veo 3, Kling/Seedance, or TTS voice synthesis:
python3 video_pipeline/query_shot_payload.py --export-jsonl veo3 --out renders/veo3_jobs.jsonl
python3 video_pipeline/query_shot_payload.py --export-jsonl tts  --out renders/tts_jobs.jsonl

# Assemble rendered clips + TTS audio + burned-in Khmer/English subtitles into 1080x1920 MP4 episodes:
python3 video_pipeline/assemble_episodes_ffmpeg.py --ep EP01
```
