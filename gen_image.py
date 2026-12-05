#!/usr/bin/env python3
"""Draw entry.png: a newspaper front page summing up the world news of
Friday 4 December 2026.

Everything is fixed at build time: layout, fonts, palette and text. No
timestamps, no randomness, no network, so the PNG is byte-identical on
every run. Rendered with PIL and the DejaVu fonts shipped with the OS.

    python3 gen_image.py   # writes entry.png beside this file
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 242, 232)
INK = (22, 22, 22)
NAVY = (24, 38, 68)
NAVY_SOFT = (44, 62, 100)
GOLD = (233, 194, 92)
RED = (178, 34, 46)
RULE = (188, 178, 156)
PANEL = (255, 253, 247)
PANEL_EDGE = (205, 195, 171)
MUTED = (96, 88, 72)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def wrap_text(draw, text, font, max_width):
    """Greedy word wrap; returns the lines that fit inside max_width."""
    lines, current = [], ""
    for word in text.split():
        trial = (current + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def put_lines(draw, lines, x, y, font, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=font, fill=fill)
        y += leading
    return y


def shrink_to_fit(draw, text, max_width, start, smallest, max_lines=2):
    """Largest bold size (start down to smallest) whose wrap fits max_lines."""
    for size in range(start, smallest - 1, -1):
        fnt = load(SANS_BOLD, size)
        lines = wrap_text(draw, text, fnt, max_width)
        if len(lines) <= max_lines:
            return fnt, lines
    fnt = load(SANS_BOLD, smallest)
    return fnt, wrap_text(draw, text, fnt, max_width)[:max_lines]


def disc(draw, cx, cy, radius, colour, glyph, glyph_font, glyph_fill=(255, 255, 255)):
    """Coloured disc with a white ring and a centred glyph."""
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius], fill=colour)
    draw.ellipse([cx - radius, cy - radius, cx + radius, cy + radius],
                 outline=(255, 255, 255), width=3)
    width = draw.textlength(glyph, font=glyph_font)
    draw.text((cx - width / 2, cy - glyph_font.size / 2 - 2),
              glyph, font=glyph_font, fill=glyph_fill)


def boat(draw, cx, cy, scale, hull, sail):
    """A tiny boat: triangular sail above a hull, drawn inside a disc."""
    draw.polygon([(cx, cy - 26 * scale), (cx, cy + 6 * scale),
                  (cx + 20 * scale, cy + 6 * scale)], fill=sail)
    draw.polygon([(cx - 4 * scale, cy - 22 * scale), (cx - 4 * scale, cy + 6 * scale),
                  (cx - 20 * scale, cy + 6 * scale)], fill=(255, 255, 255))
    draw.polygon([(cx - 26 * scale, cy + 8 * scale), (cx + 26 * scale, cy + 8 * scale),
                  (cx + 18 * scale, cy + 22 * scale),
                  (cx - 18 * scale, cy + 22 * scale)], fill=hull)


def masthead(draw):
    draw.rectangle([0, 0, W, 172], fill=NAVY)
    draw.rectangle([0, 172, W, 176], fill=GOLD)
    title = load(SERIF_BOLD, 80)
    date = load(SANS_BOLD, 54)
    sub = load(SANS_BOLD, 22)
    for text, fnt, y, fill in (
        ("THE WORLD", title, 6, (255, 255, 255)),
        ("4 DECEMBER 2026", date, 88, GOLD),
        ("FRIDAY  \u2022  THE DAY'S WORLD NEWS IN ONE PAGE", sub, 146, (198, 208, 228)),
    ):
        width = draw.textlength(text, font=fnt)
        draw.text(((W - width) / 2, y), text, font=fnt, fill=fill)


def lead_story(draw):
    x, y, w, h = 28, 192, W - 56, 148
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_EDGE, width=2)
    draw.rectangle([x, y, x + 10, y + h], fill=RED)
    kicker = load(SANS_BOLD, 21)
    draw.text((x + 122, y + 12), "SENEGAL  \u2014  LEAD STORY", font=kicker, fill=RED)
    headline = load(SANS_BOLD, 33)
    put_lines(draw,
              ["Migrant boat sinks off Mauritania \u2014",
               "224 feared dead, 171 survived"],
              x + 122, y + 40, headline, INK, 40)
    body = load(SANS, 23)
    draw.text((x + 122, y + 114),
              "395 aboard the boat from Bargny; the route's worst tragedy",
              font=body, fill=MUTED)
    cx, cy = x + 64, y + h // 2
    draw.ellipse([cx - 44, cy - 44, cx + 44, cy + 44], fill=NAVY)
    draw.ellipse([cx - 44, cy - 44, cx + 44, cy + 44],
                 outline=(255, 255, 255), width=3)
    boat(draw, cx, cy - 2, 0.85, (255, 255, 255), GOLD)


# kicker, accent colour, glyph, headline, one-line body
GRID = [
    ("PAPUA", (164, 52, 44), "P",
     "62 killed in separatist unrest in Papua",
     "11,100+ flee after dorm attack"),
    ("UKRAINE", (36, 84, 150), "U",
     "33 civilians killed in 3 days of strikes",
     "Kyiv mall hit; envoy summoned"),
    ("GAZA", (16, 118, 96), "G",
     "Boy drowns as storms flood Gaza tents again",
     "Thousands flee in 2nd storm"),
    ("USA  \u2022  NVIDIA", (28, 108, 62), "N",
     "Huang admits Nvidia chips smuggled to China",
     "Shares fall >7%; Warren: he lied"),
    ("BITCOIN", (196, 110, 20), "B",
     "Bitcoin crashes to ~$51,000, a 2-year low",
     "Down ~14% on quantum warning"),
    ("VENEZUELA", (108, 64, 148), "V",
     "Gonz\u00e1lez returns from exile after 2 years",
     "Welcomed by Machado in Caracas"),
]


def story_panel(draw, x, y, w, h, kicker, colour, glyph, headline, body):
    draw.rectangle([x, y, x + w, y + h], fill=PANEL, outline=PANEL_EDGE, width=2)
    draw.rectangle([x, y, x + w, y + 6], fill=colour)
    kick_font = load(SANS_BOLD, 19)
    draw.text((x + 98, y + 18), kicker, font=kick_font, fill=colour)
    head_font, lines = shrink_to_fit(draw, headline, w - 98 - 16, 27, 23)
    end_y = put_lines(draw, lines, x + 98, y + 46, head_font, INK, head_font.size + 8)
    # Body must stay on one line inside the panel: shrink it before it wraps.
    for size in range(21, 17, -1):
        body_font = load(SANS, size)
        body_lines = wrap_text(draw, body, body_font, w - 98 - 16)
        if len(body_lines) <= 1:
            break
    put_lines(draw, body_lines, x + 98, end_y + 4, body_font, MUTED, 26)
    glyph_font = load(SANS_BOLD, 34)
    disc(draw, x + 52, y + h // 2 + 4, 33, colour, glyph, glyph_font)


def bottom_strip(draw, y, h):
    # Two navy strips: Riyadh/Houthi and the Australian heatwave.
    strips = [
        ("RIYADH", "Houthi debris hits Riyadh",
         "First strike on capital since 2015", "R"),
        ("AUSTRALIA", "Heatwave: 44.9\u00b0C at Morawa",
         "Fire emergency south of Perth", "A"),
    ]
    w, gap = 474, 18
    glyph_font = load(SANS_BOLD, 32)
    for i, (kicker, head, body, glyph) in enumerate(strips):
        x = 28 + i * (w + gap)
        draw.rectangle([x, y, x + w, y + h], fill=NAVY, outline=NAVY, width=2)
        kick_font = load(SANS_BOLD, 19)
        draw.text((x + 88, y + 10), kicker, font=kick_font, fill=GOLD)
        head_font, head_lines = shrink_to_fit(draw, head, w - 88 - 14, 24, 20, 1)
        put_lines(draw, head_lines, x + 88, y + 36, head_font, (255, 255, 255),
                  head_font.size + 6)
        body_font = load(SANS, 21)
        draw.text((x + 88, y + 66), body, font=body_font, fill=(198, 208, 228))
        disc(draw, x + 48, y + h // 2, 30, GOLD, glyph, glyph_font, glyph_fill=NAVY)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    masthead(draw)
    lead_story(draw)
    gx, gy = 28, 352
    cw, ch, gap = 474, 164, 14
    for i, story in enumerate(GRID):
        story_panel(draw, gx + (i % 2) * (cw + gap),
                    gy + (i // 2) * (ch + gap), cw, ch, *story)
    bottom_strip(draw, 884, 94)
    footer = load(SANS, 19)
    text = "All events reported on Friday 4 December 2026  \u2022  Sources: wire reports"
    width = draw.textlength(text, font=footer)
    draw.text(((W - width) / 2, 990), text, font=footer, fill=MUTED)
    return img


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    image = build()
    image.save(out, format="PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes, "
          f"{image.size[0]}x{image.size[1]})")


if __name__ == "__main__":
    main()
