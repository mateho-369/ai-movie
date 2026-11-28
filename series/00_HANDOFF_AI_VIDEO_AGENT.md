# 🎬 AI VIDEO AGENT HANDOFF GUIDE (`series/00_HANDOFF_AI_VIDEO_AGENT.md`)

See root **[`AGENTS.md`](../AGENTS.md)**, **[`VOICE_AND_LIPSYNC_BIBLE.md`](../VOICE_AND_LIPSYNC_BIBLE.md)**, and **[`PROMPT_FOR_VIDEO_AI_AGENT.md`](../PROMPT_FOR_VIDEO_AI_AGENT.md)** for full instructions.

## Quick Execution Checklist for All 16 Episodes (`144` Shots)
1. **Input Image (`image_start`):** Always load `series/EPXX_.../shots/EPXX_SCXX_SHXX.png` (`768×1376` `9:16`).
2. **Moving Character Choreography:** Follow `character_movement_arc` inside `EPXX_video_prompts.json` so every character walks, turns, gestures, breathes, and blinks naturally in live action (`motion_intensity_1_to_10: 3–5`, `cfg_scale: 0.50`).
3. **Talking vs. Voiceover Lock (`lip_sync_mode`):**
   - `ON_CAMERA_SPEAKING` (`67` shots) → Lip-sync **only** `on_screen_speaker` using `voice_id`.
   - `VOICEOVER_LIPS_CLOSED` (`70` shots) → Keep on-screen mouths closed while characters move/emote; layer narrator voiceover (`voice_id`).
   - `NO_SPEECH_AMBIENT` (`7` shots) → Pure live-action movement + ambient rain/room foley + score.
4. **Episode Assembly:** Save clips as `renders/EPXX/EPXX_SCXX_SHXX.mp4` and run:
   ```bash
   python3 video_pipeline/assemble_episodes_ffmpeg.py --all --burn-subs
   ```
