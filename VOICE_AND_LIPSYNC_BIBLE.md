# 🎙️ VOICE & LIP-SYNC BIBLE — `SECOND CHOICE (ជម្រើសទីពីរ)`

Use these locked vocal identities across **all 16 episodes (`144` shots)** for TTS voice cloning (ElevenLabs / OpenAI Audio / Azure `km-KH` / Google Cloud TTS) or native audio-video generation (**Veo 3 / Sora 2 / Kling 2.6 Audio**).

---

## 1. Locked Voice Cast Profiles (`VOICE_01` – `VOICE_06`)

| Voice ID | Character & Era | Gender / Age | Pitch & Timbre | Pace (WPM) | Vocal Personality &TTS Cloning Prompt |
|---|---|---|---|---|---|
| `VOICE_01_VO` | **MATHARO (Narrator VO)** | Male · `22` | Warm low-mid baritone (`110–125 Hz`), intimate close-mic | `118 WPM` | Reflective, calm, emotionally honest K-drama male lead narrator; soft breathy pauses before emotional reveals; never theatrical or announcer-like. |
| `VOICE_01A` | **MATHARO (`2018` Teen)** | Male · `17` | Soft light baritone (`130–145 Hz`), hesitant | `110 WPM` | Shy high-school boy; speaks barely above a whisper with slight nervous breath catch. |
| `VOICE_01B` | **MATHARO (`2024` Student)** | Male · `20` | Warm youthful baritone (`120–135 Hz`), earnest | `128 WPM` | Sincere, gentle boyfriend voice in `EP02`–`EP05`; raw, trembling, throat-tight heartbreak in `EP06` rainstorm. |
| `VOICE_01C` | **MATHARO (`2026` Champion)** | Male · `22` | Deep composed baritone (`105–120 Hz`), crisp resonance | `115 WPM` | Calm, unhurried authority; zero shouting in `EP08`–`EP13` (quiet control cuts deeper); softens into warm tenderness in `EP15`–`EP16`. |
| `VOICE_02A` | **ANEYA (`2024` Student)** | Female · `20` | Clear bright mezzo-soprano (`210–235 Hz`) | `132 WPM` | Sweet, lively university student in `EP02`–`EP04`; guilty, tearful, quivering breath in `EP06` confession. |
| `VOICE_02C` | **ANEYA (`2026` Mature)** | Female · `22` | Warm grounded mezzo (`195–215 Hz`), sincere | `120 WPM` | Humbled, steady, emotionally mature; owns her past without excuses in `EP10`; fierce, crystal-clear resolve rejecting Piseth in `EP14`. |
| `VOICE_03` | **PISETH (Rich Rival)** | Male · `24` | Smooth polished low tenor (`125–140 Hz`) | `125 WPM` | Charming on the surface, subtly condescending luxury-playboy cadence (`EP05`, `EP14`); incredulous and stung when publicly rejected (`EP14_SH07`). |
| `VOICE_04` | **CHARIYA (Pure Heart)** | Female · `21` | Soft warm lyric soprano (`220–245 Hz`) | `124 WPM` | Kind, gentle, genuine warmth; brave, slightly trembling sincerity on the sunset rooftop (`EP11`–`EP12`); shyly playful with Vuthy (`EP16`). |
| `VOICE_05` | **VUTHY (Best Friend)** | Male · `22` | Energetic bright tenor (`135–155 Hz`) | `145 WPM` | Loyal hype-man, natural comedic warmth and big laughs; hilariously flustered and stammering when offering Chariya milk tea (`EP16_SH05`). |
| `VOICE_06` | **SREYMOM (Truth-Teller)** | Female · `22` | Crisp confident alto (`180–200 Hz`) | `138 WPM` | Direct, sharp best-friend honesty (`EP09_SH04`), affectionate teasing in the finale (`EP16_SH01`). |

---

## 2. Lip-Sync vs. Voiceover Execution Matrix

| `lip_sync_mode` | Mouth / Jaw Animation Rule | Audio Mixing Rule |
|---|---|---|
| `ON_CAMERA_SPEAKING` | Animate **subtle, realistic lip/jaw syllables** ONLY on `on_screen_speaker`. Keep mouth opening natural (`<35%` jaw drop — avoid cartoon wide mouths). Sync phoneme timing to `dialogue_km` (for Khmer release) or `dialogue_en` (for English dub). | Foreground dialogue at `-14 LUFS`, duck BGM to `-28 LUFS`, keep ambient rain/room foley at `-24 LUFS`. |
| `VOICEOVER_LIPS_CLOSED` | **STRICTLY CLOSED LIPS** on all visible characters. Convey emotion via eye micro-saccades, slow blink, eyebrow tension, swallow, or chest breathing. | Narrator `VOICE_01_VO` warm close-mic (`+2 dB` proximity warmth, subtle 0.4s room reverb) at `-14 LUFS`; BGM at `-24 LUFS`. |
| `NO_SPEECH_AMBIENT` | Natural breathing / environmental motion only (raindrops, dust motes, embrace). Zero mouth movement. | Let musical score swell to `-18 LUFS` alongside rich environmental foley (`rain`, `school bell`, `car door`, `notification chime`). |

---

## 3. Recommended Engine Settings (2026 Production Tested)

- **Google Veo 3 (Native Video + Dialogue + Foley):**
  - Input: `keyframe_file` as `image` + `veo3_native_talking_prompt` as `prompt`.
  - Duration: `5s`–`8s` · Aspect Ratio: `9:16` · Audio: `Enabled`.
- **Kling 2.6 / 3.0 (Image-to-Video + Kling Lip-Sync):**
  - Step 1 (Video): Pass `keyframe_file` + `i2v_visual_prompt` + `negative_motion_prompt` (`creativity/cfg: 0.45`, `mode: Pro`, `duration: 5s`).
  - Step 2 (Lip-Sync — ONLY when `lip_sync_mode == "ON_CAMERA_SPEAKING"`): Pass generated `.mp4` + synthesized `VOICE_XX` `.wav`/`.mp3` audio clip targeting `on_screen_speaker`.
- **Seedance 2.0 / Hailuo Director / Runway Gen-4:**
  - Pass `keyframe_file` as first frame + `references_used` character sheets as subject references + `i2v_visual_prompt`. Apply Lip-Sync pass only on `ON_CAMERA_SPEAKING` shots.
