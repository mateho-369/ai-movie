# CLAUDE.md — Repository Entry Point for AI Agents

Please read **[`AGENTS.md`](./AGENTS.md)** first, followed by **[`VOICE_AND_LIPSYNC_BIBLE.md`](./VOICE_AND_LIPSYNC_BIBLE.md)** and **[`STORY_BIBLE.md`](./STORY_BIBLE.md)**.

- **Goal:** Convert all **144 `9:16` scene keyframes** (`series/EP01_.../shots/` → `series/EP16_.../shots/`) into **real moving-character cinema video clips** with accurate lip-sync talking, voiceover narration, foley, and bilingual Khmer + English subtitles.
- **Master Manifest:** [`MASTER_SHOT_LIST.json`](./MASTER_SHOT_LIST.json) (`144` shots × complete `character_movement_arc`, `lip_sync_mode`, `voice_id`, `i2v_visual_prompt`, `veo3_native_talking_prompt`, and `kling_seedance_params`).
- **CLI Tools:** `video_pipeline/query_shot_payload.py` (inspect/export Veo 3, Kling/Seedance, and TTS JSONL jobs) & `video_pipeline/assemble_episodes_ffmpeg.py` (stitch `1080×1920` `9:16` MP4 episodes with `.srt` subtitles).
