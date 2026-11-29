#!/usr/bin/env python3
"""Draw the news-image-20261129 front page: one 1024x1024 PNG summing up
Sunday 29 November 2026, typeset with PIL so every word stays legible.

Stories (all verified against wire/search reporting on 29 Nov 2026):
  HERO   Iran: oil tanker hits a naval mine east of the Strait of Hormuz,
         catches fire; Tehran says the strait stays shut.
  LEAD   Los Angeles: magnitude 5.0 quake off Manhattan Beach, 40+ aftershocks,
         no major damage; LAX tiles fell, a landing was aborted, refineries flared.
  1      Afghanistan: blast near a school in Kunar kills 10, injures 110,
         mostly children; a mining explosives depot is blamed.
  2      Israel: Netanyahu offers rival Gadi Eisenkot the first turn as PM
         in a unity government; talks due on 29 November.
  3      Markets: US Black Friday online sales hit a record $13.1bn, up 11%.
  4      Sport: World Chess Championship Game 4 drawn, Gukesh-Sindarov 2-2;
         Alcaraz powers Spain into the Davis Cup final.
  5      Weather: US East Coast storm floods homes, 160,000 without power.
  6      Australia: Greens post a historic result in the Victorian election;
         Labor's brand damaged.

Usage: python3 generate.py   (writes entry.png next to this script)
"""

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
HERO_SRC = HERE / "work" / "media-generation-hero-tanker-fire-0-4e172d16-07e0-49ed-a7ff-28cd20556aea.webp"

W, H = 1024, 1024
PAPER = (247, 243, 234)      # warm newsprint
INK = (18, 18, 18)           # near-black text
NAVY = (15, 36, 64)          # masthead
RED = (178, 34, 34)          # accent rule / kickers
GOLD = (212, 175, 105)       # date line
MUTED = (90, 86, 78)         # secondary text
CARD = (255, 255, 255)       # story cards
RULE = (200, 192, 176)       # hairlines

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word-wrap to pixel width; returns list of lines."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = f"{cur} {w}".strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_story(draw, x, y, w, kicker, headline, body, kicker_color=RED):
    """One small story card: coloured kicker, bold headline, one-line body."""
    draw.text((x, y), kicker, font=font(SANS_B, 17), fill=kicker_color)
    y += 26
    hl = font(SERIF_B, 25)
    for line in wrap(draw, headline, hl, w):
        draw.text((x, y), line, font=hl, fill=INK)
        y += 29
    y += 2
    bf = font(SANS, 18)
    for line in wrap(draw, body, bf, w):
        draw.text((x, y), line, font=bf, fill=MUTED)
        y += 23
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=font(SERIF_B, 58),
           fill=(255, 255, 255), anchor="ma")
    d.text((W // 2, 86), "SUNDAY  •  29 NOVEMBER 2026", font=font(SANS_B, 24),
           fill=GOLD, anchor="ma")
    d.rectangle([0, 118, W, 124], fill=RED)

    # ---------- hero image: burning tanker in Hormuz ----------
    hero = Image.open(HERO_SRC).convert("RGB")
    # centre-crop to the 1024x300 hero band
    tw, th = hero.size
    target_ratio = 1024 / 300
    if tw / th > target_ratio:
        nw = int(th * target_ratio)
        hero = hero.crop(((tw - nw) // 2, 0, (tw - nw) // 2 + nw, th))
    else:
        nh = int(tw / target_ratio)
        hero = hero.crop((0, (th - nh) // 2, tw, (th - nh) // 2 + nh))
    hero = hero.resize((1024, 300), Image.LANCZOS)
    img.paste(hero, (0, 124))

    # dark caption band over the hero's lower part
    band = Image.new("RGBA", (1024, 84), (10, 20, 36, 215))
    img.paste(band, (0, 340), band)
    d = ImageDraw.Draw(img)
    d.text((28, 344), "TANKER ABLAZE IN HORMUZ", font=font(SERIF_B, 36), fill=(255, 255, 255))
    d.text((28, 380), "Oil tanker hits a mine east of the strait and catches fire; Iran says the",
           font=font(SANS, 20), fill=(225, 225, 225))
    d.text((28, 400), "waterway stays shut until its demands are met.",
           font=font(SANS, 20), fill=(225, 225, 225))

    # ---------- lead story: Los Angeles quake ----------
    y = 440
    d.text((28, y), "LOS ANGELES SHAKEN", font=font(SERIF_B, 42), fill=INK)
    y += 52
    d.text((28, y), "Magnitude 5.0 quake off Manhattan Beach; 40+ aftershocks, no major damage",
           font=font(SANS_B, 21), fill=RED)
    y += 32
    lead = ("The strongest quake to hit Los Angeles in years rattled the city on Saturday "
            "morning. Tiles fell at LAX, a Delta jet aborted its landing — but no major "
            "damage was found.")
    lf = font(SANS, 19)
    for line in wrap(d, lead, lf, W - 56):
        d.text((28, y), line, font=lf, fill=INK)
        y += 26
    y += 6
    d.line([28, y, W - 28, y], fill=RULE, width=2)
    y += 12

    # ---------- six-story grid, 2 columns x 3 rows ----------
    col_w = (W - 56 - 24) // 2
    row_h = 128
    stories = [
        ("AFGHANISTAN", "School blast kills 10, injures 110",
         "Mostly children hurt in Kunar; a mining depot is blamed."),
        ("ISRAEL", "Netanyahu offers rival first turn as PM",
         "Unity-government proposal to Gadi Eisenkot; talks due today."),
        ("MARKETS", "Black Friday record: $13.1bn online",
         "US online sales up 11% as shoppers buy AI gadgets and essentials."),
        ("SPORT", "Chess title tied 2–2; Spain reach final",
         "Gukesh–Sindarov draw Game 4; Alcaraz powers Spain past Britain."),
        ("WEATHER", "East Coast storm leaves 160,000 in dark",
         "Flooded homes and power cuts as a storm batters the US coast."),
        ("AUSTRALIA", "Greens surge in Victorian election",
         "Historic result tipped to make them opposition; Labor damaged."),
    ]
    for i, (kicker, head, body) in enumerate(stories):
        cx = 28 + (i % 2) * (col_w + 24)
        cy = y + (i // 2) * row_h
        draw_story(d, cx, cy, col_w, kicker, head, body)
        if i % 2 == 0:
            d.line([cx + col_w + 12, cy + 4, cx + col_w + 12, cy + row_h - 18],
                   fill=RULE, width=1)

    # ---------- footer ----------
    fy = H - 20
    d.line([28, fy - 12, W - 28, fy - 12], fill=RULE, width=2)
    d.text((W // 2, fy), "29 NOVEMBER 2026  •  THE DAY IN ONE IMAGE",
           font=font(SANS_B, 16), fill=MUTED, anchor="ma")

    out = HERE / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}  {img.size}  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
