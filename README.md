# 🎬 SECOND CHOICE (ជម្រើសទីពីរ)
### **16-Episode Vertical (`9:16`) K-Drama Microdrama · Pure-Reference `Veo 3.1` Architecture v2.0**

<p align="center">
  <img src="POSTER_SECOND_CHOICE_OFFICIAL.png" alt="SECOND CHOICE Official Series Poster" width="380" />
</p>

> **"Never be someone's backup twice — build yourself until true love meets you eye to eye."**

👉 **Shooting Tomorrow Morning?** Open **[`TOMORROW_EP01_READY_GUIDE.md`](TOMORROW_EP01_READY_GUIDE.md)** (or launch the Live Pure-Reference Studio Web App) for your complete **12-asset upload table + 8 copy-paste `EP01` prompts**!

**SECOND CHOICE (`ជម្រើសទីពីរ`)** is a complete **16-episode (`128`-cut, `~13.7`-minute)** photorealistic `35mm` live-action vertical drama set in **Phnom Penh, Cambodia (`2018` → `2024` → `2026`)**, engineered from the ground up for **Google Flow (`Veo 3.1` — `Ingredients to Video`)** with **ZERO static scene pictures**, **ZERO duplicate-character (`"person 2"`) glitches**, **`1.0x` real-life human movement speed**, and **normal `145 WPM` conversational lip-sync dialogue**.

---

## 🚀 What's New in Pure-Reference Architecture v2.0

1. **🗑️ 100% Static Scene Pictures Removed:** Deleted all 144 static `shots/*.png` keyframes & old multi-person collage sheets. Every shot is generated dynamically in **Google Flow (`Ingredients to Video`)** from clean, reusable asset cards (`≤ 3` ingredients per shot).
2. **👤 Head-to-Toe Solid-Studio Character & Outfit Cards (`references/characters/`):**
   - `13` QC-verified head-to-toe studio reference plates (`Matharo` across `2018`, `2024`, `2025`, `2026 Knit`, `2026 Pro Jersey`; `Aneya` across `2018`, `2024 Blue Dress`, `2024 Cardigan`, `2026 Velvet Dress`; `Piseth`; `Chariya`; `Vuthy` hands-free; `Sreymom`) on solid neutral backdrops — **eliminating background pedestrian spawns (`"person 2"`) and broken leg/walk physics permanently**.
3. **🏛️ Clean Empty `9:16` World Plates (`references/locations/`, `vehicles/`, `props/`):**
   - `10` ready empty `9:16` architectural plates (`LOC_01`–`LOC_10`) + `20` queued expansion plates (`Houses`, `Phnom Penh Night Market`, `Cars`, `Student Motorbike`, `Story Props`, and the **Official Series Poster** in `references/ASSET_GENERATION_QUEUE.json`).
4. **⚡ High-Dopamine Storyline & `1.0x` Real-Life Pacing (`EP01`–`EP16`):**
   - `8` tight cuts per episode (`50s–54s` viral TikTok runtime).
   - Opens `EP01` at `0:00s` with the **2024 Rainstorm Betrayal Hook** before whip-cutting to `2018`.
   - **Zero banned slow words** (`0` occurrences of `"slow"`, `"dreamy"`, `"unhurried"`, or `"whisper"` across all 128 prompts).
   - **Normal `145 WPM` live conversational dialogue** in Veo 3.1 colon syntax + `"fictional original character, no celebrities, no prominent people"` face-filter lock.

---

## 📂 Repository Structure

```text
ai-movie/
├── GOOGLE_FLOW_MASTER_BIBLE.md         # Step-by-step Flow UI settings + @Tag naming cheat sheet
├── PRODUCTION_ESTIMATE_AND_BUDGET.md   # Forensic glitch report + 16-EP credit & USD cost table
├── MASTER_SHOT_LIST.json / .md         # All 128 anti-glitch Veo 3.1 prompts across 16 episodes
├── STORY_BIBLE.md                      # Character arcs, wardrobe rules & 3-Act timeline
├── VOICE_AND_LIPSYNC_BIBLE.md          # 145 WPM normal-speed vocal direction & lip-sync locks
├── references/
│   ├── REFERENCE_CATALOG.json          # Master index of all 43 world assets (Characters, Rooms, Cars, Props)
│   ├── ASSET_GENERATION_QUEUE.json     # Queued next-turn batch prompts (Poster, Vehicles, Props, Houses)
│   ├── characters/                     # Head-to-toe solid-studio character & outfit cards (CHAR_01A..CHAR_06)
│   ├── locations/                      # Empty 9:16 architectural plates (LOC_01..LOC_10 + queued LOC_11..16)
│   ├── vehicles/                       # Cars & commuter motorbike reference plates
│   └── props/                          # Isolated story props (Umbrella, Boba, Trophy, Notebook, Phone, Roses)
├── series/
│   ├── EP01_five_pm_stairs/            # EP01_flow_prompts.md, EP01_episode_file.json, EP01_subtitles.srt, script.md
│   └── ... (EP02 through EP16)
├── cinema_player/                      # Live Web Studio: 1-Click Copy Flow Prompts + Reference Gallery + Estimator
└── video_pipeline/                     # Compiler, CLI shot query tool & FFmpeg 1080x1920 episode assembler
```

---

## ⚡ Quick Start — Generate One Shot at a Time in Google Flow

1. Open **`GOOGLE_FLOW_MASTER_BIBLE.md`** and upload the clean studio/location plates from `references/` into your Google Flow project (`Video` → `Ingredients to Video` → `Portrait 9:16` → `x1` output).
2. Open **`series/EP01_five_pm_stairs/EP01_flow_prompts.md`** (or launch the interactive web studio via `python3 cinema_player/server.py`).
3. For **`EP01_SH01`** → **`EP01_SH08`**, attach the `2` or `3` listed `@Tag` ingredients, set clip duration (`6s` or `8s`), paste the prompt block, and generate!
