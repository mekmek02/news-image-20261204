#!/usr/bin/env python3
"""Render an original 1024x1024 newspaper front page for 4 December 2026.

All artwork is drawn programmatically with Pillow; no external images.
Story facts and source URLs are documented in README.md.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 242, 231)
INK = (20, 20, 20)
MUTED = (82, 78, 70)
RED = (179, 35, 27)
NAVY = (24, 54, 93)
TEAL = (0, 105, 105)
AMBER = (176, 106, 0)
PLUM = (105, 42, 92)
GREEN = (38, 105, 58)
CARD = (255, 252, 245)
RULE = (190, 182, 166)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(path, size)


def wrap(draw: ImageDraw.ImageDraw, text: str, fnt, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_wrapped(draw, xy, text, fnt, fill, max_width, line_gap=4, max_lines=None):
    x, y = xy
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None and len(lines) > max_lines:
        raise ValueError(f"Text needs {len(lines)} lines, max {max_lines}: {text!r}")
    ascent, descent = fnt.getmetrics()
    step = ascent + descent + line_gap
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


def centered(draw, cx, y, text, fnt, fill):
    width = draw.textlength(text, font=fnt)
    draw.text((cx - width / 2, y), text, font=fnt, fill=fill)
    ascent, descent = fnt.getmetrics()
    return y + ascent + descent


def card(draw, box, accent):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=14, fill=CARD, outline=RULE, width=2)
    draw.rounded_rectangle((x0, y0, x0 + 10, y1), radius=5, fill=accent)


def story(draw, box, accent, kicker, headline, body, source):
    x0, y0, x1, y1 = box
    card(draw, box, accent)
    tx = x0 + 26
    tw = x1 - tx - 18
    y = y0 + 14
    draw.text((tx, y), kicker, font=font(SANS_B, 16), fill=accent)
    y += 26
    y = draw_wrapped(draw, (tx, y), headline, font(SERIF_B, 27), INK, tw, 2, 2)
    y += 4
    y = draw_wrapped(draw, (tx, y), body, font(SANS, 18), (45, 43, 40), tw, 3, 3)
    draw.text((tx, y1 - 26), source, font=font(SANS_B, 15), fill=MUTED)


def lead_visual(draw, box):
    """Sun, thermometer and Pacific waves, drawn from primitives."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, radius=16, fill=(255, 232, 205), outline=(224, 178, 120), width=2)
    cx, cy = x0 + 88, y0 + 58
    for angle in range(0, 360, 30):
        import math

        r1, r2 = 42, 56
        draw.line(
            (
                cx + r1 * math.cos(math.radians(angle)),
                cy + r1 * math.sin(math.radians(angle)),
                cx + r2 * math.cos(math.radians(angle)),
                cy + r2 * math.sin(math.radians(angle)),
            ),
            fill=(232, 126, 26),
            width=6,
        )
    draw.ellipse((cx - 38, cy - 38, cx + 38, cy + 38), fill=(245, 166, 35), outline=(196, 92, 12), width=3)

    # Thermometer
    tx = x1 - 72
    draw.rounded_rectangle((tx - 15, y0 + 14, tx + 15, y0 + 112), radius=16, fill=(255, 252, 245), outline=INK, width=3)
    draw.rectangle((tx - 7, y0 + 46, tx + 7, y0 + 112), fill=RED)
    draw.ellipse((tx - 24, y0 + 98, tx + 24, y0 + 146), fill=RED, outline=INK, width=3)
    for i in range(4):
        yy = y0 + 30 + i * 24
        draw.line((tx + 18, yy, tx + 34, yy), fill=INK, width=3)

    centered(draw, (x0 + x1) / 2, y0 + 150, "+3.7°C", font(SANS_B, 36), RED)
    centered(draw, (x0 + x1) / 2, y0 + 196, "Pacific, Dec–Feb", font(SANS_B, 16), INK)



def main() -> None:
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    margin = 36
    right = W - margin

    # Masthead
    centered(draw, W / 2, 18, "THE WORLD IN ONE PAGE", font(SERIF_B, 54), INK)
    centered(
        draw,
        W / 2,
        84,
        "Friday 4 December 2026  •  Six stories shaping the day",
        font(SANS_B, 20),
        RED,
    )
    draw.line((margin, 122, right, 122), fill=INK, width=4)
    draw.line((margin, 130, right, 130), fill=RED, width=2)

    # Lead story
    lead_box = (margin, 146, right, 404)
    card(draw, lead_box, RED)
    tx, tw = margin + 28, 590
    draw.text((tx, 162), "CLIMATE  •  GLOBAL  •  UN / WMO, 3 DEC", font=font(SANS_B, 17), fill=RED)
    y = draw_wrapped(
        draw,
        (tx, 188),
        "STRONGEST EL NIÑO ON RECORD",
        font(SERIF_B, 44),
        INK,
        tw,
        2,
        2,
    )
    y += 6
    y = draw_wrapped(
        draw,
        (tx, y),
        "The UN weather agency warns it will peak in December–January, "
        "with a near-100% chance of lasting through March.",
        font(SANS, 21),
        (45, 43, 40),
        tw,
        4,
        3,
    )
    lead_visual(draw, (668, 162, right - 18, 386))

    # Four mid-page stories in two columns
    col_w = (right - margin - 18) // 2
    left_box_x = (margin, margin + col_w)
    right_box_x = (margin + col_w + 18, right)
    rows = [(418, 612), (626, 820)]

    story(
        draw,
        (left_box_x[0], rows[0][0], left_box_x[1], rows[0][1]),
        NAVY,
        "TECHNOLOGY  •  UNITED STATES",
        "Senators grill Nvidia chief",
        "Huang acknowledged computers with Nvidia chips were smuggled into China.",
        "Source: Reuters, 3 Dec",
    )
    story(
        draw,
        (right_box_x[0], rows[0][0], right_box_x[1], rows[0][1]),
        PLUM,
        "POLITICS  •  INDIA",
        "India backs 33% women's quota",
        "Parliament linked the quota to delimitation; upper house voted 177–65. Target: 2029.",
        "Source: Hindu BusinessLine, 3 Dec",
    )
    story(
        draw,
        (left_box_x[0], rows[1][0], left_box_x[1], rows[1][1]),
        TEAL,
        "DISASTER  •  NEPAL",
        "Flood toll rises to 5,366",
        "3,915 missing declared dead after August floods; 1,370 still missing.",
        "Source: CNN, 3 Dec",
    )
    story(
        draw,
        (right_box_x[0], rows[1][0], right_box_x[1], rows[1][1]),
        AMBER,
        "HUMANITARIAN  •  HORN OF AFRICA",
        "$2.8bn gap to avert famine",
        "UN plans for Sudan, South Sudan and Somalia are not half funded.",
        "Source: UN News, 2 Dec",
    )

    # Wide closing story: the forum running on 4 December itself
    story(
        draw,
        (margin, 834, right, 966),
        GREEN,
        "ECONOMY  •  BALI, INDONESIA",
        "Bali forum chases $30bn in deals",
        "New Asia Forum (3–4 Dec) moves to deal talks today, targeting $30bn across eight sectors.",
        "Source: Investortrust.id, 3 Dec",
    )

    centered(
        draw,
        W / 2,
        974,
        "Checked 4 Dec 2026, 07:05 WIB. Most developments were reported 2–3 Dec; full source URLs in README.",
        font(SANS, 15),
        MUTED,
    )

    out = Path(__file__).with_name("entry.png")
    img.save(out, format="PNG", optimize=True)
    print(f"Wrote {out} ({out.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
