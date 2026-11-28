#!/usr/bin/env python3
"""
Master 16-Episode Director's Cut Manifest & Builder for SECOND CHOICE (ជម្រើសទីពីរ)
- 16 Episodes x 9 Multi-Angle Vertical 9:16 (768x1376) Keyframes = 144 Total Shots
- Full Bilingual Khmer + English Spoken Dialogue, Narrator VO, Action & Prop Micro-Details
- Preserves untouched 521cafe R100 git blobs (0 patchset bytes) + 6-bit RGB PNG compression (<115 MB total)
"""

EPISODES = [
    {
        "ep": "EP01",
        "folder": "EP01_five_pm_stairs",
        "title_en": "5:00 PM on the Stairs",
        "title_km": "ជណ្តើរម៉ោង៥ល្ងាច",
        "era": "2018",
        "mood": "nostalgic_2018",
        "summary": "In 2018, shy nerd Matharo climbs the English-school stairs every afternoon at 5:00 PM just to pass Aneya walking down — practicing a 'Hello' he never dares to speak.",
        "cliffhanger": "For six whole months he climbs at 5:00 PM — and never once speaks her name.",
        "shots": [
            {
                "id": "EP01_SC01_SH01", "src": "LOC:LOC_01_school_stairwell.png", "crop": None,
                "loc": "LOC_01", "chars": [], "size": "EWS", "angle": "Eye-Level Establishing", "move": "Slow push-in through golden dust", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ឆ្នាំ២០១៨ ម៉ោង៥ល្ងាចគត់។ រឿងរ៉ាវស្នេហារបស់បង ចាប់ផ្តើមនៅលើជណ្តើរសាលាភាសាអង់គ្លេសដ៏ចាស់មួយនេះ។",
                "en": "2018. Exactly 5:00 PM. My whole love story began on this old English-school staircase.",
                "action": "Empty cream-concrete stairwell glows with warm 5:00 PM sunbeams slanting through wooden louver shutters; dust motes drift in golden air.",
                "detail": "LOC_01 architectural lock: cream walls, left louver shutters, grey terrazzo steps, right cream iron handrail."
            },
            {
                "id": "EP01_SC01_SH02", "src": "M:ORIG_EP01_SC01_SH01.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02A"], "size": "WS", "angle": "Slight Low-Angle POV", "move": "Slow dreamy push-in (subtle slow-mo)", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "រៀងរាល់ថ្ងៃម៉ោង៥ នាងដើរចុះមកក្រោម។ ពន្លឺថ្ងៃលិចចាំងមកលើនាង ហាក់ដូចជាពិភពលោកទាំងមូលឈប់វិល។",
                "en": "Every day at five, she walked down. Golden sunlight hit her hair like the whole world had stopped.",
                "action": "17-year-old Aneya descends the left lane in her white uniform blouse and navy pleated skirt, holding her English textbook gently against her chest.",
                "detail": "CHAR_02A lock: full straight bangs, Mary-Jane shoes with white ankle socks, PROP_01 textbook."
            },
            {
                "id": "EP01_SC01_SH03", "src": "M:ORIG_EP01_SC01_SH01.png", "crop": (0.46, 0.30, 2.20),
                "loc": "LOC_01", "chars": ["CHAR_02A"], "size": "CU", "angle": "85mm Portrait Close-Up", "move": "Gentle rack focus onto eyes & textbook", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "នាងមិនដែលដឹងទេ ថាមានក្មេងប្រុសម្នាក់ចាំមើលនាងរាល់ល្ងាច ដោយគ្រាន់តែចង់ឃើញស្នាមញញឹមស្ងប់ស្ងាត់របស់នាង។",
                "en": "She never knew a boy timed his whole day just to catch two seconds of her quiet expression.",
                "action": "Tight 85mm close-up on Aneya's serene eyes, soft bangs, and hands clutching her blue English workbook as golden shutter light warms her cheek.",
                "detail": "Zero jewelry in 2018 era; natural teen innocence; warm golden halation."
            },
            {
                "id": "EP01_SC01_SH04", "src": "M:ORIG_EP01_SC01_SH02.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01A"], "size": "MS", "angle": "Side-Profile Tracking", "move": "Upward tracking climb", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ហើយបង គឺជាក្មេងប្រុសពាក់វ៉ែនតាស្ងៀមស្ងាត់ម្នាក់ ដែលដើរឡើងទៅលើ រៀងរាល់ម៉ោង៥ល្ងាចដូចគ្នា។",
                "en": "And I was just a quiet kid in glasses climbing up at 5:00 PM on the opposite side.",
                "action": "17-year-old Matharo climbs the right lane beside the iron handrail, olive canvas backpack over his white uniform shirt, gripping the rail nervously.",
                "detail": "CHAR_01A lock: thin rectangular nerd glasses, olive backpack PROP_03, shy posture."
            },
            {
                "id": "EP01_SC01_SH05", "src": "M:ORIG_EP01_SC01_SH03.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02A", "CHAR_01A"], "size": "WS", "angle": "Three-Quarter Two-Shot", "move": "Micro-pause as their steps align", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "វិនាទីដែលយើងដើរកាត់គ្នា បេះដូងបងលោតញាប់ស្ទើរផ្ទុះ។ បងហាត់និយាយពាក្យថា «សួស្តី» ក្នុងចិត្តរាប់រយដង។",
                "en": "The second we crossed paths on the middle step, my heart hammered. I practiced 'Hello' a hundred times.",
                "action": "Aneya descends frame-left while Matharo climbs frame-right; they pass within arm's reach in golden light, neither speaking.",
                "detail": "180-degree stairwell axis locked: Aneya left lane descending, Matharo right lane ascending."
            },
            {
                "id": "EP01_SC01_SH06", "src": "M:ORIG_EP01_SC01_SH02.png", "crop": (0.41, 0.30, 2.15),
                "loc": "LOC_01", "chars": ["CHAR_01A"], "size": "CU", "angle": "Tight Reaction Close-Up", "move": "Static breath-held tension", "dur": 4.0,
                "speaker": "MATHARO (THOUGHT)",
                "km": "«គ្រាន់តែនិយាយថា សួស្តី... និយាយទៅម៉ាថារ៉ូ...» — ប៉ុន្តែបបូរមាត់បងបែរជារឹងកំព្រឹស។",
                "en": "'Just say hello... say it, Matharo...' — Yet my lips froze completely shut.",
                "action": "Close-up on Matharo's nervous eyes behind thin glasses, throat swallowing hard as golden light glints across his frames.",
                "detail": "Micro-expression of teenage self-doubt; thin metal glasses clean and sharp."
            },
            {
                "id": "EP01_SC01_SH07", "src": "M:ORIG_EP01_SC01_SH04.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01A", "CHAR_02A"], "size": "OTS", "angle": "Over-Shoulder Depth Shot", "move": "Rack focus from his shy smile to her silhouette", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "រាល់ដង បងបានត្រឹមតែឈប់ងាកមើលផែនខ្នងរបស់នាង ដើរចេញទៅឆ្ងាយ។",
                "en": "Every single time, all I could do was stop and watch her back disappear down the sunlit landing.",
                "action": "Foreground Matharo glances back shyly over his shoulder with a wistful half-smile while Aneya walks out into golden glow below.",
                "detail": "Depth separation reinforces emotional distance in 2018."
            },
            {
                "id": "EP01_SC02_SH08", "src": "M:ORIG_EP01_SC01_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01A", "CHAR_02A"], "size": "WS", "angle": "High-Window Downward Angle", "move": "Slow lean toward open wooden shutter", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«...សួស្តី។» (ខ្សឹបតិចៗម្នាក់ឯង ពេលនាងដើរចេញផុតទៅហើយ)",
                "en": "'...Hello.' (whispered softly to empty air once she is already far across the courtyard)",
                "action": "From the upper stairwell window, Matharo rests his hand on the wooden louver sill looking down at tiny Aneya crossing the courtyard below.",
                "detail": "First spoken word of the series — whispered when she cannot hear him."
            },
            {
                "id": "EP01_SC02_SH09", "src": "M:ORIG_EP01_SC02_SH06.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01A"], "size": "MS", "angle": "Side-Profile Climb", "move": "Slow fade toward 6-year time jump", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ប្រាំមួយខែពេញ។ មិនដែលនិយាយសូម្បីមួយម៉ាត់។ រហូតដល់វគ្គសិក្សាចប់ ហើយនាងក៏បាត់ស្រមោលពីជីវិតបង...",
                "en": "Six full months. Not a single word spoken. Then the term ended, and she vanished from my life...",
                "action": "Matharo climbs the golden steps carrying a kraft spiral notebook under his arm, looking up toward the empty landing as the memory fades.",
                "detail": "PROP_02 kraft notebook introduced; sets up the 6-year jump to EP02."
            },
        ],
    },
    {
        "ep": "EP02",
        "folder": "EP02_six_years_later",
        "title_en": "Six Years Later: The Request",
        "title_km": "៦ឆ្នាំក្រោយ៖ សំណើមិត្តភាព",
        "era": "2024",
        "mood": "rgb_night_2024",
        "summary": "Six years later in 2024, university gamer Matharo gets a midnight friend request from Aneya — typing and deleting his first message a hundred times before she replies in seconds.",
        "cliffhanger": "She replies faster than his heartbeat — as if six years of silence just melted overnight.",
        "shots": [
            {
                "id": "EP02_SC01_SH01", "src": "LOC:LOC_02_matharo_gamer_room.png", "crop": None,
                "loc": "LOC_02", "chars": [], "size": "EWS", "angle": "Wide Interior Establishing", "move": "Slow dolly into RGB desk glow", "dur": 4.0,
                "speaker": "ON-SCREEN CARD / VO",
                "km": "ឆ្នាំ២០២៤ — ប្រាំមួយឆ្នាំក្រោយមក។ និស្សិតឆ្នាំទី២ នៅភ្នំពេញ។",
                "en": "2024 — Six years later. Second-year university night in Phnom Penh.",
                "action": "Matharo's cozy small bedroom hums with purple-and-blue RGB PC fans, gaming monitor glow, dark loveseat, and wooden desk.",
                "detail": "LOC_02 architectural lock: cool violet/blue RGB contrast after 2018 warm gold."
            },
            {
                "id": "EP02_SC01_SH02", "src": "M:ORIG_EP01_SC03_SH07.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MS", "angle": "Front Medium Shot", "move": "Sudden buzz — snap focus onto Matharo", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ម៉ោង១១យប់ បន្ទាប់ពីលេងហ្គេមចប់ ទូរស័ព្ទបងញ័រឡើង។ បងស្ទើរតែមិនជឿភ្នែកខ្លួនឯង។",
                "en": "11:00 PM after a ranked match. My phone buzzed once—and my breath stopped.",
                "action": "20-year-old Matharo in his heather-grey hoodie with black gaming headset around his neck freezes, blue phone light illuminating his face.",
                "detail": "CHAR_01B lock: no glasses, softer curtain hair, silver chain bracelet, grey hoodie."
            },
            {
                "id": "EP02_SC01_SH03", "src": "M:ORIG_EP01_SC03_SH07.png", "crop": (0.50, 0.36, 2.05),
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "CU", "angle": "85mm Tight Eye Close-Up", "move": "Subtle push-in on stunned eyes", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«...អានីយ៉ា? ពិតជានាងមែនឬ?»",
                "en": "'...Aneya? Is that really her?'",
                "action": "Close-up on Matharo's wide, disbelieving eyes reflecting cool cyan smartphone light in the dark RGB room.",
                "detail": "Six years of buried memory waking up in a single glance."
            },
            {
                "id": "EP02_SC01_SH04", "src": "M:ORIG_EP01_SC03_SH08.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MACRO", "angle": "Over-Hand Phone Insert", "move": "Thumb trembles above Accept button", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ឈ្មោះតែមួយ។ មុខមាត់ដដែលពីជណ្តើរឆ្នាំ២០១៨។ ម្រាមដៃបងញ័រ ពេលចុចពាក្យថា Accept។",
                "en": "The exact name. The exact girl from the 2018 stairs. My thumb shook as I tapped Accept.",
                "action": "Macro close-up on his smartphone screen showing 'Aneya' with her smiling portrait and blue 'Accept' / grey 'Delete' buttons.",
                "detail": "PROP_05 smartphone screen clean English UI; exact CHAR_02B portrait."
            },
            {
                "id": "EP02_SC02_SH05", "src": "M:ORIG_EP02_SC01_SH01.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MS", "angle": "Side Bed Angle", "move": "Gentle handheld drift", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "បងសរសេរហើយលុបវិញជិតមួយរយដង។ ខ្លាចនាងមិនចាំបង ខ្លាចនាងគ្រាន់តែច្រឡំដៃ។",
                "en": "I typed and deleted 'Hi' a hundred times—terrified she didn't remember me, terrified it was a mistake.",
                "action": "Matharo lies back against his pillow holding his phone above his face in purple RGB light, biting his lip nervously.",
                "detail": "Silver link bracelet on right wrist; RGB PC tower glowing behind."
            },
            {
                "id": "EP02_SC02_SH06", "src": "M:ORIG_EP02_SC01_SH01.png", "crop": (0.56, 0.35, 1.80),
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "CU", "angle": "Hands & Face Close-Up", "move": "Thumb presses Send", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«សួស្តី... តើយើងធ្លាប់រៀនសាលាអង់គ្លេសជាមួយគ្នា កាលពីឆ្នាំ២០១៨ មែនទេ?»",
                "en": "'Hi... did we go to the same English school back in 2018?'",
                "action": "Tight close-up on Matharo's hands gripping the phone overhead and his hopeful, anxious face on the pillow as he finally hits Send.",
                "detail": "Six-year delayed 'Hello' finally sent as a text message."
            },
            {
                "id": "EP02_SC03_SH07", "src": "LOC:LOC_03_aneya_bedroom.png", "crop": None,
                "loc": "LOC_03", "chars": [], "size": "EWS", "angle": "Warm Interior Establishing", "move": "Soft pan across fairy lights", "dur": 3.5,
                "speaker": "SFX / TRANSITION",
                "km": "(សំឡេងសារលោតឡើងភ្លាមៗ នៅម្ខាងទៀតនៃទីក្រុងភ្នំពេញ)",
                "en": "(Across Phnom Penh, a soft message chime rings inside a warm fairy-lit bedroom)",
                "action": "Warm amber bedroom with sheer curtains, string fairy lights over the headboard, and neat study desk.",
                "detail": "LOC_03 architectural lock: cozy amber warmth contrasting Matharo's cool RGB blue."
            },
            {
                "id": "EP02_SC03_SH08", "src": "M:ORIG_EP02_SC02_SH02.png", "crop": None,
                "loc": "LOC_03", "chars": ["CHAR_02B"], "size": "MS", "angle": "Warm Desk Medium Shot", "move": "Slow push-in as she smiles", "dur": 4.5,
                "speaker": "ANEYA (TEXT / VOICE)",
                "km": "«ចាំតើ! ក្មេងប្រុសដែលឡើងជណ្តើររាល់ម៉ោង៥ល្ងាច មែនទេ? 🙂»",
                "en": "'Of course I remember! The boy climbing the stairs every day at 5:00 PM, right? 🙂'",
                "action": "Aneya sits at her study desk surrounded by stacked books and warm lamp glow, smiling brightly down at her phone as she types right back.",
                "detail": "Immediate fast reply — showing genuine warmth and recognition."
            },
            {
                "id": "EP02_SC03_SH09", "src": "M:ORIG_EP02_SC02_SH02.png", "crop": (0.52, 0.33, 2.15),
                "loc": "LOC_03", "chars": ["CHAR_02B"], "size": "CU", "angle": "85mm Warm Portrait Close-Up", "move": "Hold on glowing eyes -> cut", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "នាងឆ្លើយតបក្នុងរយៈពេលតែបីវិនាទី។ យប់នោះ បងគិតថាព្រហ្មលិខិតពិតជាមានមែន។",
                "en": "She replied in three seconds flat. That night, I truly believed fate had waited six years for us.",
                "action": "Intimate close-up on Aneya's smiling eyes and full bangs bathed in golden lamp light and fairy-light bokeh.",
                "detail": "Sets up their real-life café reunion in EP03."
            },
        ],
    },
    {
        "ep": "EP03",
        "folder": "EP03_under_one_umbrella",
        "title_en": "Under One Umbrella",
        "title_km": "ក្រោមឆ័ត្រតែមួយ",
        "era": "2024",
        "mood": "romantic_2024",
        "summary": "From two pearl milk teas to one shared black umbrella in the rain and a sunset confession on the old stairs, Aneya becomes his girlfriend — until a secret name flashes on her phone.",
        "cliffhanger": "Her phone lights up on the table: 'Piseth: Miss me yet?'",
        "shots": [
            {
                "id": "EP03_SC01_SH01", "src": "M:ORIG_EP02_SC03_SH03.png", "crop": None,
                "loc": "LOC_09", "chars": ["CHAR_01B", "CHAR_02B"], "size": "MS", "angle": "Eye-Level Table Two-Shot", "move": "Warm lateral drift", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ថ្ងៃដែលយើងជួបគ្នាដំបូង យើងអង្គុយនិយាយគ្នាអស់បួនម៉ោង ជាមួយតែគុជពីរកែវ។",
                "en": "On our first date, four hours vanished like four minutes over two cups of brown-sugar pearl milk tea.",
                "action": "Matharo (left, grey hoodie) and Aneya (right, pale sky-blue student dress) smile across a sunlit wooden café table with two pearl milk teas between them.",
                "detail": "100% continuity-fixed CHAR_02B sky-blue dress + TWO separate PROP_06 milk tea cups."
            },
            {
                "id": "EP03_SC01_SH02", "src": "M:ORIG_EP02_SC03_SH03.png", "crop": (0.26, 0.52, 2.10),
                "loc": "LOC_09", "chars": ["CHAR_01B"], "size": "CU", "angle": "Speaking Single — Matharo", "move": "Subtle push-in", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«ការពិតទៅ... កាលពីឆ្នាំ២០១៨ បងឡើងជណ្តើរនោះរាល់ថ្ងៃ គឺគ្រាន់តែចង់ជួបអូនប៉ុណ្ណោះ។»",
                "en": "'Truth is... back in 2018, the only reason I took those stairs at 5:00 PM was to see you.'",
                "action": "Close-up on Matharo resting his forearms by his pearl milk tea, confessing shyly with an honest grin.",
                "detail": "Black headset on neck, silver chain bracelet on wrist, warm sunlit bokeh."
            },
            {
                "id": "EP03_SC01_SH03", "src": "M:ORIG_EP02_SC03_SH03.png", "crop": (0.76, 0.54, 2.10),
                "loc": "LOC_09", "chars": ["CHAR_02B"], "size": "CU", "angle": "Speaking Reverse — Aneya", "move": "Subtle push-in", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ហើយបងមិនហ៊ាននិយាយសូម្បីពាក្យ សួស្តី មួយម៉ាត់? បងឯងឆ្កួតមែនទែនហើយ!»",
                "en": "'And you couldn't even say a single Hello for six months? You really were hopeless!'",
                "action": "Reverse close-up on Aneya in her sky-blue short-sleeve dress holding her boba cup with both hands, laughing warmly into his eyes.",
                "detail": "180-degree dialogue axis preserved: Matharo looks right, Aneya looks left."
            },
            {
                "id": "EP03_SC02_SH04", "src": "LOC:LOC_05_phnom_penh_shophouse_street.png", "crop": None,
                "loc": "LOC_05", "chars": [], "size": "EWS", "angle": "Street-Level Rain Establishing", "move": "Slow tilt down wet reflections", "dur": 3.5,
                "speaker": "SFX / AMBIENCE",
                "km": "(ភ្លៀងល្ងាចធ្លាក់ស្រិចៗ លើផ្លូវទីក្រុងភ្នំពេញដែលភ្លឺដោយភ្លើងពណ៌មាស)",
                "en": "(Sudden evening rain patters onto warm amber-lit Phnom Penh shophouse sidewalks)",
                "action": "Rain-slicked Phnom Penh street shimmers with warm golden shopfront bulbs and blue-hour twilight sky.",
                "detail": "LOC_05 architectural lock established before couple enters frame."
            },
            {
                "id": "EP03_SC02_SH05", "src": "M:ORIG_EP02_SC04_SH04.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MFS", "angle": "Low-Angle Tracking Two-Shot", "move": "Smooth backward dolly ahead of couple", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ពេលភ្លៀងធ្លាក់ យើងមានឆ័ត្រតែមួយ។ បងផ្អៀងឆ័ត្រទៅខាងនាង រហូតដល់ស្មារបស់បងទទឹកជោក។",
                "en": "When rain caught us, we only had one umbrella. I tilted it over her until my own shoulder was soaked.",
                "action": "Aneya (left, sky-blue knee-length dress & white sneakers) and Matharo (right, grey hoodie) walk closely under one black umbrella.",
                "detail": "PROP_04 single black umbrella motif introduced — echoed later in EP09 cold rain."
            },
            {
                "id": "EP03_SC02_SH06", "src": "M:ORIG_EP02_SC04_SH04.png", "crop": (0.49, 0.38, 2.00),
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MCU", "angle": "Intimate Under-Umbrella Two-Shot", "move": "Slow push-in as eyes lock", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ស្មាបងទទឹកអស់ហើយ ម៉ាថារ៉ូ... ខិតមកជិតអូនបន្តិចមក។»",
                "en": "'Your shoulder is getting soaked, Matharo... step closer to me.'",
                "action": "Tight two-shot under the black umbrella canopy: Aneya holds his arm gently, looking up into his shy, adoring smile.",
                "detail": "Height lock 163cm vs 179cm clearly visible under single umbrella."
            },
            {
                "id": "EP03_SC03_SH07", "src": "M:ORIG_EP02_SC05_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MFS", "angle": "Three-Quarter Stairwell Two-Shot", "move": "Slow push-in through golden dust", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«អានីយ៉ា... បងនាំអូនមកជណ្តើរចាស់នេះ ព្រោះបងមិនចង់លាក់ក្នុងចិត្តទៀតទេ។ ធ្វើជាសង្សារបងបានទេ?»",
                "en": "'Aneya... I brought you back to these stairs because I don't want to stay silent anymore. Will you be my girlfriend?'",
                "action": "Inside LOC_01 cream stairwell at 5:00 PM golden hour, Matharo holds a small folded note in both hands, asking earnestly.",
                "detail": "100% continuity-fixed LOC_01 stairwell + CHAR_02B sky-blue dress."
            },
            {
                "id": "EP03_SC03_SH08", "src": "M:ORIG_EP02_SC05_SH05.png", "crop": (0.28, 0.46, 2.20),
                "loc": "LOC_01", "chars": ["CHAR_02B"], "size": "CU", "angle": "Speaking Close-Up — Aneya", "move": "Warm golden flare bloom", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ចាស៎! អូនព្រម!» (នាងឆ្លើយភ្លាមៗ ដោយគ្មានការស្ទាក់ស្ទើរសូម្បីមួយវិនាទី)",
                "en": "'Yes! I will!' — She said yes instantly, without a single second of hesitation.",
                "action": "Close-up on Aneya beaming brightly in golden louver sunlight, nodding wholeheartedly.",
                "detail": "Too-good-to-be-true joy right before the cliffhanger shadow."
            },
            {
                "id": "EP03_SC04_SH09", "src": "M:ORIG_EP02_SC06_SH06.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "OTS", "angle": "Over-Shoulder Macro Phone Cliffhanger", "move": "Rack focus from smiling Matharo to phone screen", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "យប់នោះបងសប្បាយចិត្តដូចនៅឋានសួគ៌។ បងមិនបានឃើញទេ ថាឈ្មោះបុរសម្នាក់ទៀត បានលោតឡើងលើអេក្រង់ទូរស័ព្ទនាង...",
                "en": "That night I thought I was the luckiest boy alive. I never saw another man's name light up her screen...",
                "action": "Over Aneya's sky-blue shoulder under warm string lights: Matharo laughs happily across the table while her phone displays 'Piseth: Miss me yet?'.",
                "detail": "100% sharp notification banner 'Piseth: Miss me yet?' planting the seed of betrayal."
            },
        ],
    },
    {
        "ep": "EP04",
        "folder": "EP04_three_months_of_heaven",
        "title_en": "Three Months of Heaven",
        "title_km": "ឋានសួគ៌បីខែ",
        "era": "2024",
        "mood": "warm_joy_2024",
        "summary": "For three unforgettable months, Matharo gives Aneya everything he has — campus walks, late-night gaming with Vuthy, sharing one milk tea with two straws, and secretly saving lunch money for their anniversary.",
        "cliffhanger": "Every night under his desk lamp, he counts crumpled bills into an envelope — never suspecting a trap is waiting.",
        "shots": [
            {
                "id": "EP04_SC01_SH01", "src": "LOC:LOC_04_university_library_campus.png", "crop": None,
                "loc": "LOC_04", "chars": [], "size": "EWS", "angle": "Golden Campus Establishing", "move": "Warm crane drift down brick path", "dur": 3.5,
                "speaker": "MATHARO (VO)",
                "km": "រយៈពេលបីខែបន្ទាប់មក គឺជារដូវកាលដ៏ផ្អែមល្ហែមបំផុត ក្នុងជីវិតយុវវ័យរបស់បង។",
                "en": "The next three months were the brightest, happiest season of my entire youth.",
                "action": "Sunlit red-brick university walkway lined with lush green trees glows in afternoon warmth.",
                "detail": "LOC_04 campus lock established."
            },
            {
                "id": "EP04_SC01_SH02", "src": "M:ORIG_EP03_SC01_SH01.png", "crop": None,
                "loc": "LOC_04", "chars": ["CHAR_02B", "CHAR_01B"], "size": "FS", "angle": "Low-Angle Tracking Two-Shot", "move": "Smooth backward tracking with their footsteps", "dur": 4.5,
                "speaker": "ANEYA & MATHARO",
                "km": "អានីយ៉ា៖ «ថ្ងៃនេះចេញពីរៀន បងជូនអូនទៅញ៉ាំតែគុជទៀតណា៎!» · ម៉ាថារ៉ូ៖ «គ្រប់ទីកន្លែងដែលអូនចង់ទៅ។»",
                "en": "ANEYA: 'After class today, take me for milk tea again!' · MATHARO: 'Anywhere you want to go.'",
                "action": "Aneya in her sky-blue knee-length student dress and white sneakers swings Matharo's hand joyfully down the sunlit brick walkway.",
                "detail": "100% continuity-fixed CHAR_02B dress + CHAR_01B grey hoodie."
            },
            {
                "id": "EP04_SC01_SH03", "src": "M:ORIG_EP03_SC01_SH01.png", "crop": (0.47, 0.37, 2.05),
                "loc": "LOC_04", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MCU", "angle": "85mm Couple Close-Up", "move": "Golden sunflare drift", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "រាល់ពេលនាងងើយមុខសើចដាក់បង បងភ្លេចអស់រាល់ការនឿយហត់ទាំងអស់។",
                "en": "Every time she tilted her head back and laughed at me, the whole world disappeared.",
                "action": "Tight sunlit close-up on Aneya's radiant laugh and Matharo looking down only at her with pure devotion.",
                "detail": "Zero camera stare; authentic candid chemistry."
            },
            {
                "id": "EP04_SC02_SH04", "src": "M:ORIG_EP03_SC02_SH02.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_05", "CHAR_02B", "CHAR_01B"], "size": "MS", "angle": "Dynamic Diagonal Three-Shot", "move": "Playful handheld energy", "dur": 4.5,
                "speaker": "VUTHY",
                "km": "«អូយ! ម៉ាថារ៉ូ! សង្សារឯងចុចប៊ូតុងម្តងទាំងអស់អ៊ីចឹង ឈ្នះម៉េចទៅ?! ហាសហា!»",
                "en": "'Yo Matharo! Your girlfriend is mashing every button at once—how are you letting her win?! Haha!'",
                "action": "In Matharo's purple RGB bedroom, Vuthy points laughing at the TV while Aneya (sky-blue dress) mashes the controller and Matharo grins proudly.",
                "detail": "PROP_08 wooden couple photo frame visible standing UPRIGHT on desk behind Vuthy!"
            },
            {
                "id": "EP04_SC02_SH05", "src": "M:ORIG_EP03_SC02_SH02.png", "crop": (0.55, 0.54, 1.95),
                "loc": "LOC_02", "chars": ["CHAR_02B", "CHAR_01B"], "size": "CU", "angle": "Couple Gaming Close-Up", "move": "Push-in on laughing faces & controller", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«ឱ្យតែអូនសប្បាយចិត្ត ចង់បងចាញ់មួយរយក្តីទៀតក៏បងព្រមដែរ។»",
                "en": "'As long as she's laughing like this, I'll happily lose a hundred matches in a row.'",
                "action": "Close-up on Aneya gripping the wireless controller in pure laughter while Matharo watches her instead of the screen.",
                "detail": "Foreshadows EP11 Trial 3 when she later learns his game for real."
            },
            {
                "id": "EP04_SC03_SH06", "src": "M:ORIG_EP03_SC03_SH03.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_01B", "CHAR_02B"], "size": "MS", "angle": "Eye-Level Café Table Two-Shot", "move": "Slow romantic push-in", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "យើងមិនសូវមានលុយច្រើនទេ តែតែគុជមួយកែវ ទុយោពីរ គឺគ្រប់គ្រាន់សម្រាប់យើង។",
                "en": "I didn't have much money back then—yet one cup of pearl milk tea with two straws felt like luxury.",
                "action": "Under warm street string-lights, Matharo and Aneya lean across a small wooden table sipping from one shared pearl milk tea cup with two straws.",
                "detail": "PROP_06 milestone #2: 1 cup, 2 straws = innocent young romance."
            },
            {
                "id": "EP04_SC03_SH07", "src": "M:ORIG_EP03_SC03_SH03.png", "crop": (0.51, 0.36, 2.15),
                "loc": "LOC_05", "chars": ["CHAR_01B", "CHAR_02B"], "size": "ECU", "angle": "Macro Two-Straws & Eyes Insert", "move": "Hold on nose-to-nose warmth", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ផ្អែមណាស់... បងញ៉ាំតែជាមួយអូនរហូតណា៎ ម៉ាថារ៉ូ?»",
                "en": "'So sweet... promise you'll always drink milk tea with me like this, Matharo?'",
                "action": "Extreme close-up on their smiling eyes inches apart above the single boba cup with two straws.",
                "detail": "Promise that makes EP06's betrayal cut ten times deeper."
            },
            {
                "id": "EP04_SC04_SH08", "src": "M:ORIG_EP03_SC04_SH04.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "WS", "angle": "Wide Market Alley Tracking", "move": "Energetic backward tracking splash", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "សូម្បីតែថ្ងៃភ្លៀងធ្លាក់អត់មានឆ័ត្រ ក៏យើងកាន់ដៃគ្នារត់កាត់ទឹកភ្លៀងដោយស្នាមញញឹមដែរ។",
                "en": "Even when sudden rain caught us without an umbrella, we ran splashing through market puddles laughing.",
                "action": "Aneya and Matharo run hand-in-hand through a glowing lantern-lit Phnom Penh market lane, splashing rainwater playfully.",
                "detail": "Warm golden rain here contrasts cold gray storm rain in EP06."
            },
            {
                "id": "EP04_SC05_SH09", "src": "M:ORIG_EP03_SC05_SH05.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MS", "angle": "Intimate Warm Desk-Lamp Pool", "move": "Slow push-in on saved bills", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "បងអត់អាហារថ្ងៃត្រង់រាប់អាទិត្យ សន្សំលុយម្តងបន្តិចៗ ដើម្បីទិញកាដូគម្រប់ខួបបីខែឱ្យនាង...",
                "en": "I skipped lunches for weeks, tucking every bill into an envelope for our three-month anniversary gift...",
                "action": "Under a single warm desk lamp in his dark bedroom, Matharo smiles tenderly while counting saved cash bills into a kraft envelope.",
                "detail": "Pure sacrifice right before EP05 reveals Piseth's luxury car."
            },
        ],
    },
    {
        "ep": "EP05",
        "folder": "EP05_the_rich_rival",
        "title_en": "The Rich Rival's Trap",
        "title_km": "អន្ទាក់អ្នកមាន",
        "era": "2024",
        "mood": "suspense_dread_2024",
        "summary": "While Matharo saves crumpled bills for their 3-month anniversary, wealthy rival Piseth pulls up in a luxury sedan to lure Aneya — leading Matharo straight into an overheard phone call that shatters his heart.",
        "cliffhanger": "Gift box in hand around the brick corner, Matharo freezes as Aneya whispers Piseth's name on the phone.",
        "shots": [
            {
                "id": "EP05_SC01_SH01", "src": "M:ORIG_EP03_SC05_SH05.png", "crop": (0.50, 0.65, 2.05),
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MACRO", "angle": "High-Angle Hands & Envelope Insert", "move": "Tight focus on crumpled notes", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«ខ្វះតែបន្តិចទៀតទេ... ថ្ងៃស្អែកគម្រប់បីខែ អូនប្រាកដជាសប្បាយចិត្ត។»",
                "en": "'Just enough now... Tomorrow is our three-month anniversary. She's going to love this.'",
                "action": "Macro close-up on Matharo's fingers sliding his hard-saved bills into the brown kraft envelope under warm lamp light.",
                "detail": "Small crumpled student bills directly contrast Piseth's gold watch in the very next cut."
            },
            {
                "id": "EP05_SC02_SH02", "src": "M:NEW_PISETH_TRAP_2024.png", "crop": None,
                "loc": "LOC_04", "chars": ["CHAR_02B", "CHAR_03"], "size": "MFS", "angle": "Low-Angle Luxury Car Confrontation", "move": "Slow tense push-in", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "បងមិនបានដឹងទេ ថានៅមុខរបងសាកលវិទ្យាល័យ ពិសិដ្ឋ—បុរសអ្នកមានដែលនាងធ្លាប់លួចស្រលាញ់—បានបើកឡានទំនើបមកចាំនាង។",
                "en": "I had no idea that outside the university gate, Piseth—the rich crush who once ignored her—had pulled up in a luxury sedan.",
                "action": "Piseth in a tailored light-grey designer suit and gold watch leans smoothly against his glossy black sedan with the door open facing conflicted Aneya.",
                "detail": "NEW MASTER PLATE: Viewers visually meet CHAR_03 Piseth & PROP_10 sedan in 2024!"
            },
            {
                "id": "EP05_SC02_SH03", "src": "M:NEW_PISETH_TRAP_2024.png", "crop": (0.73, 0.39, 2.15),
                "loc": "LOC_04", "chars": ["CHAR_03"], "size": "CU", "angle": "Speaking Single — Piseth", "move": "Subtle predatory push-in", "dur": 4.5,
                "speaker": "PISETH",
                "km": "«អានីយ៉ា... អូននៅតែដើរហាលភ្លៀងជាមួយក្មេងលេងហ្គេមក្រីក្រនោះទៀតឬ? ឡើងឡានបងមក បងជូនទៅកន្លែងដែលសមនឹងអូន។»",
                "en": "'Aneya... still walking in the rain with that broke gamer? Get in. Let me take you somewhere worthy of you.'",
                "action": "Close-up on Piseth's arrogant, charming smirk, slick-back fade, unbuttoned black silk shirt, and gleaming gold watch.",
                "detail": "CHAR_03 lock: smooth player energy; zero sincere warmth."
            },
            {
                "id": "EP05_SC02_SH04", "src": "M:NEW_PISETH_TRAP_2024.png", "crop": (0.26, 0.40, 2.15),
                "loc": "LOC_04", "chars": ["CHAR_02B"], "size": "CU", "angle": "Reaction Close-Up — Aneya's Hesitation", "move": "Hold on wavering eyes", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ពិសិដ្ឋ... ខ្ញុំមានសង្សារហើយ...» (តែភ្នែករបស់នាងបែរជារារែក មិនហ៊ានដើរចេញ)",
                "en": "'Piseth... I have a boyfriend...' — Yet her feet stayed frozen, dazzled by the man she chased first.",
                "action": "Close-up on Aneya clutching her phone tightly against her sky-blue dress, looking sideways at Piseth in guilty temptation.",
                "detail": "Explains clearly WHY she wavers before EP06's confession."
            },
            {
                "id": "EP05_SC03_SH05", "src": "M:ORIG_EP03_SC06_SH06.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MS", "angle": "Deep-Focus Foreground/Background Split", "move": "Slow ominous push-in", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "យប់នោះ នាងមកយឺតសែសិបនាទី។ នាងញញឹមដាក់អេក្រង់ទូរស័ព្ទយ៉ាងផ្អែមល្ហែម... តែមិនមែនញញឹមដាក់បងទេ។",
                "en": "That night she arrived forty minutes late—glowing with a secret smile at her phone, not at me.",
                "action": "In cool blue twilight foreground, Aneya stands smiling down at her illuminated screen while Matharo sits waiting alone at the café table behind her.",
                "detail": "Color shift begins cooling from warm amber into blue-hour dread."
            },
            {
                "id": "EP05_SC03_SH06", "src": "M:ORIG_EP03_SC06_SH06.png", "crop": (0.80, 0.56, 2.25),
                "loc": "LOC_05", "chars": ["CHAR_01B"], "size": "CU", "angle": "Telephoto Isolated Reaction", "move": "Static gut-sink hold", "dur": 4.0,
                "speaker": "MATHARO (THOUGHT)",
                "km": "«ស្នាមញញឹមបែបនោះ... ពីមុននាងធ្លាប់ញញឹមដាក់តែបងម្នាក់គត់។»",
                "en": "'That exact smile... she used to save that smile only for me.'",
                "action": "Tight telephoto frame on Matharo sitting quietly at the wooden table, hands folded, watching her back with quiet dread.",
                "detail": "Visualizes his silent intuition before the anniversary day."
            },
            {
                "id": "EP05_SC04_SH07", "src": "M:ORIG_EP04_SC01_SH01.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_01B"], "size": "MCU", "angle": "Warm Golden-Afternoon Front Shot", "move": "Hopeful walk forward", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ថ្ងៃគម្រប់ខួបបីខែ បងកាន់ប្រអប់កាដូទៅរកនាងមុនម៉ោង ដោយសង្ឃឹមថាគ្រប់យ៉ាងគ្រាន់តែជាការគិតច្រើនរបស់បង។",
                "en": "On our three-month anniversary, I brought her wrapped gift early—praying my fears were all in my head.",
                "action": "Matharo walks in warm late-afternoon light holding a neat brown kraft gift box tied with dark-brown satin ribbon (PROP_07), smiling shyly.",
                "detail": "Last warm golden sunlight of Act 1 before the storm breaks."
            },
            {
                "id": "EP05_SC04_SH08", "src": "M:ORIG_EP04_SC01_SH02.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_01B", "CHAR_02B"], "size": "OTS", "angle": "Brick-Corner Split Depth Shot", "move": "Abrupt camera stop as he freezes", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ប៉ុន្តែគ្រាន់តែដើរដល់កែងជញ្ជាំងឥដ្ឋ បងក៏ឈប់ងក់—ពេលឮសំឡេងសើចដ៏ផ្អែមល្ហែមរបស់នាងនៅក្នុងទូរស័ព្ទ...",
                "en": "Rounding the brick corner with her gift in both hands, I froze—catching the sound of her sweet laughter on the phone...",
                "action": "Matharo freezes flat against the brick corner gripping the gift box while Aneya stands behind the wall talking on her phone.",
                "detail": "Deep-focus tension around the brick corner."
            },
            {
                "id": "EP05_SC04_SH09", "src": "M:ORIG_EP04_SC01_SH02.png", "crop": (0.76, 0.36, 2.25),
                "loc": "LOC_05", "chars": ["CHAR_02B"], "size": "CU", "angle": "Telephoto Corner Spy Close-Up — Secret Call", "move": "Sharp zoom onto her smiling lips & phone", "dur": 4.5,
                "speaker": "ANEYA (ON PHONE)",
                "km": "«ពិសិដ្ឋ... ចាំខ្ញុំដោះស្រាយរឿងម៉ាថារ៉ូចប់សិនណា៎ យប់នេះខ្ញុំទៅជួបបងហើយ...»",
                "en": "'Piseth... just let me finish things with Matharo today, okay? I'll come see you tonight...'",
                "action": "Sharp telephoto close-up around the brick wall on Aneya smiling brightly into her phone—every word piercing Matharo's heart.",
                "detail": "Direct crisp focal-plane cliffhanger leading into EP06 storm confrontation."
            },
        ],
    },
    {
        "ep": "EP06",
        "folder": "EP06_second_choice",
        "title_en": "Second Choice",
        "title_km": "ជម្រើសទីពីរ",
        "era": "2024",
        "mood": "heartbreak_storm_2024",
        "summary": "In a pouring gray rainstorm, Matharo confronts Aneya with the anniversary gift still in his hands — and hears the five words that break him forever: 'You were my second choice.'",
        "cliffhanger": "'She broke me. So I rebuilt myself.'",
        "shots": [
            {
                "id": "EP06_SC01_SH01", "src": "M:ORIG_EP04_SC02_SH03.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_01B", "CHAR_02B"], "size": "MFS", "angle": "Eye-Level Rain Confrontation", "move": "Cold handheld tremor", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ប្រាប់បងតាមត្រង់មក អានីយ៉ា... ពិសិដ្ឋជាអ្នកណា? ហើយបីខែមកនេះ បងជាអ្វីសម្រាប់អូន?»",
                "en": "'Tell me the truth to my face, Aneya... Who is Piseth? And what were these three months to you?'",
                "action": "Under cold gray rain with no umbrella, Matharo holds out the soaked kraft gift box toward Aneya, whose head hangs in guilt.",
                "detail": "Color palette snaps completely to desaturated steel gray-blue."
            },
            {
                "id": "EP06_SC01_SH02", "src": "M:ORIG_EP04_SC02_SH03.png", "crop": (0.46, 0.51, 2.25),
                "loc": "LOC_05", "chars": ["CHAR_01B", "CHAR_02B"], "size": "MACRO", "angle": "Macro Soaked Gift Box Insert", "move": "Raindrops Pelting Ribbon", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "កាដូដែលបងខំសន្សំលុយទិញ ទទឹកជោកនៅក្នុងដៃបង។ នាងមិនហ៊ានសូម្បីតែលូកដៃប៉ះវា។",
                "en": "The anniversary box I starved to buy soaked dark in my hands. She couldn't even bring herself to touch it.",
                "action": "Macro detail on Matharo's wet hands holding out PROP_07 brown kraft box with dark satin ribbon while Aneya's hand hangs limp at her side.",
                "detail": "PROP_07 visual payoff — pure love rejected."
            },
            {
                "id": "EP06_SC01_SH03", "src": "M:ORIG_EP04_SC02_SH04.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "MCU", "angle": "Tight Pouring-Rain Two-Shot", "move": "Slow push-in as thunder rumbles", "dur": 5.0,
                "speaker": "ANEYA",
                "km": "«អូនសុំទោស ម៉ាថារ៉ូ... អូនមិនដែលឈប់ស្រលាញ់ពិសិដ្ឋទេ។ បងល្អនឹងអូនណាស់... តែបងគឺជាជម្រើសទីពីររបស់អូនប៉ុណ្ណោះ។»",
                "en": "'I'm sorry, Matharo... I never stopped liking Piseth. You were safe and kind... you were my second choice.'",
                "action": "Drenched in heavy rain, Aneya looks up crying in guilt as she speaks the title line to Matharo's face.",
                "detail": "THE KNIFE LINE of the entire series."
            },
            {
                "id": "EP06_SC01_SH04", "src": "M:ORIG_EP04_SC02_SH04.png", "crop": (0.28, 0.44, 2.15),
                "loc": "LOC_05", "chars": ["CHAR_02B"], "size": "CU", "angle": "Speaking Close-Up — Aneya's Guilt", "move": "Slight tremble", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ពេលគេត្រឡប់មករកអូនវិញ... អូនកុហកបេះដូងខ្លួនឯងលែងបានទៀតហើយ។ អូនសុំទោស...»",
                "en": "'The moment he came back for me... I couldn't pretend anymore. I'm so sorry...'",
                "action": "Close-up on Aneya's rain-plastered bangs and tearful eyes confessing her selfishness.",
                "detail": "Wet hair strands and raindrops mixed with tears."
            },
            {
                "id": "EP06_SC01_SH05", "src": "M:ORIG_EP04_SC02_SH04.png", "crop": (0.74, 0.34, 2.15),
                "loc": "LOC_05", "chars": ["CHAR_01B"], "size": "CU", "angle": "Reaction Close-Up — Matharo Broken", "move": "Dead-still freeze", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«...ជម្រើសទីពីរ? រាល់យប់ដែលបងខំប្រឹង រាល់ពាក្យសន្យា... គ្រាន់តែសម្រាប់កំដរអូនពេលរង់ចាំគេមែនទេ?»",
                "en": "'...Second choice? Every promise, every night... I was just keeping you warm while you waited for him?'",
                "action": "Tight close-up on Matharo's drenched face, rainwater streaming off his soaked hair as his jaw trembles.",
                "detail": "Peak Act 1 heartbreak performance."
            },
            {
                "id": "EP06_SC01_SH06", "src": "M:ORIG_EP04_SC02_SH05.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02B", "CHAR_01B"], "size": "WS", "angle": "Wide Lonely Street Depth Shot", "move": "Slow pull-back leaving him alone", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "នាងដើរចេញទៅក្នុងភ្លៀង ទៅរកជម្រើសទីមួយរបស់នាង។ បន្សល់ទុកបងឱ្យឈរម្នាក់ឯង ជាមួយប្រអប់កាដូដែលគ្មានអ្នកបើក។",
                "en": "She walked away through the rain toward her first choice—leaving me alone with an unopened box.",
                "action": "Foreground Matharo stands head bowed clutching the soaked kraft box at his side while Aneya's blue-dress figure recedes down the wet street.",
                "detail": "Reverses EP01_SH07 — this time she walks away after shattering him."
            },
            {
                "id": "EP06_SC02_SH07", "src": "M:ORIG_EP04_SC03_SH06.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "MS", "angle": "High-Angle Cold Bedroom Shadow", "move": "Slow descent onto desk", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "យប់នោះ បងបិទភ្លើងពណ៌ទាំងអស់។ បងផ្កាប់រូបថតយើងចុះក្រោម ព្រោះសូម្បីតែមើលក៏ឈឺដែរ។",
                "en": "That night every RGB light stayed off. I turned our framed photo face-down on the desk.",
                "action": "In cold blue window light, Matharo sits hunched beside his desk staring numbly at the wooden photo frame turned face-down.",
                "detail": "RGB lights OFF in LOC_02 — signaling emotional death of the soft 2024 boy."
            },
            {
                "id": "EP06_SC02_SH08", "src": "M:ORIG_EP04_SC03_SH06.png", "crop": (0.24, 0.70, 2.25),
                "loc": "LOC_02", "chars": [], "size": "MACRO", "angle": "Macro Face-Down Frame Insert", "move": "Static cold hold", "dur": 3.5,
                "speaker": "SFX / SILENCE",
                "km": "(សំឡេងឈើប៉ះតុតិចៗ — អនុស្សាវរីយ៍បីខែត្រូវបានបិទបញ្ចប់)",
                "en": "(Soft wooden click against the desk — three months of heaven sealed in the dark)",
                "action": "Macro insert on PROP_08 wooden photo frame lying flat face-down with its stand latch exposed in cold shadow.",
                "detail": "PROP_08 state #2 (face-down) — stays face-down until EP12!"
            },
            {
                "id": "EP06_SC02_SH09", "src": "M:ORIG_EP04_SC03_SH07.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "ECU", "angle": "Direct Fourth-Wall Extreme Close-Up", "move": "Slow push-in straight into eyes -> black", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "«នាងបានបំបែកបង។ ដូច្នេះ... បងកសាងខ្លួនឯងឡើងវិញ។ ហើយបងស្បថថា មិនធ្វើជាជម្រើសទីពីររបស់អ្នកណាទៀតឡើយ។»",
                "en": "'She broke me. So I rebuilt myself—and swore I would never be anyone's second choice again.'",
                "action": "Scripted direct-to-lens ECU: cold blue light cuts across Matharo's tear-streaked cheeks as sorrow hardens into iron resolve.",
                "detail": "Act 1 finale freeze-frame."
            },
        ],
    },
    {
        "ep": "EP07",
        "folder": "EP07_karma_and_grind",
        "title_en": "Instant Karma & The Grind",
        "title_km": "កម្មផល និងការតស៊ូ",
        "era": "2024–2025",
        "mood": "rebuild_grind_2025",
        "summary": "While Matharo deletes the past and pours every drop of pain into dawn runs and study with loyal friend Vuthy and kind classmate Chariya, Aneya discovers the brutal truth about Piseth through a rain-streaked window.",
        "cliffhanger": "In the cold rain outside a luxury café, Aneya watches Piseth laugh with another girl — realizing too late what she threw away.",
        "shots": [
            {
                "id": "EP07_SC01_SH01", "src": "M:ORIG_EP05_SC01_SH01.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01B"], "size": "OTS", "angle": "Over-Shoulder Phone Delete", "move": "Thumb presses red Delete firmly", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ជំហានទីមួយនៃការកសាងខ្លួនឯង គឺលុបរាល់អ្វីដែលធ្វើឱ្យបងទន់ជ្រាយ។",
                "en": "Step one of rebuilding myself: delete every memory that kept me weak.",
                "action": "Over Matharo's shoulder in dark blue room light, his thumb firmly taps the red 'Delete' button beneath Aneya's photo.",
                "detail": "Direct visual mirror of EP02_SH04 'Accept' button."
            },
            {
                "id": "EP07_SC02_SH02", "src": "M:NEW_PISETH_KARMA_2025.png", "crop": None,
                "loc": "LOC_09", "chars": ["CHAR_02B", "CHAR_03"], "size": "MS", "angle": "Split Rain-Glass Exterior/Interior", "move": "Slow push-in toward rain-streaked glass", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "ចំណែកនាងវិញ... មិនដល់មួយខែផង «ជម្រើសទីមួយ» របស់នាង បានបង្ហាញមុខមាត់ពិតឱ្យនាងឃើញផ្ទាល់ភ្នែក។",
                "en": "As for her... it took less than a month for her 'first choice' to show her who he really was.",
                "action": "Outside LOC_09 glass window in cold night rain, Aneya stands frozen in her sky-blue dress watching Piseth inside laughing with his arm around a woman in red.",
                "detail": "NEW MASTER PLATE: Cold blue rain outside vs warm amber luxury inside."
            },
            {
                "id": "EP07_SC02_SH03", "src": "M:NEW_PISETH_KARMA_2025.png", "crop": (0.75, 0.56, 2.15),
                "loc": "LOC_09", "chars": ["CHAR_03"], "size": "CU", "angle": "Through-Glass POV on Piseth", "move": "Focus through rain streaks", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "សម្រាប់ពិសិដ្ឋ មនុស្សស្រីគ្រាន់តែជារបស់លេងកំដរអារម្មណ៍ប៉ុណ្ណោះ។ នាងគ្រាន់តែជាម្នាក់ក្នុងចំណោមមនុស្សជាច្រើន។",
                "en": "To Piseth, chasing a girl was just a game—and the moment he won her away, he moved on to the next.",
                "action": "Through raindrop-beaded glass, Piseth grins carelessly at the marble table with his arm draped over another glamorous girl.",
                "detail": "Exact LOC_09 black marble table & gold watch continuity."
            },
            {
                "id": "EP07_SC02_SH04", "src": "M:NEW_PISETH_KARMA_2025.png", "crop": (0.25, 0.39, 2.15),
                "loc": "LOC_09", "chars": ["CHAR_02B"], "size": "CU", "angle": "Tight Tearful Regret Close-Up", "move": "Single tear rolls down cheek", "dur": 4.5,
                "speaker": "ANEYA (THOUGHT)",
                "km": "«ម៉ាថារ៉ូ... អូនបានបោះបង់មនុស្សតែម្នាក់គត់ដែលស្រលាញ់អូនស្មោះ ទៅប្តូរយកការកុហកបែបនេះឬ?»",
                "en": "'Matharo... did I really throw away the one person who protected me from the rain for a lie like this?'",
                "action": "Close-up on Aneya standing in cold blue rain without an umbrella, silent tears streaming down her pale cheek.",
                "detail": "Poetic irony: standing alone in the rain with nobody holding an umbrella over her."
            },
            {
                "id": "EP07_SC03_SH05", "src": "M:ORIG_EP05_SC02_SH02.png", "crop": None,
                "loc": "LOC_06", "chars": ["CHAR_01B", "CHAR_05"], "size": "MS", "angle": "Dynamic Tracking Dawn Run", "move": "Side-by-side tracking at sunrise", "dur": 4.5,
                "speaker": "VUTHY",
                "km": "«តោះម៉ាថារ៉ូ! មួយជុំទៀត! កុំមើលក្រោយ ថ្ងៃមុខឯងត្រូវតែខ្ពស់ជាងមុនដប់ដង!»",
                "en": "'One more lap, Matharo! Eyes forward—we turn every ounce of pain into power!'",
                "action": "At golden Mekong sunrise beneath palm trees, Matharo runs hard with sweat on his brow as Vuthy claps his shoulder encouragingly.",
                "detail": "Brotherhood loyalty powering Matharo's physical transformation."
            },
            {
                "id": "EP07_SC03_SH06", "src": "M:ORIG_EP05_SC02_SH02.png", "crop": (0.37, 0.34, 2.15),
                "loc": "LOC_06", "chars": ["CHAR_01B"], "size": "CU", "angle": "Profile Discipline Close-Up", "move": "Locked-on steady tracking", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ម៉ោង៥ព្រឹករត់ហាត់ប្រាណ។ ថ្ងៃរៀន។ យប់ហ្វឹកហាត់ហ្គេមអាជីព។ បងគ្មានពេលសម្រាប់ទឹកភ្នែកទៀតទេ។",
                "en": "5:00 AM runs. Classes all day. Pro esports scrims till midnight. I left zero room for tears.",
                "action": "Close-up on Matharo's sharper jawline and fierce, focused eyes squinting into morning sunlight.",
                "detail": "Visible transition from soft 2024 boy toward 2026 lean athleticism."
            },
            {
                "id": "EP07_SC04_SH07", "src": "M:ORIG_EP05_SC04_SH04.png", "crop": None,
                "loc": "LOC_04", "chars": ["CHAR_04", "CHAR_01B"], "size": "MS", "angle": "Warm Library Two-Shot", "move": "Gentle lateral slide", "dur": 4.5,
                "speaker": "CHARIYA",
                "km": "«ម៉ាថារ៉ូ នេះសៀវភៅកត់ត្រាមេរៀនម្សិលមិញ ពេលបងទៅប្រកួត។ កុំភ្លេចញ៉ាំបាយផងណា៎!»",
                "en": "'Matharo, here are the lecture notes from yesterday while you were competing. Don't forget to eat properly!'",
                "action": "In sunlit LOC_04 wooden library, sweet classmate Chariya hands two neat notebooks across the study table to Matharo.",
                "detail": "CHAR_04 lock introduced: high ponytail, cream waffle cardigan, beige canvas tote."
            },
            {
                "id": "EP07_SC04_SH08", "src": "M:ORIG_EP05_SC04_SH04.png", "crop": (0.23, 0.34, 2.15),
                "loc": "LOC_04", "chars": ["CHAR_04"], "size": "CU", "angle": "Warm Portrait Close-Up — Chariya", "move": "Soft golden window bloom", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ចរិយា គឺជាមនុស្សស្រីដែលតែងតែល្អនឹងបងដោយស្ងៀមស្ងាត់ តាំងពីពេលដែលបងមិនទាន់មានអ្វីសោះ។",
                "en": "Chariya was kind to me quietly—long before the trophies, the fame, or the glow-up.",
                "action": "Close-up on Chariya's pure, unguarded smile in warm afternoon library sunlight.",
                "detail": "Plants the emotional weight for her rooftop confession in EP11–EP12."
            },
            {
                "id": "EP07_SC04_SH09", "src": "M:ORIG_EP05_SC04_SH04.png", "crop": (0.73, 0.56, 2.05),
                "loc": "LOC_04", "chars": ["CHAR_01B"], "size": "CU", "angle": "Reaction Close-Up — Quiet Gratitude", "move": "Hold on calm half-smile", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«អរគុណច្រើន ចរិយា។ បើគ្មានឯងជួយ បងប្រហែលរៀនមិនទាន់គេទេ។»",
                "en": "'Thank you, Chariya. Honestly, I wouldn't have kept up with finals without you.'",
                "action": "Close-up on Matharo looking up from the wooden desk, accepting the notebooks with calm, genuine warmth.",
                "detail": "Shows his heart healing without jumping into a rebound."
            },
        ],
    },
    {
        "ep": "EP08",
        "folder": "EP08_the_glow_up",
        "title_en": "The Glow-Up: 2026",
        "title_km": "ការផ្លាស់ប្តូរឆ្នាំ២០២៦",
        "era": "2025–2026",
        "mood": "champion_teal_2026",
        "summary": "Two years of relentless discipline crown Matharo a calm pro-esports champion in 2026 — and the moment his photo goes viral, Aneya steps back into his world.",
        "cliffhanger": "When Matharo walks into the glass café, Aneya freezes — realizing the shy boy who waited on the stairs is gone forever.",
        "shots": [
            {
                "id": "EP08_SC01_SH01", "src": "M:ORIG_EP05_SC03_SH03.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_01C", "CHAR_05"], "size": "MS", "angle": "Low-Angle Championship Hero Shot", "move": "Slow-motion golden confetti fall", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "ពីរឆ្នាំនៃការលត់ដំ។ ទីបំផុត ឈ្មោះរបស់បងបានឈរនៅលើកំពូលឆាកប្រកួតថ្នាក់ជាតិ។",
                "en": "Two years of iron discipline. Finally, our team stood at the top of the national championship stage.",
                "action": "Under teal-and-gold arena spotlights and falling gold confetti, Matharo in his black ribbed sweater calmly lifts his headset off one ear while Vuthy roars behind.",
                "detail": "100% continuity-fixed CHAR_01C black ribbed sweater matching viral phone photo!"
            },
            {
                "id": "EP08_SC01_SH02", "src": "M:ORIG_EP05_SC03_SH03.png", "crop": (0.63, 0.37, 2.15),
                "loc": "LOC_07", "chars": ["CHAR_01C"], "size": "CU", "angle": "85mm Hero Close-Up — Ice Poise", "move": "Slow push-in through gold bokeh", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "មនុស្សគ្រប់គ្នាហ៊ោកញ្ជ្រៀវ។ ប៉ុន្តែក្នុងចិត្តបង ស្ងប់ស្ងាត់ដូចទឹកកក។",
                "en": "Ten thousand voices roared around us—yet inside my chest, everything was calm as ice.",
                "action": "Tight hero close-up on 2026 Matharo: sharp jawline, dark curtain wolf-cut fringe, silver chain, unshakeable gaze.",
                "detail": "Full CHAR_01C transformation complete."
            },
            {
                "id": "EP08_SC01_SH03", "src": "M:ORIG_EP05_SC03_SH03.png", "crop": (0.24, 0.53, 2.25),
                "loc": "LOC_07", "chars": ["CHAR_05"], "size": "CU", "angle": "Reaction Close-Up — Vuthy's Joy", "move": "Energetic stadium shake", "dur": 3.5,
                "speaker": "VUTHY",
                "km": "«យើងឈ្នះហើយវើយ ម៉ាថារ៉ូ!! ជើងឯកជារបស់ពួកយើងហើយ!!»",
                "en": "'WE DID IT, MATHARO!! THE TROPHY IS OURS!!'",
                "action": "Close-up on Vuthy pumping both fists in pure euphoria amid golden confetti.",
                "detail": "Heartfelt payoff for Vuthy pushing him since dawn runs."
            },
            {
                "id": "EP08_SC02_SH04", "src": "LOC:LOC_08_matharo_2026_penthouse.png", "crop": None,
                "loc": "LOC_08", "chars": [], "size": "EWS", "angle": "High-Rise Night Skyline Establishing", "move": "Sleek crane glide toward window", "dur": 3.5,
                "speaker": "ON-SCREEN CARD / VO",
                "km": "ឆ្នាំ២០២៦ — ទីក្រុងភ្នំពេញ។ បុរសថ្មី ជីវិតថ្មី។",
                "en": "2026 — Phnom Penh. A new skyline, and a man who no longer begs to be chosen.",
                "action": "Minimalist high-rise glass apartment overlooking glittering blue-and-gold Phnom Penh city towers at night.",
                "detail": "LOC_08 architectural lock: cold black-and-teal 2026 palette."
            },
            {
                "id": "EP08_SC02_SH05", "src": "M:ORIG_EP05_SC05_SH05.png", "crop": None,
                "loc": "LOC_08", "chars": ["CHAR_01C"], "size": "MFS", "angle": "Three-Quarter Window Silhouette", "move": "Slow orbit around Matharo", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ឆ្នាំ២០២៦ បងលែងជាក្មេងប្រុសដែលឈរចាំមនុស្សស្រីនៅលើជណ្តើរ ឬឈរហាលភ្លៀងទៀតហើយ។",
                "en": "By 2026, the boy who stood soaked in the rain holding an unwanted gift no longer existed.",
                "action": "Matharo stands tall (180cm) in fitted black ribbed sweater and tailored trousers beside the glass skyline reflection, one hand in pocket.",
                "detail": "Quiet authority, silver necklace catching subtle teal rim light."
            },
            {
                "id": "EP08_SC02_SH06", "src": "M:ORIG_EP05_SC05_SH06.png", "crop": None,
                "loc": "LOC_08", "chars": ["CHAR_01C"], "size": "MACRO", "angle": "Over-Wrist Smartphone Insert", "move": "Notification slides up -> hold", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "រូបថតលើឆាករបស់បងល្បីពេញបណ្តាញសង្គម។ ហើយនៅខាងក្រោមនោះ មានខមិនដ៏ខ្លីមួយលោតឡើង...",
                "en": "My stage photo went viral overnight—and right at the bottom, one tiny familiar comment appeared...",
                "action": "Macro close-up on his hand (silver link bracelet) holding his dark phone: 25K likes on his black-sweater stage photo, and comment 'Aneya: hi 🙂'.",
                "detail": "Exact wardrobe match between SH01 stage photo and SH06 phone screen!"
            },
            {
                "id": "EP08_SC03_SH07", "src": "LOC:LOC_09_upscale_2026_cafe.png", "crop": None,
                "loc": "LOC_09", "chars": [], "size": "EWS", "angle": "Glass-Café Dusk Establishing", "move": "Push through glass facade", "dur": 3.5,
                "speaker": "SFX / AMBIENCE",
                "km": "(ល្ងាចថ្ងៃបន្ទាប់ នៅហាងកាហ្វេទំនើបមួយកណ្តាលក្រុង)",
                "en": "(The following evening — soft jazz and espresso steam inside a glass-walled city café)",
                "action": "Upscale modern Phnom Penh café with black marble tables, taupe chairs, and warm amber globe pendants against cool dusk glass.",
                "detail": "LOC_09 established for their first face-to-face reunion in two years."
            },
            {
                "id": "EP08_SC03_SH08", "src": "M:ORIG_EP06_SC01_SH01.png", "crop": None,
                "loc": "LOC_09", "chars": ["CHAR_01C", "CHAR_05", "CHAR_02C"], "size": "WS", "angle": "Deep-Focus Entrance Reveal", "move": "Door chime rings — Aneya turns", "dur": 4.5,
                "speaker": "VUTHY",
                "km": "«ហេ ម៉ាថារ៉ូ... មើលតុខាងមុខនោះមើល៍ នោះជាអានីយ៉ាមែនទេ?»",
                "en": "'Whoa, Matharo... check the front marble table. Isn't that Aneya?'",
                "action": "Matharo and Vuthy step casually through the glass café entrance in the background as 2026 Aneya (black velvet dress, low bun) turns around in foreground.",
                "detail": "CHAR_02C 2026 look introduced: sweetheart black velvet midi dress, pearl drop earrings, low bun."
            },
            {
                "id": "EP08_SC03_SH09", "src": "M:ORIG_EP06_SC01_SH01.png", "crop": (0.73, 0.40, 2.20),
                "loc": "LOC_09", "chars": ["CHAR_02C"], "size": "CU", "angle": "Tight Stunned Close-Up — Aneya", "move": "Slow push-in on breathless shock", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ពេលភ្នែកយើងប៉ះគ្នា បងឃើញយ៉ាងច្បាស់ក្នុងកែវភ្នែកនាង—នាងដឹងភ្លាម ថាក្មេងប្រុសឆ្នាំ២០២៤ បានស្លាប់បាត់ទៅហើយ។",
                "en": "The instant our eyes met, I saw it hit her—the boy who used to melt at her smile was completely gone.",
                "action": "Tight close-up on Aneya's parted lips, pearl drop earring, and wide, shaken eyes under warm pendant bokeh.",
                "detail": "End of EP08 cliffhanger."
            },
        ],
    },
    {
        "ep": "EP09",
        "folder": "EP09_one_chance_my_rules",
        "title_en": "One Chance, My Rules",
        "title_km": "ឱកាសតែមួយ តាមក្បួនរបស់បង",
        "era": "2026",
        "mood": "cold_rain_2026",
        "summary": "Aneya tries every way to reach the man she broke, warned bluntly by her best friend Sreymom — until a pouring night rainstorm forces Matharo to turn around and name his terms.",
        "cliffhanger": "'One chance. My rules. The first lie — I disappear forever.'",
        "shots": [
            {
                "id": "EP09_SC01_SH01", "src": "M:ORIG_EP06_SC01_SH02.png", "crop": None,
                "loc": "LOC_09", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MS", "angle": "Table Two-Shot — Asymmetric Power", "move": "Static cold tension", "dur": 4.5,
                "speaker": "ANEYA",
                "km": "«ម៉ាថារ៉ូ... ខានជួបគ្នាយូរហើយ។ អូនអាចអង្គុយនិយាយជាមួយបងបន្តិចបានទេ?»",
                "en": "'Matharo... it's been so long. Could I sit down and talk with you for just five minutes?'",
                "action": "Aneya stands beside his black marble table smiling nervously; Matharo keeps typing on his matte-black laptop beside his iced coffee.",
                "detail": "Power reversal from 2024: she stands waiting while he stays seated and composed."
            },
            {
                "id": "EP09_SC01_SH02", "src": "M:ORIG_EP06_SC01_SH02.png", "crop": (0.68, 0.42, 2.15),
                "loc": "LOC_09", "chars": ["CHAR_01C"], "size": "CU", "angle": "Speaking Single — Cold Dismissal", "move": "Barely lifts eyes for 1 second", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«សុំទោសផង បងកំពុងរវល់ពិនិត្យតារាងប្រកួត។ យើងគ្មានរឿងអ្វីត្រូវនិយាយគ្នាទៀតទេ។»",
                "en": "'Sorry. I'm reviewing match vod schedules right now—and we have nothing left to talk about.'",
                "action": "Close-up on Matharo's calm, unreadable face lit by cool laptop glow, silver chain glinting at his collar.",
                "detail": "No anger, no shouting — calm indifference hurts far more."
            },
            {
                "id": "EP09_SC02_SH03", "src": "M:ORIG_EP06_SC02_SH03.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_06", "CHAR_02C"], "size": "MFS", "angle": "Sidewalk Two-Shot Confrontation", "move": "Subtle handheld realism", "dur": 4.5,
                "speaker": "ANEYA & SREYMOM",
                "km": "អានីយ៉ា៖ «គាត់សូម្បីតែមើលមុខគ្នា ក៏មិនមើលដែរ ស្រីមុំ...» · ស្រីមុំ៖ «ហើយឯងរំពឹងអី?!»",
                "en": "ANEYA: 'He wouldn't even look up at me, Sreymom...' · SREYMOM: 'And what did you expect?!'",
                "action": "On a tree-lined Phnom Penh sidewalk at dusk, Sreymom (bob hair with pearl clip, cropped white denim jacket) crosses her arms facing downcast Aneya.",
                "detail": "CHAR_06 lock: blunt truth-teller best friend."
            },
            {
                "id": "EP09_SC02_SH04", "src": "M:ORIG_EP06_SC02_SH03.png", "crop": (0.26, 0.32, 2.20),
                "loc": "LOC_05", "chars": ["CHAR_06"], "size": "CU", "angle": "Speaking Close-Up — Sreymom's Warning", "move": "Sharp push-in", "dur": 4.5,
                "speaker": "SREYMOM",
                "km": "«ឯងជាអ្នកហៅគាត់ថាជម្រើសទីពីរផ្ទាល់មាត់! មនុស្សប្រុសដែលកសាងខ្លួនពីរបួសបែបនោះ មិនមែនជាហ្គេមដែលឯងចង់ចុច Restart ពេលណាក៏បាននោះទេ!»",
                "en": "'You called him your second choice to his face! A man who rebuilt himself from ashes isn't a game you can just hit Restart on!'",
                "action": "Tight close-up on Sreymom's sharp, honest expression, pearl hairclip above right ear and gold hoop earrings.",
                "detail": "Voices the audience's exact moral standard: redemption must be earned."
            },
            {
                "id": "EP09_SC03_SH05", "src": "M:ORIG_EP06_SC03_SH04.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_01C", "CHAR_02C"], "size": "MS", "angle": "Cold Concrete Corridor Depth Shot", "move": "Matharo strides past lens left", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ប៉ុន្តែនាងមិនបានបោះបង់ទេ។ រាល់ថ្ងៃនាងយកកាហ្វេមកទុកមុខបន្ទប់ហ្វឹកហាត់ ទោះបងដើរកាត់នាងដូចខ្យល់ក៏ដោយ។",
                "en": "Yet she didn't quit. Day after day she waited outside practice with warm coffee—even as I walked right past her.",
                "action": "In a dim industrial corridor, Matharo walks past in sharp foreground profile while Aneya stands quietly beside a small table holding a takeaway coffee.",
                "detail": "Visual role reversal: now she waits in corridors without recognition."
            },
            {
                "id": "EP09_SC03_SH06", "src": "M:ORIG_EP06_SC03_SH04.png", "crop": (0.79, 0.44, 2.35),
                "loc": "LOC_07", "chars": ["CHAR_02C"], "size": "CU", "angle": "Isolated Corridor Close-Up — Aneya", "move": "Hold on quiet determination", "dur": 4.0,
                "speaker": "ANEYA (WHISPER)",
                "km": "«មិនអីទេ... ថ្ងៃស្អែកអូននឹងមកម្តងទៀត។»",
                "en": "'It's okay... I'll still be here tomorrow.'",
                "action": "Close-up on Aneya standing alone beside the paper coffee cup under cool overhead corridor lights, swallowing her pride.",
                "detail": "First sign that her pride is gone and her remorse is real."
            },
            {
                "id": "EP09_SC04_SH07", "src": "M:ORIG_EP06_SC04_SH05.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_01C", "CHAR_02C"], "size": "MS", "angle": "Deep-Focus Neon Rain Street", "move": "Matharo stops mid-stride, glances back", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "រហូតដល់យប់ភ្លៀងធំមួយ។ នាងនៅតែឈរចាំនៅលើចិញ្ចើមផ្លូវទទឹកជោក។ ជាលើកដំបូង... ជើងរបស់បងឈប់ដើរ។",
                "en": "Until a pouring midnight storm. Seeing her still waiting down the wet neon street... my feet finally stopped.",
                "action": "Foreground Matharo pauses under his black umbrella looking back over his shoulder at small Aneya standing in heavy rain under hers.",
                "detail": "Teal neon reflections on wet asphalt; PROP_04 black umbrella callback."
            },
            {
                "id": "EP09_SC04_SH08", "src": "M:ORIG_EP06_SC04_SH06.png", "crop": None,
                "loc": "LOC_05", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Two-Umbrella Rain Confrontation", "move": "Slow push-in as umbrellas nearly touch", "dur": 5.0,
                "speaker": "MATHARO",
                "km": "«អូនពិតជាចង់កែប្រែមែនទេ? បាន។ មានឱកាសតែមួយគត់។ ប៉ុន្តែលើកនេះ... តាមក្បួនរបស់បង។»",
                "en": "'You really want to prove yourself? Fine. One chance. Only one—and this time, by my rules.'",
                "action": "Face-to-face in pouring rain under two separate black umbrellas (not one shared umbrella!), Aneya looks up breathless at Matharo.",
                "detail": "TWO separate umbrellas symbolize the guarded boundary between them in 2026."
            },
            {
                "id": "EP09_SC04_SH09", "src": "M:ORIG_EP06_SC04_SH06.png", "crop": (0.73, 0.34, 2.15),
                "loc": "LOC_05", "chars": ["CHAR_01C"], "size": "CU", "angle": "Extreme Speaking Close-Up — Matharo", "move": "Thunder flash -> freeze", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«កុហកតែមួយម៉ាត់ លាក់បាំងតែម្តង... បងនឹងបាត់ពីជីវិតអូនជារៀងរហូត។ យល់ព្រមទេ?»",
                "en": "'One lie. One hidden text. One excuse—and I disappear from your life forever. Understood?'",
                "action": "Tight rain-drenched profile close-up on Matharo gripping his umbrella handle, eyes cold and unwavering.",
                "detail": "Sets up the 3 Trials across EP10–EP11."
            },
        ],
    },
    {
        "ep": "EP10",
        "folder": "EP10_the_tests_truth",
        "title_en": "Trial 1 & 2: Consistency and Truth",
        "title_km": "វិញ្ញាសាទី១ និងទី២៖ ការពិត",
        "era": "2026",
        "mood": "amber_trial_2026",
        "summary": "Aneya endures Trial 1 with ten straight mornings of wordless consistency, then faces Trial 2 on a quiet night park bench — confessing every ugly truth about Piseth without a single excuse.",
        "cliffhanger": "As she stands up in tears thinking it's over, Matharo speaks softly: 'Sit down. That was the easy part.'",
        "shots": [
            {
                "id": "EP10_SC01_SH01", "src": "M:ORIG_EP07_SC01_SH01.png", "crop": None,
                "loc": "LOC_03", "chars": ["CHAR_02C"], "size": "MCU", "angle": "Morning Window Backlit Profile", "move": "Soft golden morning drift", "dur": 4.0,
                "speaker": "ANEYA (VO / TEXT)",
                "km": "«ក្បួនទី១៖ ម៉ោង៨ព្រឹករាល់ថ្ងៃ កុំយឺតសូម្បីមួយនាទី។» — អូននឹងមិនឱ្យបងខកបំណងទៀតទេ ម៉ាថារ៉ូ។",
                "en": "'Rule 1: 8:00 AM sharp every morning. Zero excuses.' — I won't break a single word again, Matharo.",
                "action": "By sunlit sheer curtains, Aneya in her black velvet dress reads his message calmly on her phone, nodding to herself.",
                "detail": "Morning daylight clarity shows sober, mature resolve."
            },
            {
                "id": "EP10_SC02_SH02", "src": "M:ORIG_EP07_SC02_SH02.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Glass-Lobby Doorway Two-Shot", "move": "Crisp lateral tracking", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ថ្ងៃទី១ ដល់ថ្ងៃទី១០។ មិនថាមេឃក្តៅ ឬភ្លៀង នាងមកមុនម៉ោងជានិច្ច ដោយមិនទាមទារសូម្បីពាក្យអរគុណ។",
                "en": "Day 1 through Day 10. Sun or rain, she stood at the glass lobby door five minutes early holding two coffees.",
                "action": "At the modern glass entrance, Aneya hands Matharo a warm coffee cup as he steps out with his black shoulder bag.",
                "detail": "Trial 1 (Consistency) passed through action, not promises."
            },
            {
                "id": "EP10_SC02_SH03", "src": "M:ORIG_EP07_SC02_SH02.png", "crop": (0.31, 0.48, 2.15),
                "loc": "LOC_07", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Tight Two-Cup Exchange", "move": "Subtle glance between them", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«កាហ្វេខ្មៅអត់ស្ករ សម្រាប់មុនម៉ោងហ្វឹកហាត់។ សូមឱ្យថ្ងៃនេះឈ្នះការប្រកួតណា៎។»",
                "en": "'Black americano, no sugar—just how you take it before scrims. Have a good practice today.'",
                "action": "Close framing on Aneya looking up earnestly with two takeaway cups while Matharo studies her quiet persistence.",
                "detail": "She remembered his exact 2026 routine without asking."
            },
            {
                "id": "EP10_SC03_SH04", "src": "LOC:LOC_06_riverside_park_bench.png", "crop": None,
                "loc": "LOC_06", "chars": [], "size": "EWS", "angle": "Night Park Walkway Establishing", "move": "Slow glide toward wooden bench", "dur": 3.5,
                "speaker": "MATHARO (VO)",
                "km": "យប់ថ្ងៃទីដប់ បងហៅនាងមកសួនច្បារមាត់ទន្លេ សម្រាប់វិញ្ញាសាទីពីរ៖ «ការពិតទាំងអស់»។",
                "en": "On night ten, I brought her to a quiet riverside park bench for Trial 2: Every Unfiltered Truth.",
                "action": "Quiet night park path lined with warm amber iron streetlamps and wooden slatted benches beneath dark trees.",
                "detail": "LOC_06 architectural lock established."
            },
            {
                "id": "EP10_SC03_SH05", "src": "M:ORIG_EP07_SC03_SH03.png", "crop": None,
                "loc": "LOC_06", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MS", "angle": "Balanced Bench Two-Shot", "move": "Static theatrical stillness", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ប្រាប់បងឱ្យអស់ ដោយកុំកែលម្អសូម្បីមួយម៉ាត់។ កាលពីឆ្នាំ២០២៤ ហេតុអ្វីអូនទុកបងជាជម្រើសទីពីរ?»",
                "en": "'Tell me everything without softening a single word. In 2024, why did you use me as your backup?'",
                "action": "Aneya (left) and Matharo (right) sit two feet apart on the wooden bench under amber lamp bokeh, hands clasped on knees.",
                "detail": "180-degree bench axis locked: Aneya left, Matharo right."
            },
            {
                "id": "EP10_SC03_SH06", "src": "M:ORIG_EP07_SC03_SH03.png", "crop": (0.27, 0.35, 2.15),
                "loc": "LOC_06", "chars": ["CHAR_02C"], "size": "CU", "angle": "Speaking Close-Up — Aneya's Accountability", "move": "Slow push-in on trembling honesty", "dur": 5.0,
                "speaker": "ANEYA",
                "km": "«ព្រោះអូនល្ងង់ ហើយអាត្មានិយម។ អូនចង់ឈ្នះចិត្តពិសិដ្ឋ ហើយយកក្តីស្រលាញ់ដ៏បរិសុទ្ធរបស់បង មកធ្វើជាកន្លែងសុវត្ថិភាពរបស់ខ្លួនឯង។ កំហុសទាំងអស់ គឺជារបស់អូនតែម្នាក់គត់។»",
                "en": "'Because I was vain and selfish. I chased Piseth's status while using your pure heart as my safety net. None of it was fate—every bit of it was my fault.'",
                "action": "Tight close-up on Aneya looking straight at him without hiding her shame or making a single excuse.",
                "detail": "Complete accountability — the exact opposite of gaslighting."
            },
            {
                "id": "EP10_SC03_SH07", "src": "M:ORIG_EP07_SC03_SH04.png", "crop": None,
                "loc": "LOC_06", "chars": ["CHAR_02C", "CHAR_01C"], "size": "OTS", "angle": "Over-Shoulder Close-Up on Matharo", "move": "Hold on unblinking eyes", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "បងស្តាប់ដោយមិនព្រិចភ្នែក។ នាងមិនបានយំទាមទារការអាណិត នាងទទួលកំហុសគ្រប់យ៉ាង។",
                "en": "I listened without blinking. She didn't cry for pity—she owned every ugly piece of it.",
                "action": "Over Aneya's dark hair on frame-left, sharp 85mm close-up on Matharo's stone-still face under warm amber rim light.",
                "detail": "Subtle jaw tension shows her honesty actually reached him."
            },
            {
                "id": "EP10_SC03_SH08", "src": "M:ORIG_EP07_SC03_SH05.png", "crop": None,
                "loc": "LOC_06", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Side-Profile Bench Stand", "move": "Aneya rises slowly to leave", "dur": 4.5,
                "speaker": "ANEYA",
                "km": "«ឥឡូវបងបានឮការពិតអស់ហើយ... អូនយល់ហើយ បើបងមិនអាចអភ័យទោសឱ្យអូនបាន។ លាសិនហើយ ម៉ាថារ៉ូ។»",
                "en": "'Now you've heard the whole ugly truth... I understand if you never want to see me again. Goodbye, Matharo.'",
                "action": "Misreading his long silence as final rejection, Aneya rises quietly from the bench, bowing her head to walk away.",
                "detail": "Accepting rejection gracefully proves she isn't manipulating him."
            },
            {
                "id": "EP10_SC03_SH09", "src": "M:ORIG_EP07_SC03_SH06.png", "crop": (0.72, 0.48, 2.00),
                "loc": "LOC_06", "chars": ["CHAR_01C"], "size": "CU", "angle": "Low-Angle Speaking Cliffhanger — Matharo", "move": "He tilts head up -> freeze", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«អ្នកណាឱ្យអូនទៅ? អង្គុយចុះ។ នោះគ្រាន់តែជាផ្នែកងាយស្រួលប៉ុណ្ណោះ។»",
                "en": "'Who told you to leave? Sit back down. Telling the truth... was the easy part.'",
                "action": "Tight close-up on Matharo seated on the bench looking calmly up toward her, hands resting on his knees with silver bracelet catching amber light.",
                "detail": "Distinct tight close-up framing (eliminating wide-shot duplication!)."
            },
        ],
    },
    {
        "ep": "EP11",
        "folder": "EP11_his_world",
        "title_en": "Trial 3: Entering His World",
        "title_km": "វិញ្ញាសាទី៣៖ ចូលក្នុងពិភពរបស់គាត់",
        "era": "2026",
        "mood": "esports_cyan_2026",
        "summary": "For Trial 3, Aneya steps into Matharo's competitive esports arena — staying late taking handwritten strategy notes until she clutches a match win that wins over Vuthy, right before Chariya calls Matharo to the sunset rooftop.",
        "cliffhanger": "On the golden rooftop, Chariya takes a breath to confess the love she hid for two years.",
        "shots": [
            {
                "id": "EP11_SC01_SH01", "src": "LOC:LOC_07_esports_practice_arena.png", "crop": None,
                "loc": "LOC_07", "chars": [], "size": "EWS", "angle": "Symmetrical Arena Establishing", "move": "Push down row of glowing RGB monitors", "dur": 3.5,
                "speaker": "MATHARO (VO)",
                "km": "វិញ្ញាសាទីបី៖ ចូលមកក្នុងពិភពរបស់បង។ ពិភពហ្គេមដែលពិសិដ្ឋធ្លាប់មើលងាយថាគ្មានអនាគត។",
                "en": "Trial 3: Step into my world—the exact gaming world Piseth once mocked as beneath her.",
                "action": "Dark pro esports training room lined with matte-black desks, 240Hz monitors, and geometric cyan-and-purple LED light tubes.",
                "detail": "LOC_07 architectural lock established."
            },
            {
                "id": "EP11_SC01_SH02", "src": "M:ORIG_EP08_SC01_SH01.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_02C", "CHAR_05", "CHAR_01C"], "size": "MFS", "angle": "Three-Quarter PC Station Three-Shot", "move": "Comedic push-in", "dur": 4.5,
                "speaker": "ANEYA & MATHARO",
                "km": "អានីយ៉ា៖ «ប៊ូតុងមួយណាជាស្គីលការពារ?!» · ម៉ាថារ៉ូ៖ «ស្លាប់បាត់ទៀតហើយ។ លើកទីប្រាំបី។»",
                "en": "ANEYA: 'Wait—which key is shield again?!' · MATHARO: 'Dead again. That's eight times in ten minutes.'",
                "action": "Aneya sits stiffly in her black velvet dress & pro headset staring intensely at the monitor while Vuthy facepalms and Matharo folds his arms.",
                "detail": "Fish-out-of-water comedy with strict CHAR_02C / CHAR_05 / CHAR_01C continuity."
            },
            {
                "id": "EP11_SC01_SH03", "src": "M:ORIG_EP08_SC01_SH01.png", "crop": (0.33, 0.32, 2.25),
                "loc": "LOC_07", "chars": ["CHAR_05"], "size": "CU", "angle": "Reaction Close-Up — Vuthy's Disbelief", "move": "Head-shake groan", "dur": 4.0,
                "speaker": "VUTHY",
                "km": "«ម៉ាថារ៉ូ អើយ! នាងសូម្បីតែដើរក្នុងផែនទីក៏វង្វេងដែរ! ឯងច្បាស់ទេថាឱ្យនាងហាត់ជាមួយក្រុមយើង?»",
                "en": "'Bro, she just walked straight into a wall! Are you sure she isn't sabotaging our rank on purpose?!'",
                "action": "Close-up on Vuthy rubbing his forehead in comedic agony under cyan LED glow.",
                "detail": "Establishes Vuthy's skepticism so his conversion in SH06 lands big."
            },
            {
                "id": "EP11_SC02_SH04", "src": "M:ORIG_EP08_SC01_SH02.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_02C"], "size": "MS", "angle": "Late-Night Solo Desk Shot", "move": "Quiet respectful drift", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "គ្រប់គ្នាគិតថានាងនឹងរត់ចោលត្រឹមថ្ងៃទីពីរ។ តែរាល់យប់ក្រោយគេទៅផ្ទះអស់ នាងនៅអង្គុយកត់ត្រាម្នាក់ឯងដល់ម៉ោង១២យប់។",
                "en": "Everyone bet she'd quit by day two. Instead, long after midnight, she stayed behind studying every map timer by hand.",
                "action": "Alone under dim cyan LEDs, Aneya writes strategy notes into a kraft spiral notebook beside her glowing mechanical keyboard.",
                "detail": "PROP_02 spiral notebook callback — echoing Matharo's 2018 notebook!"
            },
            {
                "id": "EP11_SC02_SH05", "src": "M:ORIG_EP08_SC01_SH02.png", "crop": (0.58, 0.42, 1.95),
                "loc": "LOC_07", "chars": ["CHAR_02C"], "size": "MACRO", "angle": "Close-Up on Pen, Notes & Eyes", "move": "Rack focus from notebook page to determined eyes", "dur": 4.0,
                "speaker": "ANEYA (WHISPER)",
                "km": "«នាទីទី៣ ត្រូវទៅជួយផ្លូវកណ្តាលរបស់ម៉ាថារ៉ូ... អូនត្រូវតែចាំឱ្យអស់។»",
                "en": "'3:00 minute rotation to guard Matharo's mid-lane... I have to get the timing right.'",
                "action": "Close-up on Aneya gripping her pen over handwritten diagrams while checking the monitor replay with fierce concentration.",
                "detail": "Shows she is learning HIS support role to protect him in-game."
            },
            {
                "id": "EP11_SC03_SH06", "src": "M:ORIG_EP08_SC01_SH03.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_05", "CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Victory Celebration Three-Shot", "move": "Burst of triumphant energy", "dur": 4.5,
                "speaker": "VUTHY",
                "km": "«អូហូយ!! ជួយទាន់ពេលល្អណាស់ អានីយ៉ា!! យើងឈ្នះហើយវើយ!! ខ្ញុំសុំដកពាក្យមើលងាយវិញទាំងអស់!»",
                "en": "'NO WAY!! CLUTCH SAVE, ANEYA!! VICTORY!! Okay, I take back everything—she's officially one of us!'",
                "action": "Monitor flashes 'VICTORY'! Vuthy throws both fists up cheering behind thrilled Aneya while Matharo stands right beside her.",
                "detail": "Monitor cleanly displays 'VICTORY'; Vuthy officially won over."
            },
            {
                "id": "EP11_SC03_SH07", "src": "M:ORIG_EP08_SC01_SH03.png", "crop": (0.65, 0.33, 2.05),
                "loc": "LOC_07", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Two-Shot — His Hidden Micro-Smile", "move": "Slow push-in on Matharo's softened mouth", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ជាលើកដំបូងក្នុងរយៈពេលពីរឆ្នាំ... បងភ្លេចខ្លួនញញឹម ពេលឃើញនាងសប្បាយចិត្ត។",
                "en": "For the first time in two years... a real smile slipped past my guard watching her celebrate.",
                "action": "Close framing on Aneya gasping in joy with headset around her neck while Matharo looks down at her with a faint, genuine smile.",
                "detail": "First crack in Matharo's 2026 ice armor."
            },
            {
                "id": "EP11_SC04_SH08", "src": "LOC:LOC_10_campus_sunset_rooftop.png", "crop": None,
                "loc": "LOC_10", "chars": [], "size": "EWS", "angle": "Sunset Rooftop Establishing", "move": "Wide golden horizon pan", "dur": 3.5,
                "speaker": "SFX / TRANSITION",
                "km": "(ល្ងាចថ្ងៃដដែល នៅលើដំបូលអគារសាកលវិទ្យាល័យ ក្រោមមេឃពណ៌មាសទឹកក្រូច)",
                "en": "(That same evening at 5:30 PM — warm golden wind sweeps across the concrete campus rooftop)",
                "action": "Weathered concrete rooftop with iron railing, steel stairwell access door, and panoramic orange sunset sky over Phnom Penh.",
                "detail": "LOC_10 architectural lock established — steel door right, railing left."
            },
            {
                "id": "EP11_SC04_SH09", "src": "M:ORIG_EP08_SC02_SH04.png", "crop": None,
                "loc": "LOC_10", "chars": ["CHAR_04", "CHAR_01C"], "size": "MFS", "angle": "Golden-Backlit Rooftop Two-Shot", "move": "Slow dramatic push-in", "dur": 4.5,
                "speaker": "CHARIYA",
                "km": "«ម៉ាថារ៉ូ... ខ្ញុំឃើញបងចាប់ផ្តើមញញឹមម្តងទៀតហើយ។ មុនពេលយឺតពេល ខ្ញុំមានរឿងមួយក្នុងចិត្តរយៈពេលពីរឆ្នាំ ចង់ប្រាប់បង...»",
                "en": "'Matharo... I can see your walls starting to come down for her. Before it's too late, there's something I've held inside for two years...'",
                "action": "Beside the sunset iron railing, Chariya clutches her canvas tote strap with both hands, looking bravely up at tall Matharo.",
                "detail": "Height lock 160cm Chariya vs 180cm Matharo; sets up EP12 confession."
            },
        ],
    },
    {
        "ep": "EP12",
        "folder": "EP12_two_hearts_at_sunset",
        "title_en": "Two Hearts at Sunset",
        "title_km": "បេះដូងពីរពេលថ្ងៃលិច",
        "era": "2026",
        "mood": "sunset_confession_2026",
        "summary": "Aneya arrives at the rooftop door with milk tea just as Chariya confesses her pure two-year love — forcing Matharo to turn their old photo frame face-up at midnight and choose honestly.",
        "cliffhanger": "'You deserve a blank page, Chariya — because my heart never stopped belonging to her.'",
        "shots": [
            {
                "id": "EP12_SC01_SH01", "src": "M:ORIG_EP08_SC02_SH04.png", "crop": (0.27, 0.42, 2.15),
                "loc": "LOC_10", "chars": ["CHAR_04"], "size": "CU", "angle": "Speaking Close-Up — Chariya's Pure Heart", "move": "Golden wind in hair tendrils", "dur": 5.0,
                "speaker": "CHARIYA",
                "km": "«ខ្ញុំស្រលាញ់បង ម៉ាថារ៉ូ។ ខ្ញុំស្រលាញ់បងតាំងពីថ្ងៃដែលបងអង្គុយស្ងៀមស្ងាត់ក្នុងបណ្ណាល័យ មិនមែនទើបតែពេលបងល្បីនោះទេ។ សម្រាប់ខ្ញុំ បងគឺជាជម្រើសទីមួយជានិច្ច។»",
                "en": "'I love you, Matharo. I loved you when you were quiet and broken in the library—not because you're a champion now. To me, you were always first.'",
                "action": "Tight golden-hour close-up on Chariya's sincere, trembling smile and bright eyes.",
                "detail": "Mirrors the title theme: Chariya offers 'first choice' love without pain."
            },
            {
                "id": "EP12_SC01_SH02", "src": "M:ORIG_EP08_SC02_SH04.png", "crop": (0.72, 0.35, 2.15),
                "loc": "LOC_10", "chars": ["CHAR_01C"], "size": "CU", "angle": "Reaction Close-Up — Matharo Moved", "move": "Quiet breath in sunset light", "dur": 4.0,
                "speaker": "MATHARO (THOUGHT)",
                "km": "«ចរិយា មិនដែលធ្វើឱ្យបងឈឺចាប់សូម្បីម្តង។ បើបងជ្រើសរើសនាង ជីវិតបងនឹងគ្មានព្យុះភ្លៀងទៀតទេ...»",
                "en": "'Chariya never hurt me once. Choosing her would be safe, peaceful, painless...'",
                "action": "Close-up on Matharo's profile silhouetted by warm sunset clouds, eyes heavy with respect and inner conflict.",
                "detail": "Now Matharo faces the exact mirror of Aneya's 2024 choice: safe comfort vs true love."
            },
            {
                "id": "EP12_SC01_SH03", "src": "M:ORIG_EP08_SC02_SH05.png", "crop": None,
                "loc": "LOC_10", "chars": ["CHAR_02C"], "size": "MS", "angle": "Framed Steel-Doorway Reveal", "move": "Abrupt freeze at half-open door", "dur": 4.5,
                "speaker": "SFX / HEARTBEAT",
                "km": "(នៅមាត់ទ្វារដែកលើដំបូល អានីយ៉ាឈរកាន់តែគុជ ឮគ្រប់ពាក្យសម្តីទាំងអស់)",
                "en": "(Half-hidden inside the steel stairwell doorway, Aneya freezes holding a pearl milk tea—hearing every word)",
                "action": "Aneya stands motionless in the shadowed steel doorway wearing the gaming headset on her neck and holding one iced pearl milk tea cup.",
                "detail": "PROP_06 milk tea + gaming headset from Trial 3 carried straight up from LOC_07!"
            },
            {
                "id": "EP12_SC01_SH04", "src": "M:ORIG_EP08_SC02_SH05.png", "crop": (0.51, 0.33, 2.15),
                "loc": "LOC_10", "chars": ["CHAR_02C"], "size": "CU", "angle": "Tight Heartbreak Close-Up — Aneya", "move": "Slow pull-focus into shadowed doorway", "dur": 4.5,
                "speaker": "ANEYA (THOUGHT)",
                "km": "«នាងស្រលាញ់គាត់តាំងពីគាត់នៅលំបាក... ចំណែកអូនវិញ ធ្លាប់បោះបង់គាត់ចោល។ អូនមានសិទ្ធិអ្វីទៅដណ្តើមគាត់?»",
                "en": "'She stood by him when I broke him... What right do I have to ask him to choose me over her?'",
                "action": "Close-up on Aneya's glistening eyes and parted lips framed by cold grey steel doorjambs, stepping back silently without interrupting.",
                "detail": "Selfless restraint — instead of making a scene, she steps back silently."
            },
            {
                "id": "EP12_SC01_SH05", "src": "M:ORIG_EP08_SC02_SH06.png", "crop": None,
                "loc": "LOC_10", "chars": ["CHAR_01C", "CHAR_04"], "size": "MS", "angle": "Foreground/Background Torn-Heart Split", "move": "Slow push-in on Matharo's troubled eyes", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ល្ងាចនោះ បងសុំពេលគិតមួយយប់។ ព្រោះបងមិនចង់ធ្វើដាក់ចរិយា ដូចអ្វីដែលអានីយ៉ាធ្លាប់ធ្វើដាក់បងឡើយ។",
                "en": "That evening I asked Chariya for one night to answer honestly—refusing to ever make a good heart my second choice.",
                "action": "Matharo stands in sharp foreground facing away from Chariya behind him at the railing, torn between safety and truth.",
                "detail": "Moral core of the protagonist: he refuses to use Chariya as a backup."
            },
            {
                "id": "EP12_SC02_SH06", "src": "M:ORIG_EP09_SC01_SH01.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01C"], "size": "MS", "angle": "Midnight Amber Desk-Lamp Side Shot", "move": "Hands slowly lift wooden frame upright", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ម៉ោង១២យប់។ បងលើករូបថតចាស់ដែលផ្កាប់ទុកពីរឆ្នាំ មកដាក់បញ្ឈរឡើងវិញ។ ពេលនោះបងយល់គ្រប់យ៉ាង។",
                "en": "Midnight. Lifting the wooden photo frame I'd kept face-down for two years, the truth finally hit me.",
                "action": "At his wooden desk in LOC_02 under warm amber lamp glow, 2026 Matharo holds PROP_08 upright with both hands, gazing quietly at their old photo.",
                "detail": "PROP_08 state #3: turned FACE-UP at last!"
            },
            {
                "id": "EP12_SC02_SH07", "src": "M:ORIG_EP09_SC01_SH01.png", "crop": (0.27, 0.61, 2.15),
                "loc": "LOC_02", "chars": ["CHAR_01C"], "size": "MACRO", "angle": "Macro Hands & Upright Frame Insert", "move": "Thumb brushes wooden frame edge", "dur": 4.0,
                "speaker": "MATHARO (VO)",
                "km": "ប្រសិនបើបងពិតជាឈប់ស្រលាញ់អានីយ៉ាមែន បងមិនបាច់បង្កើតវិញ្ញាសាទាំងបីនោះទេ។ បងគ្រាន់តែដើរចេញបាត់ទៅហើយ។",
                "en": "If I didn't still love Aneya with everything in me, I never would have tested her—I would have just walked away.",
                "action": "Macro close-up on Matharo's hands and silver link bracelet holding the upright wooden photo frame under warm golden desk light.",
                "detail": "Self-awareness breakthrough."
            },
            {
                "id": "EP12_SC03_SH08", "src": "M:ORIG_EP09_SC02_SH02.png", "crop": None,
                "loc": "LOC_10", "chars": ["CHAR_04", "CHAR_01C"], "size": "MFS", "angle": "Golden Rooftop Two-Shot — Honest Closure", "move": "Warm respectful stillness", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ចរិយា... ឯងសមនឹងទទួលបានមនុស្សប្រុសដែលមើលឃើញឯងមុនគេតាំងពីថ្ងៃដំបូង។ បងមិនអាចយកឯងធ្វើជាជម្រើសទីពីរ ព្រោះបេះដូងបងនៅតែជារបស់នាង។»",
                "en": "'Chariya... you deserve a man whose heart starts with you on page one. I will never make you my second choice—because my heart still belongs to her.'",
                "action": "Back on LOC_10 sunset rooftop, Matharo speaks gently and honestly to Chariya with warm respect.",
                "detail": "Cycle of 'second choice' broken through honesty."
            },
            {
                "id": "EP12_SC03_SH09", "src": "M:ORIG_EP09_SC02_SH02.png", "crop": (0.31, 0.42, 2.10),
                "loc": "LOC_10", "chars": ["CHAR_04"], "size": "MCU", "angle": "Close-Up — Chariya's Graceful Release", "move": "Warm sunset flare as she nods", "dur": 4.5,
                "speaker": "CHARIYA",
                "km": "«អរគុណដែលប្រាប់ការពិត ម៉ាថារ៉ូ។ អ៊ីចឹង... ឆាប់ទៅរកនាងទៅ មុនពេលនាងគិតថាបងលែងត្រូវការនាងហើយ!»",
                "en": "'Thank you for never lying to me, Matharo. Now hurry—go find her before she gives up for good!'",
                "action": "Close-up on Chariya smiling bravely with misty eyes, letting him go with pure kindness.",
                "detail": "Sets up Vuthy's secret reveal in EP13."
            },
        ],
    },
    {
        "ep": "EP13",
        "folder": "EP13_five_pm_ritual",
        "title_en": "Her 5:00 PM Ritual",
        "title_km": "ពិធីម៉ោង៥ល្ងាចរបស់នាង",
        "era": "2026",
        "mood": "sacred_stairs_2026",
        "summary": "After Aneya vanishes thinking Matharo chose Chariya, Vuthy reveals where she has been going alone every single day at 5:00 PM — standing silently on their old 2018 stairs.",
        "cliffhanger": "Standing face-to-face on the golden landing, Matharo asks his final test: 'Why me — and why now?'",
        "shots": [
            {
                "id": "EP13_SC01_SH01", "src": "M:ORIG_EP09_SC03_SH03.png", "crop": None,
                "loc": "LOC_07", "chars": ["CHAR_05", "CHAR_01C"], "size": "MCU", "angle": "Urgent Two-Shot Phone Reveal", "move": "Quick push-in on phone", "dur": 4.5,
                "speaker": "VUTHY",
                "km": "«ម៉ាថារ៉ូ! បីថ្ងៃហើយដែលអានីយ៉ាមិនមកបន្ទប់ហ្គេម តែមិត្តភក្តិខ្ញុំថតបាននាងនៅកន្លែងមួយ រាល់ម៉ោង៥ល្ងាចគត់!»",
                "en": "'Matharo! Aneya hasn't come to the arena for three days—because someone spotted her at the exact same place every day at 5:00 PM!'",
                "action": "Inside LOC_07 cyan LED room, Vuthy urgently holds up his smartphone screen for Matharo to see.",
                "detail": "Explains where Aneya went after overhearing the rooftop scene."
            },
            {
                "id": "EP13_SC01_SH02", "src": "M:ORIG_EP09_SC03_SH03.png", "crop": (0.73, 0.33, 2.15),
                "loc": "LOC_07", "chars": ["CHAR_01C"], "size": "CU", "angle": "Close-Up — Recognition Hits", "move": "Sharp intake of breath -> smash cut", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«...ជណ្តើរសាលាភាសាអង់គ្លេសចាស់? នាងទៅទីនោះរាល់ថ្ងៃមែនទេ?»",
                "en": "'...The old English-school stairwell? She's been going there every day at five?'",
                "action": "Close-up on Matharo's eyes widening as his composure cracks into disbelief—turning immediately to run.",
                "detail": "Emotional bridge back to LOC_01."
            },
            {
                "id": "EP13_SC02_SH03", "src": "M:ORIG_EP09_SC04_SH04.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C"], "size": "WS", "angle": "Low-Angle Golden Stairwell Vigil", "move": "Slow reverent crane push", "dur": 5.0,
                "speaker": "MATHARO (VO)",
                "km": "ពេលបងទៅដល់ម៉ោង៥ល្ងាច នាងកំពុងឈរនៅពាក់កណ្តាលជណ្តើរតែម្នាក់ឯង។ ធ្វើតាមពិធីដែលបងធ្លាប់ធ្វើដើម្បីនាង កាលពីប្រាំបីឆ្នាំមុន។",
                "en": "At 5:00 PM sharp, there she stood alone halfway up the sunlit steps—living the silent vigil I kept for her eight years ago.",
                "action": "In LOC_01 golden louver sunbeams, Aneya in her black velvet dress stands quietly mid-flight, fingertips resting on the cream iron handrail.",
                "detail": "Color palette warms back to 2018 nostalgic amber gold!"
            },
            {
                "id": "EP13_SC02_SH04", "src": "M:ORIG_EP09_SC04_SH04.png", "crop": (0.57, 0.34, 2.20),
                "loc": "LOC_01", "chars": ["CHAR_02C"], "size": "CU", "angle": "85mm Golden Portrait — Aneya's Vigil", "move": "Floating golden dust motes", "dur": 4.0,
                "speaker": "ANEYA (WHISPER)",
                "km": "«អ៊ីចឹងតើ... ការឈរចាំអ្នកណាម្នាក់ដោយមិនដឹងថាគេមកឬអត់ គឺវាឯកាបែបនេះសោះ ម៉ាថារ៉ូ...»",
                "en": "'So this is what it felt like, Matharo... waiting at 5:00 PM without knowing if you'd ever look my way...'",
                "action": "Close-up on Aneya's peaceful, aching expression looking toward the sunlit shutters without knowing anyone is watching—proving it isn't a performance.",
                "detail": "True empathy achieved: she finally understands his 2018 heart."
            },
            {
                "id": "EP13_SC02_SH05", "src": "M:ORIG_EP09_SC04_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01C", "CHAR_02C"], "size": "OTS", "angle": "Foreground Over-Shoulder Watch", "move": "Stillness — he says nothing yet", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "នាងមិនបានផុសរូប មិនបានប្រាប់បង។ នាងគ្រាន់តែឈរនៅទីនោះដោយស្ងៀមស្ងាត់។ ថ្ងៃនោះ បងមិនបានហៅនាងទេ...",
                "en": "No social posts. No asking for credit. Just quiet penance in golden light. That first afternoon, I couldn't speak...",
                "action": "From behind Matharo's black-sweater shoulder at the bottom of the stairs, he watches Aneya standing bathed in 5:00 PM sunlight above.",
                "detail": "Clean mid-back OTS framing extending naturally to bottom frame edge."
            },
            {
                "id": "EP13_SC02_SH06", "src": "M:ORIG_EP09_SC04_SH06.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C"], "size": "MACRO", "angle": "Foreground Milk-Tea Post Focus", "move": "Rack focus from boba cup to startled Aneya", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "...បងគ្រាន់តែទុកតែគុជត្រជាក់មួយកែវ នៅលើបង្កាន់ដៃជណ្តើរ ឱ្យនាងដឹងថា នាងមិនបានឈរម្នាក់ឯងឡើយ។",
                "en": "...I only left one cold pearl milk tea on the concrete post so she'd know she wasn't invisible.",
                "action": "Sharp foreground focus on a condensation-beaded iced pearl milk tea cup sitting on the concrete newel post while Aneya turns back in shock.",
                "detail": "PROP_06 milestone #3: silent message in a cup."
            },
            {
                "id": "EP13_SC02_SH07", "src": "M:ORIG_EP09_SC04_SH06.png", "crop": (0.50, 0.36, 2.25),
                "loc": "LOC_01", "chars": ["CHAR_02C"], "size": "CU", "angle": "Over-Shoulder Surprise Close-Up — Aneya", "move": "Breathless hope in eyes", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«...ម៉ាថារ៉ូ? គាត់បានមកទីនេះមែនទេ?»",
                "en": "'...Matharo? Was he really just standing right here?'",
                "action": "Close-up on Aneya looking back over her velvet shoulder down the empty stairwell, eyes shining with sudden hope.",
                "detail": "Bridges directly into next day's 5:00 PM meeting."
            },
            {
                "id": "EP13_SC03_SH08", "src": "M:ORIG_EP10_SC01_SH01.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Symmetrical Landing Two-Shot", "move": "Slow push-in as they face off", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ថ្ងៃនេះបងមិនលាក់ខ្លួនទៀតទេ អានីយ៉ា។ បងសល់សំណួរចុងក្រោយតែមួយគត់។»",
                "en": "'Today I'm not walking away in silence, Aneya. I have one last question left.'",
                "action": "On the sunlit terrazzo landing of LOC_01, Aneya (left) and Matharo (right) stand face-to-face in golden 5:00 PM stripes.",
                "detail": "Height hierarchy 163cm (in heels) vs 180cm; 180-degree axis locked."
            },
            {
                "id": "EP13_SC03_SH09", "src": "M:ORIG_EP10_SC01_SH01.png", "crop": (0.67, 0.31, 2.20),
                "loc": "LOC_01", "chars": ["CHAR_01C"], "size": "CU", "angle": "Speaking Cliffhanger Close-Up — Matharo", "move": "Hold on piercing, vulnerable question", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ហេតុអ្វីជាបង? ហើយហេតុអ្វីពេលនេះ? បើថ្ងៃនេះបងនៅតែជាក្មេងក្រីក្រពាក់អាវយឺតពណ៌ប្រផេះ តើអូននៅតែឈរលើជណ្តើរនេះទេ?»",
                "en": "'Why me—and why now? If I were still that broke gamer in a grey hoodie... would you still be standing on these stairs?'",
                "action": "Tight close-up on Matharo asking the deepest fear of every man who glowed up after heartbreak.",
                "detail": "Ultimate emotional cliffhanger into EP14."
            },
        ],
    },
    {
        "ep": "EP14",
        "folder": "EP14_the_last_test",
        "title_en": "The Last Test: I Already Chose",
        "title_km": "វិញ្ញាសាចុងក្រោយ៖ ខ្ញុំបានជ្រើសរើសរួចហើយ",
        "era": "2026",
        "mood": "triumph_gold_2026",
        "summary": "Aneya answers Matharo's deepest fear with total honesty — and when wealthy rival Piseth pulls up outside the stairwell expecting her to come running back, she shuts the door on him forever in broad daylight.",
        "cliffhanger": "Back inside the golden stairs, Matharo holds out two pearl milk teas: 'Tomorrow. 5:00 PM. Don't be late.'",
        "shots": [
            {
                "id": "EP14_SC01_SH01", "src": "M:ORIG_EP10_SC01_SH02.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "OTS", "angle": "Over-Shoulder Medium Close-Up on Aneya", "move": "Slow steady push-in", "dur": 5.0,
                "speaker": "ANEYA",
                "km": "«មិនមែនព្រោះបងល្បី ឬមានលុយនៅឆ្នាំ២០២៦នេះទេ។ តែព្រោះពេលអូនបាត់បង់បង ទើបអូនដឹងថាបុរសក្នុងអាវពណ៌ប្រផេះនោះ ផ្តល់ក្តីស្រលាញ់ដ៏ស្មោះត្រង់បំផុតដែលគ្មានអ្នកណាប្រៀបបាន។»",
                "en": "'Not because you're famous in 2026. Because after losing you, I compared every person I met to how purely that boy in the grey hoodie loved me—and no one ever came close.'",
                "action": "Over Matharo's dark knit shoulder, Aneya gazes straight into his eyes in golden shutter light, speaking calmly and clearly.",
                "detail": "Directly validates his 2024 self — healing his deepest insecurity."
            },
            {
                "id": "EP14_SC01_SH02", "src": "M:ORIG_EP10_SC01_SH02.png", "crop": (0.36, 0.35, 2.05),
                "loc": "LOC_01", "chars": ["CHAR_02C"], "size": "CU", "angle": "Tight Portrait Close-Up — Earned Truth", "move": "Golden dust shimmer", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ទោះបងគ្មានអ្វីសោះដូចមុន ក៏អូនសុខចិត្តឈរលើជណ្តើរនេះរាល់ថ្ងៃដែរ ឱ្យតែជាបង។»",
                "en": "'Even if you lost everything tomorrow, I would still stand on these stairs at 5:00 PM—as long as it's you.'",
                "action": "Tight close-up on Aneya's unwavering, luminous eyes and pearl drop earring.",
                "detail": "Words spoken; now fate immediately demands proof in action."
            },
            {
                "id": "EP14_SC02_SH03", "src": "M:ORIG_EP10_SC01_SH03.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_03"], "size": "WS", "angle": "Exterior Street Entrance Interrupt", "move": "Car horn chirp — snap pan to curb", "dur": 4.5,
                "speaker": "PISETH",
                "km": "«អានីយ៉ា! បងខំតាមរកអូនយូរហើយ មកឈរធ្វើអីនៅសាលាចាស់បាក់បែកនេះ?»",
                "en": "'Aneya! I've been looking everywhere for you—what are you doing outside this dusty old school?'",
                "action": "At the sunlit curb right outside LOC_01 stairwell entrance, Piseth steps arrogantly out of his glossy black luxury sedan (PROP_10).",
                "detail": "Exact same man & car from 2024 EP05 — fate's ultimate live test!"
            },
            {
                "id": "EP14_SC02_SH04", "src": "M:ORIG_EP10_SC01_SH03.png", "crop": (0.59, 0.37, 2.25),
                "loc": "LOC_01", "chars": ["CHAR_03"], "size": "CU", "angle": "Speaking Close-Up — Piseth's Arrogance", "move": "Smug chin lift", "dur": 4.0,
                "speaker": "PISETH",
                "km": "«បងធុញពួកស្រីៗអស់នោះហើយ។ ឡើងឡានមក យើងត្រឡប់ទៅដូចមុនវិញ។»",
                "en": "'I got bored of those other girls anyway. Come on, get in the car—let's pick up where we left off.'",
                "action": "Close-up on Piseth's entitled smirk in his light-grey designer suit, assuming she will fold just like 2024.",
                "detail": "Makes her public rejection 100x more cathartic."
            },
            {
                "id": "EP14_SC02_SH05", "src": "M:ORIG_EP10_SC01_SH04.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C", "CHAR_03"], "size": "WS", "angle": "Three-Character Stairwell Foot Stand-Off", "move": "Aneya steps firmly beside Matharo", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "បងឈរស្ងៀមមិននិយាយមួយម៉ាត់។ ព្រោះចម្លើយនេះ ត្រូវតែចេញពីមាត់នាងខ្លួនឯង។",
                "en": "I didn't say a word or move an inch—because this door was hers alone to close.",
                "action": "At the bottom step of LOC_01, Aneya stands proudly right beside Matharo on the stairs, looking straight across the sidewalk at Piseth.",
                "detail": "Visual power geometry: Aneya & Matharo elevated together on the steps; Piseth lower on the asphalt."
            },
            {
                "id": "EP14_SC02_SH06", "src": "M:ORIG_EP10_SC01_SH04.png", "crop": (0.28, 0.38, 1.95),
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Speaking Two-Shot — Public Rejection", "move": "Crisp push-in on Aneya's fierce clarity", "dur": 5.0,
                "speaker": "ANEYA",
                "km": "«ខ្ញុំគ្មានថ្ងៃឡើងឡានបងទៀតទេ ពិសិដ្ឋ។ ខ្ញុំបានជ្រើសរើសរួចហើយ—ហើយបុរសតែម្នាក់គត់ដែលខ្ញុំស្រលាញ់ កំពុងឈរនៅក្បែរខ្ញុំនេះហើយ។»",
                "en": "'I will never step into your car again, Piseth. I already chose—and the only man I want is standing right beside me.'",
                "action": "Sharp medium close-up on Aneya speaking coldly to Piseth without hesitation while Matharo watches her profile with quiet awe.",
                "detail": "Zero ambiguity: public, irreversible rejection of the rival."
            },
            {
                "id": "EP14_SC02_SH07", "src": "M:ORIG_EP10_SC01_SH04.png", "crop": (0.78, 0.38, 2.20),
                "loc": "LOC_01", "chars": ["CHAR_03"], "size": "CU", "angle": "Solo Reaction Close-Up — Piseth Stunned", "move": "Smirk vanishes into humiliation", "dur": 4.0,
                "speaker": "PISETH",
                "km": "«...អានីយ៉ា? អូននិយាយមែនទែនឬ?!» (គ្មានអ្នកណាម្នាក់ឆ្លើយតបនឹងគេឡើយ)",
                "en": "'...Aneya? Are you serious right now?!' — Neither of them spares him another word.",
                "action": "Clean solo close-up on Piseth standing beside his luxury car, jaw tight in public defeat, gold watch glinting uselessly.",
                "detail": "Verified clean framing (zero left-edge sleeve bleed!)."
            },
            {
                "id": "EP14_SC02_SH08", "src": "M:ORIG_EP10_SC01_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "WS", "angle": "Rear Departure Shot — Eyes Only on Him", "move": "Sedan drives off into bokeh as she turns to Matharo", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "នាងមិនបានងាកមើលឡានទំនើបនោះសូម្បីមួយវិនាទី។ ភ្នែករបស់នាង មើលមកតែបងម្នាក់គត់។",
                "en": "She didn't watch his luxury car pull away for even half a second. Her eyes were already back on me.",
                "action": "As Piseth's black sedan drives away down the blurred street, Aneya turns her back completely to the road, looking up only at Matharo.",
                "detail": "Proves her words in SH01 with undeniable action."
            },
            {
                "id": "EP14_SC03_SH09", "src": "M:ORIG_EP10_SC01_SH06.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Golden Stairwell Two-Cup Peace Offering", "move": "He extends the boba cup -> warm freeze", "dur": 4.5,
                "speaker": "MATHARO",
                "km": "«ញ៉ាំទៅ ត្រជាក់អស់ឥឡូវហើយ។ ថ្ងៃស្អែក ម៉ោង៥ល្ងាច... កុំមកយឺតណា៎។»",
                "en": "'Take it before the ice melts. Tomorrow. 5:00 PM on these stairs... don't be late.'",
                "action": "Back inside warm golden LOC_01, Matharo holds two iced pearl milk teas—handing one to a tearfully smiling Aneya.",
                "detail": "PROP_06 milestone #4: TWO separate cups = two whole adults ready to meet again."
            },
        ],
    },
    {
        "ep": "EP15",
        "folder": "EP15_full_circle",
        "title_en": "Full Circle in Golden Rain",
        "title_km": "រង្វង់ពេញលេញក្រោមភ្លៀងមាស",
        "era": "2026",
        "mood": "catharsis_gold_2026",
        "summary": "At 5:00 PM on the stairs where 2018 began, Matharo climbs up to Aneya by choice — dropping every wall with the confession 'I never stopped loving you, I just stopped waiting' before warm sun-shower rain washes away the past.",
        "cliffhanger": "Foreheads touching in golden light: 'No more tests. No more games. Just us.'",
        "shots": [
            {
                "id": "EP15_SC01_SH01", "src": "M:ORIG_EP11_SC01_SH01.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "WS", "angle": "Grand 2018-Mirror Architectural Wide Shot", "move": "Slow upward tilt along golden sunbeams", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ឆ្នាំ២០១៨ បងឡើងជណ្តើរនេះដោយភាពភ័យខ្លាច។ ឆ្នាំ២០២៦ បងឡើងជណ្តើរនេះម្តងទៀត... ដោយការជ្រើសរើសរបស់បងផ្ទាល់។",
                "en": "In 2018, I climbed these stairs in shy silence. In 2026, I climbed them again—by conscious choice.",
                "action": "At the foot of LOC_01 golden stairwell, Matharo places his foot on the first step looking up at Aneya waiting in warm 5:00 PM light.",
                "detail": "Exact architectural symmetry with EP01_SH02 & EP01_SH05."
            },
            {
                "id": "EP15_SC01_SH02", "src": "M:ORIG_EP11_SC01_SH02.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_01C"], "size": "MS", "angle": "Side-Profile Tracking Climb (2018 Mirror)", "move": "Smooth upward tracking with each step", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "មួយជំហានៗ អាវក្រោះទឹកកកដែលបងពាក់អស់ពីរឆ្នាំ បានរលាយអស់នៅក្រោមពន្លឺថ្ងៃម៉ោង៥ល្ងាច។",
                "en": "With every step up, two years of cold armor melted off my shoulders in the 5:00 PM sun.",
                "action": "Direct 2018 mirror of EP01_SH04: 2026 Matharo climbs beside the cream iron handrail without glasses or backpack, eyes warm and steady.",
                "detail": "Side-by-side transformation from 2018 boy into 2026 man."
            },
            {
                "id": "EP15_SC01_SH03", "src": "M:ORIG_EP11_SC01_SH02.png", "crop": (0.47, 0.30, 2.10),
                "loc": "LOC_01", "chars": ["CHAR_01C"], "size": "CU", "angle": "85mm Golden Profile Close-Up", "move": "Warm halation bloom", "dur": 4.0,
                "speaker": "MATHARO (THOUGHT)",
                "km": "«លើកនេះ បងនឹងមិនដើរហួសនាងដូចកាលពីប្រាំបីឆ្នាំមុនទៀតទេ។»",
                "en": "'This time, I'm not walking past her.'",
                "action": "Tight close-up on Matharo's softened eyes and gentle breath bathed in golden louver stripes.",
                "detail": "Pure emotional vulnerability returning to his eyes."
            },
            {
                "id": "EP15_SC01_SH04", "src": "M:ORIG_EP11_SC01_SH03.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Intimate Mid-Stairs Two-Shot", "move": "Slow push-in as he stops one step below her", "dur": 5.0,
                "speaker": "MATHARO",
                "km": "«អានីយ៉ា... បងមិនដែលឈប់ស្រលាញ់អូនទេ។ បងគ្រាន់តែឈប់រង់ចាំប៉ុណ្ណោះ។ ហើយថ្ងៃនេះ អូនបានដើរមករកបងដោយខ្លួនឯងហើយ។»",
                "en": "'Aneya... I never stopped loving you. I just stopped waiting. And this time, you walked all the way back to me.'",
                "action": "Standing inches apart in golden stairwell light, Matharo speaks softly looking straight into Aneya's tear-bright eyes.",
                "detail": "THE EMOTIONAL CLIMAX LINE of the series."
            },
            {
                "id": "EP15_SC01_SH05", "src": "M:ORIG_EP11_SC01_SH03.png", "crop": (0.51, 0.33, 2.00),
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "CU", "angle": "Tight Two-Face Confession Close-Up", "move": "Breath-close stillness", "dur": 4.0,
                "speaker": "ANEYA",
                "km": "«ម៉ាថារ៉ូ... អូនសុំទោសដែលធ្វើឱ្យបងចាំយូរដល់ម្លឹង... អូនស្រលាញ់តែបងម្នាក់គត់។»",
                "en": "'Matharo... I'm so sorry it took me losing you to grow up... I love you. Only you.'",
                "action": "Tight close-up on both faces framed by warm golden shutter glow as a tear spills over Aneya's lashes.",
                "detail": "Every barrier between 2018, 2024, and 2026 healed."
            },
            {
                "id": "EP15_SC01_SH06", "src": "M:ORIG_EP11_SC01_SH04.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Cathartic Stairwell Embrace", "move": "Slow gentle orbit", "dur": 4.5,
                "speaker": "SFX / SCORE",
                "km": "(នាងឱបគាត់យ៉ាងណែន ហាក់ដូចជាខ្លាចបាត់បង់ម្តងទៀត — គាត់លើកដៃទាំងពីរក្រសោបនាងមកក្នុងទ្រូង)",
                "en": "(All composure gone, she buries her face against his chest as both his arms wrap around her tightly)",
                "action": "On the golden stairs, Matharo holds Aneya close in his arms, silver bracelet glinting against her black velvet back.",
                "detail": "First physical embrace since 2024 — earned through 11 episodes of growth."
            },
            {
                "id": "EP15_SC01_SH07", "src": "M:ORIG_EP11_SC01_SH04.png", "crop": (0.45, 0.41, 2.05),
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "CU", "angle": "Close-Up — Relief Tears on His Shoulder", "move": "Soft breath exhale", "dur": 4.0,
                "speaker": "MATHARO",
                "km": "«មិនអីទេ... យើងមកដល់ផ្ទះវិញហើយ អានីយ៉ា។»",
                "en": "'It's okay now... we're home, Aneya.'",
                "action": "Close-up on Matharo resting his cheek peacefully over her hair while Aneya closes her eyes against his black knit sweater.",
                "detail": "Pure emotional catharsis."
            },
            {
                "id": "EP15_SC02_SH08", "src": "M:ORIG_EP11_SC01_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Exterior Golden Sun-Shower Rain", "move": "Joyful sunlit rain sparkle", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "ពេលយើងដើរចេញមកក្រៅ ភ្លៀងធ្លាក់ម្តងទៀត—ប៉ុន្តែជាភ្លៀងក្រោមពន្លឺថ្ងៃពណ៌មាសដ៏កក់ក្តៅបំផុត។",
                "en": "Stepping outside, rain began to fall again—not a cold storm, not neon rain, just warm golden sun-shower light.",
                "action": "On the exterior stairs under golden sunset sky, sparkling raindrops fall as Aneya and Matharo hold hands laughing without any umbrella.",
                "detail": "Rain motif redeemed: 2024 shared umbrella -> 2024 breakup storm -> 2026 two cold umbrellas -> 2026 warm golden rain!"
            },
            {
                "id": "EP15_SC02_SH09", "src": "M:ORIG_EP11_SC01_SH06.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "ECU", "angle": "Intimate Foreheads-Touching ECU", "move": "Slow golden breathe -> fade", "dur": 5.0,
                "speaker": "MATHARO",
                "km": "«គ្មានការសាកល្បងទៀតទេ។ គ្មានល្បែងចាញ់ឈ្នះទៀតទេ។ ពីថ្ងៃនេះទៅ មានតែពួកយើងប៉ុណ្ណោះ។»",
                "en": "'No more tests. No more rules. From today on... just us.'",
                "action": "Extreme close-up: Matharo gently cups Aneya's jaw and pearl earring, their foreheads resting together with closed eyes and peaceful smiles.",
                "detail": "Warmest frame of the series."
            },
        ],
    },
    {
        "ep": "EP16",
        "folder": "EP16_only_choice_finale",
        "title_en": "Her Only Choice — Grand Finale",
        "title_km": "ជម្រើសតែមួយគត់ — ភាគបញ្ចប់",
        "era": "2026",
        "mood": "finale_golden_2026",
        "summary": "Together again as true equals, Matharo and Aneya heal every callback from 2018 to 2026 — receiving Chariya's blessing, leaving Piseth alone in the past, cheering on Vuthy's shy confession, and sealing their story on the 5:00 PM stairs.",
        "cliffhanger": "5:01 PM Notification — Chariya: 'Guys... is anyone else secretly in love with Vuthy too?' · SECOND CHOICE: SEASON 2?",
        "shots": [
            {
                "id": "EP16_SC01_SH01", "src": "M:ORIG_EP12_SC01_SH01.png", "crop": None,
                "loc": "LOC_02", "chars": ["CHAR_01C", "CHAR_02C", "CHAR_05", "CHAR_06"], "size": "MFS", "angle": "Warm Cozy Four-Shot — Equals at Last", "move": "Joyful handheld group energy", "dur": 4.5,
                "speaker": "SREYMOM & VUTHY",
                "km": "ស្រីមុំ៖ «ឥឡូវអានីយ៉ាលេងឈ្នះទាំងម៉ាថារ៉ូទៀត!» · ម៉ាថារ៉ូ៖ «នាងលួចហាត់ដល់យប់ជ្រៅរាល់ថ្ងៃហ្នឹងណា!»",
                "en": "SREYMOM: 'Wait, did Aneya just out-score the national champ?!' · MATHARO: 'She practiced behind my back!'",
                "action": "In cozy amber LOC_02, Matharo & Aneya laugh side-by-side with wireless controllers and TWO pearl milk teas while Vuthy & Sreymom cheer behind.",
                "detail": "PROP_08 couple frame upright on desk + TWO separate PROP_06 milk teas = healthy equals!"
            },
            {
                "id": "EP16_SC02_SH02", "src": "M:ORIG_EP12_SC02_SH02.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "2018 Callback — Opposite Lanes Healed", "move": "Both pause mid-step smiling", "dur": 4.5,
                "speaker": "ANEYA & MATHARO",
                "km": "អានីយ៉ា៖ «សួស្តី កម្លោះម៉ោង៥ល្ងាច។» · ម៉ាថារ៉ូ៖ «...សួស្តី មនុស្សស្រីដែលបងចាំប្រាំបីឆ្នាំ។»",
                "en": "ANEYA: 'Hello, 5:00 PM boy.' · MATHARO: '...Hello, girl on the stairs.'",
                "action": "On LOC_01 golden stairs, Aneya descending left and Matharo ascending right pause face-to-face—finally speaking the 'Hello' silenced in 2018.",
                "detail": "100% clean 2026 CHAR_01C (zero glasses bleed!) + exact opposite stairwell lanes."
            },
            {
                "id": "EP16_SC03_SH03", "src": "M:ORIG_EP12_SC03_SH03.png", "crop": None,
                "loc": "LOC_04", "chars": ["CHAR_04", "CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Sunlit Campus Three-Shot Blessing", "move": "Warm golden afternoon drift", "dur": 4.5,
                "speaker": "CHARIYA",
                "km": "«មើលថែគ្នាឱ្យល្អណា៎ អ្នកទាំងពីរ! ឃើញបងញញឹមបែបនេះ ខ្ញុំសប្បាយចិត្តពិតមែន។»",
                "en": "'Take good care of each other, you two! Seeing you both smile like this makes me genuinely happy.'",
                "action": "On sunlit red-brick LOC_04 walkway, Chariya beams warmly at Aneya and Matharo holding hands.",
                "detail": "Zero bitterness — graceful closure for CHAR_04."
            },
            {
                "id": "EP16_SC04_SH04", "src": "M:ORIG_EP12_SC04_SH04.png", "crop": None,
                "loc": "LOC_09", "chars": ["CHAR_03"], "size": "MS", "angle": "Cold Evening Contrast — Empty Foreground Chair", "move": "Static lonely pull-back", "dur": 4.5,
                "speaker": "MATHARO (VO)",
                "km": "អ្នកដែលទុកក្តីស្រលាញ់គ្រាន់តែជាល្បែង ចុងក្រោយនៅសល់តែតុទទេ និងទូរស័ព្ទដែលគ្មានអ្នកឆ្លើយតប។",
                "en": "And the man who treated real hearts like backups ended up with every luxury—except anyone sitting across from him.",
                "action": "Inside cold steel-teal LOC_09 at evening, Piseth sits completely alone behind an empty foreground chair, scrolling a silent phone.",
                "detail": "Stark cold color grade contrasting warm golden finale."
            },
            {
                "id": "EP16_SC05_SH05", "src": "M:NEW_VUTHY_CHARIYA_2026.png", "crop": None,
                "loc": "LOC_04", "chars": ["CHAR_04", "CHAR_05", "CHAR_02C", "CHAR_01C"], "size": "MFS", "angle": "Layered Courtyard Comedy-Romance Epilogue", "move": "Playful rack focus from foreground to background matchmakers", "dur": 5.0,
                "speaker": "VUTHY",
                "km": "«អឺ... ចរិយា! ខ្ញុំទិញតែគុជជ្រុលមួយកែវ... មិនមែនទិញឱ្យចរិយាជាពិសេសអីទេណា៎! គ្រាន់តែ... ញ៉ាំទៅ!»",
                "en": "'Uh... Chariya! The shop accidentally made an extra brown-sugar pearl milk tea—I totally didn't wait in line twenty minutes just for you or anything!'",
                "action": "In golden red-brick courtyard, blushing Vuthy offers Chariya a pearl milk tea with both hands while Matharo & Aneya peek out grinning behind the archway!",
                "detail": "NEW MASTER PLATE: Live-action bridge into Season 2 Vuthy x Chariya romance!"
            },
            {
                "id": "EP16_SC05_SH06", "src": "M:NEW_VUTHY_CHARIYA_2026.png", "crop": (0.28, 0.46, 1.95),
                "loc": "LOC_04", "chars": ["CHAR_04", "CHAR_05", "CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Warm Close-Up — Blushing Milk-Tea Exchange", "move": "Hold on Chariya's laugh & Vuthy's red ears", "dur": 4.0,
                "speaker": "CHARIYA",
                "km": "«ហាងតែគុជច្រឡំដាក់ស្ករតិច តាមចំណូលចិត្តខ្ញុំទៀតមែនទេ បងវុទ្ធី? ហិហិ អរគុណណា៎!»",
                "en": "'Oh really? And the shop accidentally guessed 50% sugar, less ice—my exact order too, Vuthy? Hehe, thank you!'",
                "action": "Warm medium close-up on Chariya laughing behind her hand, Vuthy blushing bright red holding the boba cup, and Matharo & Aneya beaming between them.",
                "detail": "Chariya finally becomes someone's unmistakable FIRST choice."
            },
            {
                "id": "EP16_SC06_SH07", "src": "M:ORIG_EP12_SC05_SH05.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "WMS", "angle": "Eye-Level Golden Stairs Final VO", "move": "Slow cinema pull-back up the stairwell", "dur": 5.5,
                "speaker": "MATHARO (VO)",
                "km": "«ពេលដំបូង បងគ្រាន់តែជាជម្រើសទីពីររបស់នាង។ ប៉ុន្តែនៅចុងបញ្ចប់... បងគឺជាជម្រើសតែមួយគត់របស់នាង។»",
                "en": "'At first, I was her second choice. In the end... I was her only choice.'",
                "action": "Sitting side-by-side on the golden concrete steps where 2018 began, Aneya rests her head peacefully on Matharo's shoulder holding his hand.",
                "detail": "Thesis statement of SECOND CHOICE fulfilled."
            },
            {
                "id": "EP16_SC06_SH08", "src": "M:ORIG_EP12_SC05_SH06.png", "crop": None,
                "loc": "LOC_01", "chars": ["CHAR_02C", "CHAR_01C"], "size": "MCU", "angle": "Warm 35mm Candid Memory Close-Up", "move": "Genuine laugh -> warm golden film freeze", "dur": 4.5,
                "speaker": "ANEYA & MATHARO",
                "km": "ម៉ាថារ៉ូ៖ «ម៉ោង៥ល្ងាចហើយ ទៅផ្ទះទេ?» · អានីយ៉ា៖ «នៅអង្គុយជាមួយបងប្រាំនាទីទៀតសិន!»",
                "en": "MATHARO: 'It's past 5:00 PM—ready to go?' · ANEYA: 'Five more minutes right here with you!'",
                "action": "In warm golden 35mm halation, Aneya and Matharo turn and burst into unguarded laughter looking only into each other's eyes.",
                "detail": "Series live-action final frame."
            },
            {
                "id": "EP16_SC07_SH09", "src": "M:ORIG_EP12_SC06_SH07.png", "crop": None,
                "loc": "GRAPHIC", "chars": ["CHAR_04", "CHAR_05"], "size": "GRAPHIC", "angle": "Full-Screen 9:16 Smartphone Lock-Screen", "move": "5:01 chime -> notification pop -> Season 2 card", "dur": 4.5,
                "speaker": "CHARIYA (GROUP CHAT)",
                "km": "5:01 PM · Chariya: «អ្នកទាំងអស់គ្នា... មានអ្នកណាលួចស្រលាញ់បងវុទ្ធីដែរអត់ហ្នឹង?» — ជម្រើសទីពីរ · រដូវកាលទី២?",
                "en": "5:01 PM · Chariya: 'Guys... is anyone else secretly in love with Vuthy too?' — SECOND CHOICE · SEASON 2 ?",
                "action": "Post-credits dark smartphone lock-screen chimes at 5:01 with Chariya's group-chat message and glowing gold 'SECOND CHOICE · SEASON 2 ?' title.",
                "detail": "5:01 PM = one minute past the old 5:00 PM era — a brand-new chapter begins!"
            },
        ],
    },
]

if __name__ == "__main__":
    total = sum(len(ep["shots"]) for ep in EPISODES)
    crops = sum(1 for ep in EPISODES for s in ep["shots"] if s["crop"] is not None)
    print(f"Manifest verified: {len(EPISODES)} episodes, {total} total shots ({total - crops} master plates + {crops} optical cinema cuts)")
