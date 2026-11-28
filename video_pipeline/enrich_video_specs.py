#!/usr/bin/env python3
"""
Enriches all 144 shots across EP01..EP16 with production-grade Image-to-Video Character Motion,
Camera Choreography, and Talking/Lip-Sync specs so any AI Video Agent reading this GitHub repo
turns all 144 still keyframes into living, moving-character cinema clips.
Does NOT modify or re-encode any PNG image files.
"""
import json
import os
import re

MOOD_AUDIO = {
    "nostalgic_2018": "Soft nostalgic felt-piano motif in F major, warm school-courtyard cicadas, distant 5:00 PM bell, quiet footsteps on terrazzo concrete.",
    "rgb_night_2024": "Quiet late-night room tone, subtle PC cooling fan hum, soft lo-fi synth pad, crisp smartphone notification vibration.",
    "romantic_2024": "Gentle acoustic guitar & warm piano arpeggio, light evening rain pattering on black umbrella fabric, ice cubes clinking in milk tea cups.",
    "warm_joy_2024": "Upbeat romantic K-drama indie-pop acoustic pulse, sunlit campus breeze, joyful laughter and splashing rain puddles.",
    "suspense_dread_2024": "Low pulsing sub-bass tension drone, muffled street traffic, luxury car door thud, hollow ringing silence as betrayal lands.",
    "heartbreak_storm_2024": "Heavy pouring rainstorm foley, distant low thunder rumble, solo tragic cello and sparse minor-key piano notes.",
    "rebuild_grind_2025": "Driving motivational pulse with crisp percussion, morning river wind, rhythmic running footsteps, quiet library page turns.",
    "champion_teal_2026": "Roaring esports arena crowd ambience, metallic gold confetti shimmer, sleek modern dark-synth bassline transitioning to café jazz.",
    "cold_rain_2026": "Pouring night rain on dual black umbrellas, wet neon traffic reflections, tense restrained piano chords.",
    "amber_trial_2026": "Quiet night park crickets, distant river breeze, intimate bare-voice room presence with minimal warm strings.",
    "esports_cyan_2026": "Rapid mechanical RGB keyboard switches, headset comms click, energetic victory chime warming into sunset rooftop wind.",
    "sunset_confession_2026": "Warm golden rooftop wind, tender emotional piano solo, midnight desk-lamp quietude and soft wooden frame click.",
    "sacred_stairs_2026": "Return of the 2018 5:00 PM golden piano theme, echoing footsteps in quiet stairwell, condensation droplets on boba cup.",
    "triumph_gold_2026": "Crisp street ambience, luxury sedan idle & departure, swelling triumphant strings as Aneya speaks her choice.",
    "catharsis_gold_2026": "Soaring full-orchestra K-drama piano & strings climax, warm sparkling sun-shower rain foley, intimate breath closeness.",
    "finale_golden_2026": "Warm joyful ensemble acoustic score, friends laughing, nostalgic 5:00 PM stairwell piano resolution, crisp 5:01 lock-screen chime.",
}

LENS_BY_SIZE = {
    "EWS": "24mm wide-angle cinema lens, deep architectural focus",
    "WS": "35mm anamorphic-style cinema lens, natural spatial depth",
    "WMS": "35mm cinema lens, balanced environmental two-shot",
    "FS": "35mm tracking lens, full-body natural stride",
    "MFS": "50mm standard cinema prime, waist-to-feet natural perspective",
    "MS": "50mm prime lens, shallow background bokeh",
    "MCU": "85mm portrait cinema prime, creamy bokeh, crisp eye catchlights",
    "OTS": "85mm over-the-shoulder prime, foreground shoulder soft, speaker face tack-sharp",
    "CU": "85mm close-up prime, razor-sharp iris & lip micro-detail, f/1.8 shallow DOF",
    "ECU": "100mm intimate cinema macro-portrait lens, ultra-shallow DOF on eyes and skin texture",
    "MACRO": "100mm cinema macro insert lens, crisp tactile prop & hand detail",
    "GRAPHIC": "Full-screen 9:16 digital lock-screen UI composition, subtle glass glow",
}

NEG_MOTION = (
    "static frozen slideshow, Ken-Burns-only photo zoom with frozen body, face morphing, identity drift, "
    "exaggerated wide cartoon mouth, talking during voiceover, extra fingers, warping hands, duplicate umbrella, "
    "camera whip-pan, jitter, text garbling, looking directly into camera lens (except EP06_SC02_SH09), outfit color shift"
)


def classify_speech_and_voice(shot):
    spk = shot["speaker"].strip()
    era = shot["era"]
    en = shot["dialogue_en"]

    if any(k in spk for k in ["SFX", "AMBIENCE", "TRANSITION", "SILENCE", "SCORE"]):
        return {
            "lip_sync_mode": "NO_SPEECH_AMBIENT",
            "on_screen_speaker": "NONE",
            "voice_id": "NONE",
            "voice_delivery": "No spoken voice — pure environmental foley and musical score.",
            "on_camera_mouth_rule": "Keep all visible characters' mouths naturally closed; animate realistic body movement, breathing, eye gaze, and environment.",
        }

    if "ON-SCREEN CARD" in spk:
        return {
            "lip_sync_mode": "VOICEOVER_LIPS_CLOSED",
            "on_screen_speaker": "NONE",
            "voice_id": "VOICE_01_VO",
            "voice_delivery": "Warm calm baritone narrator (115 WPM), clean pause after year card.",
            "on_camera_mouth_rule": "Unpopulated establishing shot — animate drifting sunlight dust motes, swaying trees/clouds, or flowing rain; overlay narrator VO.",
        }

    if "GROUP CHAT" in spk or shot["shot_size"] == "GRAPHIC":
        return {
            "lip_sync_mode": "VOICEOVER_LIPS_CLOSED",
            "on_screen_speaker": "NONE",
            "voice_id": "VOICE_04",
            "voice_delivery": "Sweet playful Chariya voice reading her group-chat message after a crisp 5:01 chime.",
            "on_camera_mouth_rule": "Smartphone UI screen card — subtle notification card spring-in + ambient glass shimmer + Chariya voiceover.",
        }

    if "(VO)" in spk or "(THOUGHT)" in spk or "(TEXT" in spk:
        if spk.startswith("ANEYA"):
            vid = "VOICE_02A" if "2024" in era else "VOICE_02C"
            vdel = "Soft internal female monologue, intimate breathy closeness, emotional and reflective (118 WPM)."
        else:
            vid = "VOICE_01_VO"
            vdel = "Warm intimate male K-drama narrator baritone, unhurried emotional pacing with gentle breath pauses (118 WPM)."
        return {
            "lip_sync_mode": "VOICEOVER_LIPS_CLOSED",
            "on_screen_speaker": "NONE",
            "voice_id": vid,
            "voice_delivery": vdel,
            "on_camera_mouth_rule": "CRITICAL: Internal narration / thought ONLY — keep every character's lips CLOSED on screen while their body, eyes, hands, and hair move naturally in live action!",
        }

    if "&" in spk:
        return {
            "lip_sync_mode": "ON_CAMERA_SPEAKING",
            "on_screen_speaker": spk,
            "voice_id": "DUAL_TURN_TAKING",
            "voice_delivery": "Natural two-person turn-taking dialogue: first speaker delivers line 1 (0.0s–2.3s), second speaker responds naturally (2.4s–4.6s).",
            "on_camera_mouth_rule": f"Two-speaker live turn-taking ({spk}): Speaker 1 moves lips & gestures in first half while Speaker 2 listens; Speaker 2 speaks & smiles in second half.",
        }

    if shot["shot_size"] == "MACRO":
        vid = "VOICE_01B" if "2024" in era else "VOICE_01C"
        return {
            "lip_sync_mode": "VOICEOVER_LIPS_CLOSED",
            "on_screen_speaker": spk,
            "voice_id": vid,
            "voice_delivery": "Soft off-camera murmured line spoken quietly by character while camera focuses on moving hands/prop.",
            "on_camera_mouth_rule": "Macro insert on hands/prop — animate realistic finger tension, grip shift, raindrops or condensation droplets while voice plays off-screen.",
        }

    if spk.startswith("MATHARO"):
        if era == "2018":
            vid, vdel = "VOICE_01A", "Shy 17-year-old boy, barely above a soft breathy whisper (108 WPM)."
        elif "2024" in era:
            if shot["episode"] == "EP06":
                vid, vdel = "VOICE_01B", "Raw, throat-tight, trembling heartbreak in the rain, quiet devastation without screaming (105 WPM)."
            else:
                vid, vdel = "VOICE_01B", "Sincere, warm, slightly shy 20-year-old boyfriend baritone (124 WPM)."
        else:
            if shot["episode"] in ("EP15", "EP16"):
                vid, vdel = "VOICE_01C", "Deep baritone softened into warm, unguarded tenderness and relief (112 WPM)."
            else:
                vid, vdel = "VOICE_01C", "Deep, calm, composed 2026 baritone; unhurried authority and quiet emotional weight (114 WPM)."
    elif spk.startswith("ANEYA"):
        if "2024" in era:
            if shot["episode"] in ("EP05", "EP06"):
                vid, vdel = "VOICE_02A", "Trembling, guilty, tear-choked mezzo voice breaking softly in the rain (112 WPM)."
            else:
                vid, vdel = "VOICE_02A", "Bright, affectionate, lively 20-year-old student mezzo-soprano (130 WPM)."
        else:
            if shot["episode"] == "EP14" and "Piseth" in en:
                vid, vdel = "VOICE_02C", "Crystal-clear, firm, unwavering mature mezzo; zero hesitation rejecting Piseth publicly (118 WPM)."
            else:
                vid, vdel = "VOICE_02C", "Humbled, sincere, emotionally grounded mature mezzo voice with soft vulnerability (116 WPM)."
    elif spk.startswith("PISETH"):
        if "serious" in en.lower():
            vid, vdel = "VOICE_03", "Stung, incredulous low tenor losing his smooth composure in public embarrassment (128 WPM)."
        else:
            vid, vdel = "VOICE_03", "Smooth, charmingly arrogant wealthy-playboy low tenor, unbothered smirk in tone (122 WPM)."
    elif spk.startswith("CHARIYA"):
        vid, vdel = "VOICE_04", "Gentle, pure-hearted lyric soprano; brave emotional sincerity with warm softness (122 WPM)."
    elif spk.startswith("VUTHY"):
        if "accidentally" in en.lower():
            vid, vdel = "VOICE_05", "Flustered, shyly stammering upbeat tenor trying to act casual while blushing (142 WPM)."
        else:
            vid, vdel = "VOICE_05", "Energetic, loyal best-friend tenor full of infectious hype and warmth (145 WPM)."
    elif spk.startswith("SREYMOM"):
        vid, vdel = "VOICE_06", "Crisp, no-nonsense best-friend alto delivering sharp truth with real care (136 WPM)."
    else:
        vid, vdel = "VOICE_01_VO", "Natural cinematic delivery."

    clean_name = spk.split("(")[0].strip()
    return {
        "lip_sync_mode": "ON_CAMERA_SPEAKING",
        "on_screen_speaker": clean_name,
        "voice_id": vid,
        "voice_delivery": vdel,
        "on_camera_mouth_rule": f"Animate subtle, photorealistic lip & jaw speech syllables ONLY on {clean_name} (<35% natural jaw drop) with expressive head/eye micro-acting; any other visible character listens with closed lips.",
    }


def build_character_movement_arc(shot, sp):
    """Generates explicit live-action character movement choreography (0s -> mid -> end) so shots are NEVER static photos."""
    sz = shot["shot_size"]
    act = shot["action_and_emotion"]
    chars = shot["characters"]
    al = act.lower()

    if not chars:
        if sz == "GRAPHIC":
            return "0.0s–1.5s: Lock-screen glass shimmers subtly as the 5:01 PM message banner glides smoothly into focus; 1.5s–4.5s: soft ambient screen glow pulses gently."
        return "0.0s–5.0s: Real-time environmental cinema plate — floating golden dust motes, swaying tropical leaves, drifting clouds or falling rain droplets across wet Phnom Penh surfaces."

    if sz == "MACRO":
        return (
            f"0.0s–1.5s: Hands/fingers hold the start keyframe pose with real skin micro-tremor and breathing pulse; "
            f"1.5s–3.8s: {act} Smooth tactile finger articulation, realistic prop physics (condensation drops, rain splash, or phone screen glow); "
            f"3.8s–{shot['duration_sec']}s: Settle into a clean, steady emotional hold."
        )

    # Detect dynamic body verbs in action description
    if any(w in al for w in ["walks", "walking", "jog", "running", "runs", "climbs", "climbing", "steps", "strides", "approaches", "splash"]):
        body_core = "natural full-body weight transfer, smooth footstep cadence, subtle shoulder and arm swing, realistic fabric folds and hair movement in air"
    elif any(w in al for w in ["hug", "embrace", "forehead", "arms around", "buries her face", "holds her"]):
        body_core = "gentle emotional torso lean-in, fingers tightening tenderly against fabric, visible chest rise-and-fall breathing, soft hair strands brushing in warm rain/breeze"
    elif any(w in al for w in ["umbrella", "milk tea", "cup", "phone", "trophy", "keyboard", "headset", "roses", "door"]):
        body_core = "natural hand-and-forearm prop interaction, smooth wrist tilt, subtle upper-body posture shift, authentic head turn and eye focus between prop and partner"
    else:
        body_core = "lifelike upper-body breathing, subtle head tilt and weight shift, natural eye-blink every 3 seconds, expressive brow and gaze micro-acting, gentle hair strand motion"

    talk_motion = (
        f"simultaneous natural lip-sync speech articulation and subtle speaking head gestures from {sp['on_screen_speaker']}"
        if sp["lip_sync_mode"] == "ON_CAMERA_SPEAKING"
        else "expressive silent eye/brow emotion and breathing with lips kept naturally closed"
    )

    return (
        f"0.0s–1.2s: Start cleanly from keyframe posture and initiate live-action motion ({body_core}); "
        f"1.2s–{max(2.5, shot['duration_sec'] - 0.9):.1f}s: {act} Combine {talk_motion}; "
        f"{max(2.5, shot['duration_sec'] - 0.9):.1f}s–{shot['duration_sec']}s: Hold final emotional eye-line cleanly for seamless edit cut."
    )


def compute_camera_params(shot):
    sz = shot["shot_size"]
    mv = shot["camera_move"].lower()
    if sz in ("CU", "ECU", "MACRO", "GRAPHIC"):
        intensity = 3
    elif sz in ("MCU", "MS", "OTS"):
        intensity = 4
    else:
        intensity = 5

    zoom = 0.12
    pan = 0.0
    tilt = 0.0
    if "pull-back" in mv:
        zoom = -0.14
    elif "static" in mv or "freeze" in mv or "hold" in mv:
        zoom = 0.05
        intensity = max(3, intensity - 1)
    if "upward" in mv or "climb" in mv:
        tilt = 0.14
    elif "down" in mv:
        tilt = -0.12
    if "lateral" in mv or "pan" in mv or "slide" in mv:
        pan = 0.15

    return {
        "motion_intensity_1_to_10": intensity,
        "cfg_scale": 0.50,
        "camera_vector": {"pan_x": pan, "tilt_y": tilt, "zoom_z": zoom},
    }


def strip_stage_notes(text):
    return re.sub(r"\s+", " ", text).strip()


def format_srt_ts(sec):
    ms = int(round((sec - int(sec)) * 1000))
    s = int(sec) % 60
    m = (int(sec) // 60) % 60
    h = int(sec) // 3600
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def main():
    with open("MASTER_SHOT_LIST.json", "r", encoding="utf-8") as f:
        master = json.load(f)

    by_ep = {}
    for s in master["shots"]:
        sp = classify_speech_and_voice(s)
        cam = compute_camera_params(s)
        move_arc = build_character_movement_arc(s, sp)
        lens_desc = LENS_BY_SIZE.get(s["shot_size"], "50mm cinema prime lens")
        bgm_desc = MOOD_AUDIO.get(s["mood"], "Warm K-drama cinema score and natural room ambience.")

        s["lip_sync_mode"] = sp["lip_sync_mode"]
        s["on_screen_speaker"] = sp["on_screen_speaker"]
        s["voice_id"] = sp["voice_id"]
        s["voice_delivery"] = sp["voice_delivery"]
        s["on_camera_mouth_rule"] = sp["on_camera_mouth_rule"]
        s["character_movement_arc"] = move_arc
        s["sfx_and_bgm_cue"] = bgm_desc

        # 1. Pure Visual I2V Prompt (Kling / Seedance / Runway / Hailuo / Wan / Vidu)
        s["i2v_visual_prompt"] = (
            f"Real live-action 35mm vertical 9:16 K-drama movie clip ({s['duration_sec']}s) converted from the start keyframe with REAL MOVING CHARACTERS (not a static photo zoom). "
            f"{s['shot_size']} ({s['camera_angle']}), {lens_desc}. Camera movement: {s['camera_move']}. "
            f"CHARACTER MOVEMENT CHOREOGRAPHY: {move_arc} "
            f"MOUTH & LIP-SYNC LOCK: {sp['on_camera_mouth_rule']} "
            f"Preserve exact facial identity, hair, outfit, and prop continuity ({s['continuity_detail']}), natural 24fps motion blur and 35mm cinema grain."
        )

        # 2. Single-Pass Native Video + Moving Character + Talking + Foley Prompt (Veo 3 / Sora 2 / Kling 2.6 Audio)
        spoken_clean = strip_stage_notes(s["dialogue_en"])
        if sp["lip_sync_mode"] == "ON_CAMERA_SPEAKING":
            audio_clause = (
                f"ON-CAMERA SPOKEN DIALOGUE ({sp['voice_id']} — {sp['voice_delivery']}): "
                f"{sp['on_screen_speaker']} speaks aloud on camera with natural synchronized lip movement: \"{spoken_clean}\" "
                f"(Khmer line: \"{s['dialogue_km']}\")."
            )
        elif sp["lip_sync_mode"] == "VOICEOVER_LIPS_CLOSED":
            audio_clause = (
                f"OFF-CAMERA VOICEOVER ({sp['voice_id']} — {sp['voice_delivery']}; characters on screen move naturally but keep lips CLOSED): "
                f"\"{spoken_clean}\" (Khmer VO: \"{s['dialogue_km']}\")."
            )
        else:
            audio_clause = "NO SPOKEN DIALOGUE — characters/environment move naturally with mouths closed; ambient foley and score only."

        s["veo3_native_talking_prompt"] = (
            f"{s['i2v_visual_prompt']} AUDIO & SPEECH: {audio_clause} SOUNDTRACK & FOLEY: {bgm_desc}"
        )

        # 3. Structured Kling / Seedance / API Payload
        s["kling_seedance_params"] = {
            "mode": "image_to_video",
            "start_image": s["keyframe_file"],
            "character_element_refs": s["references_used"],
            "aspect_ratio": "9:16",
            "fps": 24,
            "duration_sec": 5 if s["duration_sec"] <= 5.0 else 8,
            "cfg_scale": cam["cfg_scale"],
            "motion_intensity_1_to_10": cam["motion_intensity_1_to_10"],
            "camera_vector": cam["camera_vector"],
            "lip_sync_required": sp["lip_sync_mode"] == "ON_CAMERA_SPEAKING",
            "lip_sync_target_character": sp["on_screen_speaker"],
            "tts_voice_id": sp["voice_id"],
            "negative_motion_prompt": NEG_MOTION,
        }

        s["video_motion_note"] = (
            f"[{sp['lip_sync_mode']} | Voice: {sp['voice_id']} | Motion {cam['motion_intensity_1_to_10']}/10] "
            f"{s['camera_move']} ({s['duration_sec']}s). {move_arc}"
        )

        by_ep.setdefault(s["episode"], []).append(s)

    master["ai_video_agent_protocol"] = "AGENTS.md"
    master["voice_and_lipsync_bible"] = "VOICE_AND_LIPSYNC_BIBLE.md"
    master["copy_paste_agent_prompt"] = "PROMPT_FOR_VIDEO_AI_AGENT.md"

    with open("MASTER_SHOT_LIST.json", "w", encoding="utf-8") as f:
        json.dump(master, f, ensure_ascii=False, indent=2)

    for ep_meta in master["episodes"]:
        ep_code = ep_meta["episode"]
        ep_folder = ep_meta["folder"]
        shots = by_ep[ep_code]

        ep_json_path = os.path.join(ep_folder, f"{ep_code}_episode_file.json")
        with open(ep_json_path, "r", encoding="utf-8") as f:
            ep_json = json.load(f)
        ep_json["shots"] = shots
        ep_json["video_prompts_file"] = f"{ep_folder}/{ep_code}_video_prompts.json"
        ep_json["subtitles_srt"] = f"{ep_folder}/{ep_code}_subtitles.srt"
        with open(ep_json_path, "w", encoding="utf-8") as f:
            json.dump(ep_json, f, ensure_ascii=False, indent=2)

        vp_json_path = os.path.join(ep_folder, f"{ep_code}_video_prompts.json")
        with open(vp_json_path, "w", encoding="utf-8") as f:
            json.dump(
                {
                    "episode": ep_code,
                    "title_en": ep_meta["title_en"],
                    "title_km": ep_meta["title_km"],
                    "era": ep_meta["era"],
                    "mood": ep_meta["mood"],
                    "protocol": "Read /AGENTS.md and /VOICE_AND_LIPSYNC_BIBLE.md before generating clips.",
                    "shots": [
                        {
                            "shot_id": x["shot_id"],
                            "keyframe_file": x["keyframe_file"],
                            "references_used": x["references_used"],
                            "duration_sec": x["duration_sec"],
                            "lip_sync_mode": x["lip_sync_mode"],
                            "on_screen_speaker": x["on_screen_speaker"],
                            "voice_id": x["voice_id"],
                            "voice_delivery": x["voice_delivery"],
                            "dialogue_km": x["dialogue_km"],
                            "dialogue_en": x["dialogue_en"],
                            "character_movement_arc": x["character_movement_arc"],
                            "on_camera_mouth_rule": x["on_camera_mouth_rule"],
                            "sfx_and_bgm_cue": x["sfx_and_bgm_cue"],
                            "i2v_visual_prompt": x["i2v_visual_prompt"],
                            "veo3_native_talking_prompt": x["veo3_native_talking_prompt"],
                            "kling_seedance_params": x["kling_seedance_params"],
                        }
                        for x in shots
                    ],
                },
                f,
                ensure_ascii=False,
                indent=2,
            )

        vp_md = [
            f"# 🎥 {ep_code} IMAGE-TO-VIDEO & MOVING CHARACTER PROMPTS — {ep_meta['title_en']} ({ep_meta['title_km']})",
            f"- **Era:** `{ep_meta['era']}` · **Mood:** `{ep_meta['mood']}` · **Subtitles:** [`{ep_code}_subtitles.srt`](./{ep_code}_subtitles.srt)",
            f"- **Mandatory Rule:** Convert every `./shots/{ep_code}_SCXX_SHXX.png` image into a **real moving-character video clip** using Image-to-Video (`I2V`) and obey `lip_sync_mode`.",
            "",
        ]
        for x in shots:
            fn = os.path.basename(x["keyframe_file"])
            ks = x["kling_seedance_params"]
            vp_md.extend([
                f"## `{x['shot_id']}` (`{x['shot_size']}` · `{x['duration_sec']}s` · `{x['lip_sync_mode']}`)",
                f"- **Start Image (`image_start`):** [`./shots/{fn}`](./shots/{fn})",
                f"- **Character/Location Refs:** {', '.join(f'`{r}`' for r in x['references_used'])}",
                f"- **Moving Character Arc (`0s → {x['duration_sec']}s`):** {x['character_movement_arc']}",
                f"- **Voice & Mouth Rule:** `{x['voice_id']}` ({x['voice_delivery']}) — {x['on_camera_mouth_rule']}",
                f"- **Khmer Dialogue:** **{x['speaker']}:** {x['dialogue_km']}",
                f"- **English Dialogue:** **{x['speaker']}:** {x['dialogue_en']}",
                f"- **Motion / Camera Params:** Motion `{ks['motion_intensity_1_to_10']}/10` · CFG `{ks['cfg_scale']}` · Vector `{ks['camera_vector']}`",
                "",
                "### Master Prompt A — Single-Pass Video + Moving Character + Talking Audio (Veo 3 / Sora 2 / Kling Audio)",
                "```text",
                x["veo3_native_talking_prompt"],
                "```",
                "",
                "### Master Prompt B — Pure Image-to-Video Character Motion (Kling / Seedance / Runway / Hailuo / Wan)",
                "```text",
                x["i2v_visual_prompt"],
                "```",
                f"- **Negative Motion Prompt:** `{ks['negative_motion_prompt']}`",
                "",
            ])
        with open(os.path.join(ep_folder, f"{ep_code}_video_prompts.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(vp_md))

        srt_lines = []
        t_cursor = 0.0
        for idx, x in enumerate(shots, 1):
            t_start = t_cursor + 0.12
            t_end = t_cursor + x["duration_sec"] - 0.08
            t_cursor += x["duration_sec"]
            spk_tag = f"[{x['speaker']}] " if x["lip_sync_mode"] != "NO_SPEECH_AMBIENT" else ""
            srt_lines.extend([
                str(idx),
                f"{format_srt_ts(t_start)} --> {format_srt_ts(t_end)}",
                f"{spk_tag}{x['dialogue_km']}",
                f"{x['dialogue_en']}",
                "",
            ])
        with open(os.path.join(ep_folder, f"{ep_code}_subtitles.srt"), "w", encoding="utf-8") as f:
            f.write("\n".join(srt_lines))

    counts = {}
    for s in master["shots"]:
        counts[s["lip_sync_mode"]] = counts.get(s["lip_sync_mode"], 0) + 1
    print("Enriched all 144 shots with moving-character arcs + talking specs:", counts)


if __name__ == "__main__":
    main()
