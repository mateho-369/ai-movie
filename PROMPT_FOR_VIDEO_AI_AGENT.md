# 📋 COPY-PASTE MASTER PROMPT FOR YOUR AI VIDEO AGENT

Copy the prompt below and send it directly to your AI Video Agent alongside your GitHub repository (`https://github.com/mateho-369/ai-movie`):

---

```text
Connect to and read my GitHub repository: https://github.com/mateho-369/ai-movie
(Branch: arena/b6f8769c-ai-movie — or main after merging PR #1).

Your mission is to generate the complete 16-Episode vertical 9:16 live-action K-drama movie series "SECOND CHOICE (ជម្រើសទីពីរ)" by converting ALL 144 scene keyframe pictures into real moving-character cinema video clips with spoken dialogue, lip-sync, and sound.

Follow this exact execution order inside the repository:
1. Read `AGENTS.md`, `STORY_BIBLE.md`, and `VOICE_AND_LIPSYNC_BIBLE.md` first.
2. Read `MASTER_SHOT_LIST.json` (or per-episode `series/EP01_.../EP01_video_prompts.json` through `EP16_video_prompts.json`).
3. For EVERY shot (#001 to #144 across EP01–EP16):
   - ALWAYS run Image-to-Video (I2V) using `keyframe_file` (`series/EPXX_.../shots/EPXX_SCXX_SHXX.png`) as the exact starting frame (`image_start`), plus `references_used` (`/characters/...` and `/locations/...`) if multi-reference subject locking is supported.
   - Make the characters genuinely MOVE in real live-action following `character_movement_arc` and `i2v_visual_prompt` (natural walking, head turns, hand/prop interactions, raindrops, hair/fabric breeze, chest breathing, eye blinks — NEVER a static frozen photo zoom).
   - Strictly obey `lip_sync_mode`:
     * If `ON_CAMERA_SPEAKING`: synthesize or generate spoken dialogue using `voice_id` + `voice_delivery` and lip-sync ONLY `on_screen_speaker` to the line (`dialogue_km` for Khmer original or `dialogue_en` for English dub).
     * If `VOICEOVER_LIPS_CLOSED`: keep all on-screen characters' mouths CLOSED while they move and emote naturally, and layer the narrator voiceover track (`voice_id`) over the audio.
     * If `NO_SPEECH_AMBIENT`: generate pure moving visual action + ambient foley/music from `sfx_and_bgm_cue`.
   - Use Veo 3 / Sora 2 / Kling Audio with `veo3_native_talking_prompt`, OR Kling / Seedance / Runway with `i2v_visual_prompt` + `kling_seedance_params` (`motion_intensity_1_to_10`, `cfg_scale: 0.50`, `negative_motion_prompt`).
4. Save each rendered clip to `renders/EPXX/EPXX_SCXX_SHXX.mp4` and run:
   `python3 video_pipeline/assemble_episodes_ffmpeg.py --all --burn-subs`
   to output all 16 finished 1080x1920 9:16 episodes with bilingual Khmer + English subtitles from `EPXX_subtitles.srt`.
```
