# 🎬 SECOND CHOICE (ជម្រើសទីពីរ) — 16-Episode Director's Cut (AI Video & Talking Ready)
**Vertical `9:16` Photorealistic 35mm K-Drama Movie Series · Khmer + English · 16 Episodes × 9 Multi-Angle Shots (`144` Keyframes) · Phnom Penh**

A true-story inspired K-Drama cinema series: in 2018 a shy boy climbed an English-school stairwell at 5:00 PM every day just to pass the girl he loved. Six years later he finally won her heart — only to discover he was her **second choice** while she chased a rich rival. Broken in the rain, he rebuilt himself into a national esports champion. When she returned in 2026, she had to earn him back by his rules — proving at last that he is her **only choice**.

---

## 🤖 Turn All 144 Scene Pictures into Moving-Character AI Video + Talking Dialogue
This repository is structured specifically so you can connect any **AI Video Agent** (using **Veo 3**, **Kling 2.6/3.0**, **Seedance 2.0**, **Sora 2**, **Runway Gen-4**, **Hailuo**, or **ElevenLabs + Lip-Sync**) and automatically convert all **144 scene keyframes** into real moving-character cinema clips with synchronized talking!

1. **Copy-Paste Prompt for Your Video AI Agent:** Open **[`PROMPT_FOR_VIDEO_AI_AGENT.md`](./PROMPT_FOR_VIDEO_AI_AGENT.md)** and paste it to your AI Video Agent.
2. **Agent Protocol & Lip-Sync Rules:** **[`AGENTS.md`](./AGENTS.md)** (`CLAUDE.md`) + **[`VOICE_AND_LIPSYNC_BIBLE.md`](./VOICE_AND_LIPSYNC_BIBLE.md)** (`VOICE_01`–`VOICE_06` voice profiles, `ON_CAMERA_SPEAKING` vs `VOICEOVER_LIPS_CLOSED` mouth rules).
3. **Ready-to-Execute Batch Queues (`144` Shots):**
   - `video_pipeline/batch_jobs/veo3_all_144_shots.jsonl` — Single-pass Image-to-Video + Moving Characters + Native Talking + Foley (`Veo 3` / `Sora 2` / `Kling Audio`)
   - `video_pipeline/batch_jobs/kling_seedance_all_144_shots.jsonl` — Image-to-Video Character Motion + Camera Vectors + Lip-Sync flags (`Kling` / `Seedance` / `Runway` / `Hailuo`)
   - `video_pipeline/batch_jobs/tts_dialogue_all_144_shots.jsonl` — Complete 144-shot Khmer + English TTS voice script
4. **Automated FFmpeg Episode Stitcher & Subtitle Burner:**
   ```bash
   python3 video_pipeline/assemble_episodes_ffmpeg.py --all --burn-subs
   ```

---

## ▶️ Watch Live in the `9:16` Cinema Screening Player
Run the zero-dependency screening server:
```bash
python3 cinema_player/server.py
```
Features:
- Full **16-Episode (`144`-Shot)** continuous vertical `9:16` playback with 60fps camera moves, atmospheric particles, **Spoken Dialogue Voice Preview (`🗣️ Voice On`)**, and **1-Click Copy Veo 3 / Kling Prompts**.

---

## 📁 Complete Repository Structure
- `AGENTS.md` / `CLAUDE.md` / `PROMPT_FOR_VIDEO_AI_AGENT.md` — Direct instructions & master prompt for AI Video Agents reading this repo.
- `STORY_BIBLE.md` & `VOICE_AND_LIPSYNC_BIBLE.md` — Locked faces, outfits, props, 180° axes, and vocal cast specs across `2018` / `2024` / `2026`.
- `MASTER_SHOT_LIST.json` & `MASTER_SHOT_LIST.md` — Chronological **144-shot** manifest with `character_movement_arc`, `lip_sync_mode`, `veo3_native_talking_prompt`, `i2v_visual_prompt`, and `kling_seedance_params`.
- `characters/` & `locations/` — Master cast sheets (`10` PNGs) + unpopulated `9:16` Phnom Penh architectural plates (`LOC_01`–`LOC_10`).
- `series/EP01_five_pm_stairs/` … `series/EP16_only_choice_finale/` — 16 complete episode packages, each containing:
  - `shots/EPXX_SCXX_SH01.png` … `SH09.png` (`9` `768×1376` start keyframes)
  - `EPXX_video_prompts.json` & `EPXX_video_prompts.md` (Per-shot Moving-Character I2V + Talking prompts)
  - `EPXX_subtitles.srt` (Pre-timed bilingual Khmer + English subtitles)
  - `EPXX_STORYBOARD.png`, `script.md`, `EPXX_episode_file.md` & `EPXX_episode_file.json`
- `video_pipeline/` — CLI query/exporter (`query_shot_payload.py`), pre-built `.jsonl` batch queues (`batch_jobs/`), and FFmpeg episode assembler (`assemble_episodes_ffmpeg.py`).
