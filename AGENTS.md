# 🤖 AGENTS.md & Engineering Rules — SECOND CHOICE (Pure-Reference v2.0)

## Architectural Law: 100% Pure-Reference (`Ingredients to Video`)
- **NEVER generate or commit static posed scene pictures (`shots/*.png`) or multi-person grid sheets.**
- Every visual asset in this repository belongs strictly in `references/`:
  - `references/characters/` — Single-person, **head-to-toe full-body** (shoes visible!) studio plates on **plain solid neutral backdrops** with **zero background objects, zero extra people, and zero text**.
  - `references/locations/` — **Completely empty (`0` people)** vertical `9:16` architectural plates with zero readable text.
  - `references/vehicles/` — Clean studio/empty `9:16` car and motorbike plates (`0` people, `0` brand badges/license letters).
  - `references/props/` — Clean isolated `9:16` studio prop plates (`0` gibberish text).
  - `POSTER_SECOND_CHOICE_OFFICIAL.png` — Official series poster deliverable.

## Veo 3.1 Anti-Glitch Prompt Standards (Enforced by `video_pipeline/build_pure_reference_series.py`)
1. **Max `3` Ingredients Per Shot** (`1 <= len(ingredients) <= 3`).
2. **Explicit Subject Count Lock** (`Strictly ONE person total in frame` or `Strictly TWO people total in frame — zero background pedestrians or duplicates`).
3. **Camera-Relative `1.0x` Real-Time Physics:** Always include `(that's where the camera is)`, camera-relative movement (`TOWARD camera` / `AWAY from camera`), and **`1.0x` real-life speed**. **Banned words:** `slow`, `slowly`, `dreamy`, `unhurried`, `lingers`, `barely audible`, `whisper`.
4. **Normal `145 WPM` Speech & Face Safety Lock:** Use colon syntax (`Character says: ...`) with explicit `normal brisk 1.0x real-life conversational speed (145 WPM)` + `"fictional original character, no celebrities, no prominent people"` + `"zero burned-in subtitles"`.
