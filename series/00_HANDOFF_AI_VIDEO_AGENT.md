# 🤖 AI VIDEO AGENT — HANDOFF DOCUMENT
**Series:** SECOND CHOICE (ជម្រើសទីពីរ) · TikTok AI Movie Series · Khmer · 12 Episodes × 1.5–2 min

---

## 📁 FOLDER STRUCTURE

```
/series/
├── 00_HANDOFF_AI_VIDEO_AGENT.md   ← this file (read me first!)
├── 01_STORY_MASTER.md             ← the complete story, start to end
├── EP01_the_stairs/
│   ├── script.md                  ← full episode script + shot list + VO lines
│   └── shots/scene_01.png …       ← generated frames (one per shot)
├── EP02_the_message/
│   ├── script.md
│   └── shots/scene_01.png …
├── EP03 … EP12                    ← same structure (scripts complete, images generating in batches)
└── (character masters live in /characters/ — see below)
```

---

## 🎬 PRODUCTION PIPELINE (per episode)

1. **READ** `script.md` — it contains the shot list, timing, story beats, cliffhanger, CTA.
2. **FOR EACH SHOT** (in order):
   - Attach the **reference image(s)** listed in the script's "REFERENCE FILES" table
     (from `/characters/` AND the episode's own `shots/` folder — previous scenes keep faces consistent)
   - Use the shot's **REGENERATION PROMPT** in your image-to-video tool (Kling / Runway / Veo / Hailuo)
   - Animate 8–15 seconds: slow push-in, subtle motion, wind, light flicker
3. **VOICEOVER:** record the `VO (KM)` lines with a Khmer TTS voice (or Khmer narrator).
   One warm male narrator = Matharo's POV. Slow, emotional delivery.
4. **EDIT (CapCut or similar):**
   - Vertical 9:16, 1080×1920
   - Put the `CAPTION` text on screen exactly where the script says (year cards, dialogue lines)
   - Music: per-episode mood listed in script · SFX: bell, rain, phone buzz, keyboard
   - Final frame = CLIFFHANGER + freeze + "EP 02 ➡️"
5. **POST:** caption + hashtags: #KhmerDrama #AISeries #ជម្រើសទីពីរ #SecondChoice + CTA comment.

---

## 🔒 FACE-LOCK RULES (critical!)

| Character | MASTER file | Extra angles | Flashback eras |
|---|---|---|---|
| MATHARO (male lead) | `/characters/matharo_2026_master.png` | left/right/back in `/characters/` | `matharo_2024_gamer.png` (2024) · `matharo_2018_nerd.png` (2018) |
| ANEYA (female lead) | `/characters/aneya_2026_master.png` | left/right/back in `/characters/` | `aneya_2024_student.png` (2024/2018 school look) |
| PISETH (rival) | `/characters/piseth_master.png` | — | — |
| CHARIYA (pure heart) | `/characters/chariya_master.png` | — | — |
| VUTHY (best friend) | `/characters/vuthy_master.png` | — | — |
| SREYMOM (truth teller) | `/characters/sreymom_master.png` | — | — |

**Rules:**
- 2026 scenes → attach MASTER (+ angle shots if body position needed)
- 2018/2024 scenes → attach the FLASHBACK era file instead (never the 2026 master for past eras)
- Two-character scenes → attach BOTH era-correct files
- Model sheets with outfit specs: `/characters/FULL_CAST_MODEL_SHEETS.png`, `/characters/CAST_SHEET.png`

---

## 🎨 STYLE RULES (every frame)

- Vertical 9:16 · K-Drama poster aesthetic · photorealistic · 35mm film grain
- **Color timeline:** 2018 = warm pastel gold → 2024 = soft warm → Ep4 breakup = gray-blue → 2026 = cold black-teal → Ep11–12 = golden hour warm again
- 1 episode = 6–9 shots · each 10–15s · last shot always freezes on the cliffhanger

---

## 🗂️ EPISODE INDEX

| EP | Folder | Title | Era | Cliffhanger |
|---|---|---|---|---|
| 01 | `EP01_the_stairs` | The Stairs | 2018→2024 | Her friend request appears |
| 02 | `EP02_the_message` | The Message | 2024 | Piseth's name on her phone |
| 03 | `EP03_three_months_of_heaven` | Three Months of Heaven | 2024 | She smiles at her phone — not at him |
| 04 | `EP04_second_choice` | Second Choice 💔 | 2024 | "You were my second choice" — breakup |
| 05 | `EP05_the_rebuild` | The Rebuild | 2024–2026 | Her comment: "hi 🙂" |
| 06 | `EP06_she_came_back` | She Came Back | 2026 | "One chance. My rules." |
| 07 | `EP07_the_tests_part1` | The Tests (Part 1) | 2026 | "That was the easy part." |
| 08 | `EP08_the_tests_part2` | The Tests (Part 2) | 2026 | Chariya confesses — Aneya overhears |
| 09 | `EP09_5pm` | 5PM | 2026 | He watches her — and says nothing |
| 10 | `EP10_the_last_test` | The Last Test | 2026 | He shows up with two milk teas |
| 11 | `EP11_full_circle` | Full Circle | 2026 | — |
| 12 | `EP12_new_choice` | New Choice (FINALE) | 2026 | Season 2 tease |

**Image status:** EP01–EP04 = 27/27 scenes generated & director re-audited (10 defects regenerated & verified) ✅ · EP05–EP12 = prompts ready in scripts, generating episode by episode.
