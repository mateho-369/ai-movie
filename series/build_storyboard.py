#!/usr/bin/env python3
"""Reusable storyboard & audit-sheet builder for SECOND CHOICE (TikTok AI Series)."""

import os
from PIL import Image, ImageDraw, ImageFont

BG = (13, 13, 18)          # #0d0d12
CARD_BG = (22, 22, 30)     # #16161e
GOLD = (240, 196, 80)      # #f0c450
WHITE = (235, 235, 242)
MUTED = (165, 168, 182)
GREEN = (95, 211, 141)     # #5fd38d
BORDER_STD = (58, 60, 74)
BORDER_FIX = (76, 175, 118)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(bold: bool, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(FONT_BOLD if bold else FONT_REG, size)


def draw_centered(draw: ImageDraw.ImageDraw, y: int, width: int, text: str, fnt, fill):
    bbox = draw.textbbox((0, 0), text, font=fnt)
    tw = bbox[2] - bbox[0]
    draw.text(((width - tw) // 2, y), text, font=fnt, fill=fill)


def build_episode_board(
    out_path: str,
    title: str,
    subtitle: str,
    footer: str,
    shots_dir: str,
    shots: list[tuple[str, str, str]],  # (filename, label, status: 'std'|'fix'|'cliff')
    cols: int = 4,
    board_width: int = 1360,
):
    pad_x = 24
    gap_x = 16
    gap_y = 20
    header_h = 92
    footer_h = 48
    label_h = 34

    rows = (len(shots) + cols - 1) // cols
    cell_w = (board_width - 2 * pad_x - (cols - 1) * gap_x) // cols
    img_h = int(round(cell_w * (1376 / 768)))
    cell_h = img_h + label_h

    board_h = header_h + rows * cell_h + (rows - 1) * gap_y + footer_h
    canvas = Image.new("RGB", (board_width, board_h), BG)
    draw = ImageDraw.Draw(canvas)

    f_title = font(True, 28)
    f_sub = font(False, 15)
    f_lbl = font(True, 12)
    f_foot = font(False, 13)

    draw_centered(draw, 20, board_width, title, f_title, GOLD)
    draw_centered(draw, 58, board_width, subtitle, f_sub, MUTED)

    for idx, (fname, label, kind) in enumerate(shots):
        r = idx // cols
        c = idx % cols
        x = pad_x + c * (cell_w + gap_x)
        y = header_h + r * (cell_h + gap_y)

        img_path = os.path.join(shots_dir, fname)
        im = Image.open(img_path).convert("RGB").resize((cell_w, img_h), Image.Resampling.LANCZOS)
        canvas.paste(im, (x, y))

        # Label bar
        draw.rectangle([x, y + img_h, x + cell_w - 1, y + cell_h - 1], fill=CARD_BG)

        border_col = BORDER_FIX if kind == "fix" else (GOLD if kind == "cliff" else BORDER_STD)
        text_col = GREEN if kind == "fix" else (GOLD if kind == "cliff" else WHITE)
        draw.rectangle([x, y, x + cell_w - 1, y + img_h - 1], outline=border_col, width=2)

        # Fit label text cleanly inside cell_w
        lbl_fnt = f_lbl
        for sz in (12, 11, 10, 9):
            cand = font(True, sz)
            bb = draw.textbbox((0, 0), label, font=cand)
            if (bb[2] - bb[0]) <= cell_w - 12:
                lbl_fnt = cand
                break
        bb = draw.textbbox((0, 0), label, font=lbl_fnt)
        tw = bb[2] - bb[0]
        th = bb[3] - bb[1]
        draw.text((x + (cell_w - tw) // 2, y + img_h + (label_h - th) // 2 - 2), label, font=lbl_fnt, fill=text_col)

    draw_centered(draw, board_h - footer_h + 14, board_width, footer, f_foot, MUTED)

    if out_path.lower().endswith((".jpg", ".jpeg")):
        canvas.save(out_path, "JPEG", quality=92, optimize=True)
    else:
        canvas.save(out_path, "PNG", optimize=True, compress_level=9)


def build_audit_sheet(out_path: str, title: str, sections: list[tuple[str, str, list[tuple[str, bool]]]]):
    """Build combined 2-episode vertical audit sheet as crisp JPEG."""
    width = 1440
    pad_x = 24
    gap_x = 14
    gap_y = 14
    cols = 4
    cell_w = (width - 2 * pad_x - (cols - 1) * gap_x) // cols
    img_h = int(round(cell_w * (1376 / 768)))
    lbl_h = 28
    cell_h = img_h + lbl_h

    top_h = 74
    sec_title_h = 40
    sec_gap = 26
    foot_h = 44

    total_h = top_h + foot_h
    for _, _, items in sections:
        rows = (len(items) + cols - 1) // cols
        total_h += sec_title_h + rows * cell_h + (rows - 1) * gap_y + sec_gap

    canvas = Image.new("RGB", (width, total_h), BG)
    draw = ImageDraw.Draw(canvas)

    f_title = font(True, 28)
    f_sec = font(True, 18)
    f_lbl = font(True, 12)
    f_foot = font(False, 13)

    draw_centered(draw, 22, width, title, f_title, GOLD)

    cur_y = top_h
    for sec_name, shots_dir, items in sections:
        draw.text((pad_x, cur_y + 6), sec_name, font=f_sec, fill=GOLD)
        cur_y += sec_title_h
        rows = (len(items) + cols - 1) // cols
        for idx, (fname, fixed) in enumerate(items):
            r = idx // cols
            c = idx % cols
            x = pad_x + c * (cell_w + gap_x)
            y = cur_y + r * (cell_h + gap_y)
            im = Image.open(os.path.join(shots_dir, fname)).convert("RGB").resize((cell_w, img_h), Image.Resampling.LANCZOS)
            canvas.paste(im, (x, y))
            draw.rectangle([x, y + img_h, x + cell_w - 1, y + cell_h - 1], fill=CARD_BG)
            bcol = BORDER_FIX if fixed else BORDER_STD
            tcol = GREEN if fixed else WHITE
            draw.rectangle([x, y, x + cell_w - 1, y + img_h - 1], outline=bcol, width=2)
            tag = f"S{idx+1:02d}" + (" · REGENERATED" if fixed else " · QC PASS")
            bb = draw.textbbox((0, 0), tag, font=f_lbl)
            draw.text((x + (cell_w - (bb[2] - bb[0])) // 2, y + img_h + 6), tag, font=f_lbl, fill=tcol)
        cur_y += rows * cell_h + (rows - 1) * gap_y + sec_gap

    draw_centered(
        draw,
        total_h - foot_h + 12,
        width,
        "DIRECTOR RE-AUDIT COMPLETE — face-lock · era wardrobe · camera-POV · zero text artifacts · physical & prop continuity",
        f_foot,
        MUTED,
    )
    canvas.save(out_path, "JPEG", quality=90, optimize=True)


if __name__ == "__main__":
    build_episode_board(
        out_path="series/EP01_the_stairs/EP01_STORYBOARD.png",
        title="EP 01 — THE STAIRS · FINAL STORYBOARD (QC PASSED 8/8)",
        subtitle="SECOND CHOICE · 2018 -> 2024 · S1, S3, S6, S7 regenerated & director-verified · faces & uniforms locked",
        footer="SCRIPT: EP01_the_stairs/script.md · Khmer VO · END FRAME: «EP 02 ->» · zero camera-stare · zero foreign text · zero fake overlays",
        shots_dir="series/EP01_the_stairs/shots",
        cols=4,
        shots=[
            ("scene_01.png", "S1 · THE HOOK — walks down (FIXED)", "fix"),
            ("scene_02.png", "S2 · THE RITUAL — he climbs up", "std"),
            ("scene_03.png", "S3 · THE PASSING — crossing (FIXED)", "fix"),
            ("scene_04.png", "S4 · THE FREEZE — looks back", "std"),
            ("scene_05.png", "S5 · WORD NEVER CAME — sunset window", "std"),
            ("scene_06.png", "S6 · MONTH AFTER MONTH (FIXED)", "fix"),
            ("scene_07.png", "S7 · SMASH CUT 2024 (FIXED)", "fix"),
            ("scene_08.png", "S8 · CLIFFHANGER — Aneya request", "cliff"),
        ],
    )

    build_episode_board(
        out_path="series/EP02_the_message/EP02_STORYBOARD.png",
        title="EP 02 — THE MESSAGE · FINAL STORYBOARD (QC PASSED 6/6)",
        subtitle="SECOND CHOICE · 2024 · all 6 shots visible in 2x3 grid · S6 over-shoulder phone physics fixed",
        footer="SCRIPT: EP02_the_message/script.md · Khmer VO · END FRAME: «EP 03 ->» · accurate OTS phone · locked 2024 looks",
        shots_dir="series/EP02_the_message/shots",
        cols=3,
        board_width=1260,
        shots=[
            ("scene_01.png", "S1 · TYPING. DELETING. (2024)", "std"),
            ("scene_02.png", "S2 · HER SIDE — she smiles", "std"),
            ("scene_03.png", "S3 · THE REUNION — two milk teas", "std"),
            ("scene_04.png", "S4 · ONE UMBRELLA — evening rain", "std"),
            ("scene_05.png", "S5 · THE QUESTION — she says yes", "std"),
            ("scene_06.png", "S6 · CLIFFHANGER — «P» OTS (FIXED)", "fix"),
        ],
    )

    build_episode_board(
        out_path="series/EP03_three_months_of_heaven/EP03_STORYBOARD.png",
        title="EP 03 — THREE MONTHS OF HEAVEN · FINAL STORYBOARD (QC PASSED 6/6)",
        subtitle="SECOND CHOICE · 2024 · all 6 shots visible in 2x3 grid · S3 grey hoodie & S4 shoes fixed",
        footer="SCRIPT: EP03_three_months_of_heaven/script.md · Khmer VO · END FRAME: «EP 04 ->» · era wardrobe & props locked",
        shots_dir="series/EP03_three_months_of_heaven/shots",
        cols=3,
        board_width=1260,
        shots=[
            ("scene_01.png", "S1 · HEAVEN OPENS — campus walk", "std"),
            ("scene_02.png", "S2 · GAMING COUPLE — Vuthy teases", "std"),
            ("scene_03.png", "S3 · MILK TEA — two straws (FIXED)", "fix"),
            ("scene_04.png", "S4 · RAIN RUN — both in shoes (FIXED)", "fix"),
            ("scene_05.png", "S5 · THE SAVING — envelope for her", "std"),
            ("scene_06.png", "S6 · CLIFFHANGER — smiling at phone", "cliff"),
        ],
    )

    build_episode_board(
        out_path="series/EP04_second_choice/EP04_STORYBOARD.png",
        title="EP 04 — SECOND CHOICE · FINAL STORYBOARD (QC PASSED 7/7)",
        subtitle="SECOND CHOICE · 2024 · THE KNIFE — S1, S3, S5 regenerated · kraft gift box & walk-away continuity locked",
        footer="SCRIPT: EP04_second_choice/script.md · Khmer VO · END FRAME: «Who will he become? -> EP 05»",
        shots_dir="series/EP04_second_choice/shots",
        cols=4,
        shots=[
            ("scene_01.png", "S1 · THE SURPRISE — gift box (FIXED)", "fix"),
            ("scene_02.png", "S2 · OVERHEARD TRUTH — corner call", "std"),
            ("scene_03.png", "S3 · RAIN CONFRONTATION (FIXED)", "fix"),
            ("scene_04.png", "S4 · THE KNIFE — «Second choice.»", "cliff"),
            ("scene_05.png", "S5 · THE BREAK — walks away (FIXED)", "fix"),
            ("scene_06.png", "S6 · FACE-DOWN — photo frame", "std"),
            ("scene_07.png", "S7 · ACT 1 OUT — tears become steel", "std"),
        ],
    )

    build_audit_sheet(
        out_path="series/SERIES_AUDIT_part1_EP01-02.jpg",
        title="SERIES RE-AUDIT — PART 1: EP01 + EP02 (14/14 QC VERIFIED)",
        sections=[
            (
                "EP01 — THE STAIRS (2018 -> 2024)",
                "series/EP01_the_stairs/shots",
                [
                    ("scene_01.png", True),
                    ("scene_02.png", False),
                    ("scene_03.png", True),
                    ("scene_04.png", False),
                    ("scene_05.png", False),
                    ("scene_06.png", True),
                    ("scene_07.png", True),
                    ("scene_08.png", False),
                ],
            ),
            (
                "EP02 — THE MESSAGE (2024)",
                "series/EP02_the_message/shots",
                [
                    ("scene_01.png", False),
                    ("scene_02.png", False),
                    ("scene_03.png", False),
                    ("scene_04.png", False),
                    ("scene_05.png", False),
                    ("scene_06.png", True),
                ],
            ),
        ],
    )

    build_audit_sheet(
        out_path="series/SERIES_AUDIT_part2_EP03-04.jpg",
        title="SERIES RE-AUDIT — PART 2: EP03 + EP04 (13/13 QC VERIFIED)",
        sections=[
            (
                "EP03 — THREE MONTHS OF HEAVEN (2024)",
                "series/EP03_three_months_of_heaven/shots",
                [
                    ("scene_01.png", False),
                    ("scene_02.png", False),
                    ("scene_03.png", True),
                    ("scene_04.png", True),
                    ("scene_05.png", False),
                    ("scene_06.png", False),
                ],
            ),
            (
                "EP04 — SECOND CHOICE (2024)",
                "series/EP04_second_choice/shots",
                [
                    ("scene_01.png", True),
                    ("scene_02.png", False),
                    ("scene_03.png", True),
                    ("scene_04.png", False),
                    ("scene_05.png", True),
                    ("scene_06.png", False),
                    ("scene_07.png", False),
                ],
            ),
        ],
    )
    print("All 4 episode storyboards + 2 series audit sheets rebuilt successfully.")
