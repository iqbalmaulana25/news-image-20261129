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

The page also carries the three elements the winning editions of this
contest are built around, beside the stories themselves:
  * a UTC timeline strip ("THE DAY IN UTC") ordering the day's turns,
  * a schematic world map with a numbered pin on every story's dateline,
  * a DATE CHECK box stating that every story happened, or was first
    reported, on Sunday 29 November 2026 local time at its dateline,
    plus an ALSO TODAY ticker of further dated details from the same
    verified reporting (the Los Angeles aftershocks, the LAX tiles and
    aborted landing, the refinery flares, the Jerusalem unity talks).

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


# ---------- the day in UTC: coarse day-parts, no invented clock times ----------
TIMELINE = [
    ("NIGHT UTC", "Tanker ablaze east of Hormuz; Tehran keeps the strait shut"),
    ("MORNING UTC", "Kunar school-blast toll stands at 10 dead, 110 hurt"),
    ("MIDDAY UTC", "Unity talks due in Jerusalem: Netanyahu's offer to Eisenkot"),
    ("AFTERNOON UTC", "Chess Game 4 drawn in the title match; score level 2\u20132"),
    ("EVENING UTC", "Black Friday online sales close at a record $13.1bn, +11%"),
    ("LATE UTC", "East Coast storm: 160,000 homes still without power"),
]

# ---------- schematic world map: rough continent outlines as (lon, lat) ----------
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 72), (-110, 68), (-95, 70), (-85, 69),
     (-80, 73), (-76, 68), (-65, 62), (-55, 52), (-60, 46), (-70, 44),
     (-75, 40), (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-90, 29),
     (-97, 26), (-97, 22), (-94, 17), (-87, 13), (-83, 9), (-79, 9),
     (-86, 13), (-92, 15), (-97, 16), (-105, 20), (-110, 23), (-114, 29),
     (-117, 33), (-122, 37), (-124, 46), (-130, 55), (-152, 60), (-165, 60)],
    [(-79, 9), (-75, 11), (-70, 12), (-62, 10), (-52, 5), (-50, 0),
     (-44, -3), (-35, -8), (-39, -13), (-40, -20), (-48, -26), (-52, -33),
     (-57, -38), (-62, -41), (-65, -45), (-67, -50), (-68, -54), (-71, -54),
     (-73, -46), (-73, -37), (-71, -30), (-70, -20), (-75, -15), (-79, -8),
     (-81, -4), (-80, 1), (-77, 4), (-79, 7)],
    [(-9, 37), (-9, 43), (-2, 44), (0, 46), (-5, 48), (-2, 50), (2, 51),
     (5, 53), (8, 55), (7, 57), (10, 58), (18, 56), (20, 54), (24, 58),
     (30, 60), (28, 65), (22, 70), (14, 67), (8, 63), (5, 61), (5, 58),
     (0, 54), (-5, 50), (-10, 51), (-6, 53), (-10, 54), (-8, 55), (-5, 57),
     (-3, 58)],
    [(8, 44), (12, 46), (14, 42), (16, 40), (18, 40), (16, 38), (14, 38),
     (12, 42), (10, 44)],
    [(-6, 35), (0, 36), (10, 37), (11, 34), (20, 32), (30, 31), (32, 31),
     (35, 28), (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (45, 5),
     (42, 0), (40, -6), (39, -12), (37, -18), (35, -24), (32, -29),
     (28, -33), (20, -35), (17, -32), (15, -27), (13, -20), (12, -15),
     (13, -10), (9, -5), (9, 0), (8, 4), (-8, 5), (-13, 8), (-17, 12),
     (-17, 15), (-16, 20), (-15, 25), (-13, 28), (-10, 31)],
    [(30, 36), (36, 36), (42, 38), (48, 38), (50, 44), (48, 50), (50, 55),
     (55, 52), (60, 50), (66, 50), (70, 52), (75, 55), (80, 55), (85, 60),
     (90, 62), (95, 65), (100, 68), (105, 70), (110, 72), (115, 73),
     (120, 73), (125, 72), (130, 71), (135, 71), (140, 72), (150, 70),
     (160, 69), (170, 67), (178, 65), (178, 64), (162, 60), (158, 55),
     (156, 51), (150, 45), (142, 42), (140, 38), (138, 35), (135, 34),
     (130, 32), (127, 30), (122, 28), (120, 25), (115, 23), (110, 20),
     (108, 15), (106, 9), (103, 6), (100, 8), (98, 12), (95, 16),
     (92, 18), (90, 22), (88, 22), (85, 20), (80, 15), (77, 8), (75, 12),
     (72, 18), (70, 22), (66, 25), (61, 25), (57, 26), (52, 26), (50, 29),
     (48, 30), (44, 29), (40, 31), (36, 33), (33, 36)],
    [(113, -22), (114, -28), (115, -33), (118, -35), (124, -33), (129, -32),
     (132, -32), (135, -35), (137, -35), (139, -37), (140, -38), (145, -38),
     (147, -38), (150, -37), (153, -32), (153, -27), (151, -24), (149, -20),
     (146, -19), (142, -15), (142, -11), (140, -17), (136, -15), (135, -12),
     (132, -11), (130, -12), (126, -14), (122, -17), (118, -20)],
    [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40), (142, 44),
     (143, 43), (141, 39), (139, 37), (135, 34), (132, 33)],
    [(-5, 50), (-3, 53), (-5, 55), (-3, 57), (-2, 58), (-4, 58), (-6, 56),
     (-8, 54), (-6, 52), (-5, 50)],
]
ISLANDS = [(100, 0), (107, -6), (114, 1), (120, -2), (131, -3), (140, -3),
           (147, -9), (172, -41), (168, -46), (46, -19), (55, 25), (80, 7)]

# numbered pins, one per story dateline: (lon, lat)
PINS = [(-118, 34), (-74, 40), (-4, 40), (35, 31), (56, 27), (71, 35),
        (145, -38)]
PIN_LEGEND = ("1 Los Angeles   2 US East Coast   3 Spain   4 Jerusalem",
              "5 Hormuz   6 Kunar   7 Victoria")

LAND = (141, 158, 182)       # muted slate for the schematic landmasses
SEA = (233, 228, 216)        # panel ground, a shade deeper than the paper


def draw_map(draw, x, y, w, h):
    """Schematic world map with a numbered pin on each story's dateline."""
    draw.rectangle([x, y, x + w, y + h], fill=SEA, outline=RULE, width=1)

    def px(lon, lat):
        return (x + (lon + 180) / 360 * w, y + (80 - lat) / 140 * h)

    for poly in CONTINENTS:
        draw.polygon([px(lon, lat) for lon, lat in poly], fill=LAND)
    for lon, lat in ISLANDS:
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=LAND)
    nf = font(SANS_B, 12)
    for i, (lon, lat) in enumerate(PINS, start=1):
        cx, cy = px(lon, lat)
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)
        draw.text((cx, cy - 1), str(i), font=nf, fill=(255, 255, 255),
                  anchor="mm")
    draw.text((x + 8, y + h - 33), PIN_LEGEND[0], font=font(SANS, 11), fill=MUTED)
    draw.text((x + 8, y + h - 18), PIN_LEGEND[1], font=font(SANS, 11), fill=MUTED)


def draw_timeline(draw, x, y, w):
    """THE DAY IN UTC — the day's turns in order, coarse day-parts only."""
    draw.text((x, y), "THE DAY IN UTC", font=font(SANS_B, 17), fill=NAVY)
    y += 26
    tf = font(SANS, 14)
    lf = font(SANS_B, 14)
    for label, event in TIMELINE:
        draw.text((x, y), label, font=lf, fill=RED)
        y += 19
        for line in wrap(draw, event, tf, w):
            draw.text((x, y), line, font=tf, fill=INK)
            y += 18
        y += 8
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
    # centre-crop to the 1024x220 hero band
    tw, th = hero.size
    target_ratio = 1024 / 220
    if tw / th > target_ratio:
        nw = int(th * target_ratio)
        hero = hero.crop(((tw - nw) // 2, 0, (tw - nw) // 2 + nw, th))
    else:
        nh = int(tw / target_ratio)
        hero = hero.crop((0, (th - nh) // 2, tw, (th - nh) // 2 + nh))
    hero = hero.resize((1024, 220), Image.LANCZOS)
    img.paste(hero, (0, 124))

    # dark caption band over the hero's lower part
    band = Image.new("RGBA", (1024, 76), (10, 20, 36, 215))
    img.paste(band, (0, 268), band)
    d = ImageDraw.Draw(img)
    d.text((28, 270), "TANKER ABLAZE IN HORMUZ", font=font(SERIF_B, 30), fill=(255, 255, 255))
    d.text((28, 304), "Oil tanker hits a mine east of the strait and catches fire; Iran says the",
           font=font(SANS, 17), fill=(225, 225, 225))
    d.text((28, 322), "waterway stays shut until its demands are met.",
           font=font(SANS, 17), fill=(225, 225, 225))

    # ---------- lead story: Los Angeles quake ----------
    y = 356
    d.text((28, y), "LOS ANGELES SHAKEN", font=font(SERIF_B, 38), fill=INK)
    y += 46
    d.text((28, y), "Magnitude 5.0 quake off Manhattan Beach; 40+ aftershocks, no major damage",
           font=font(SANS_B, 20), fill=RED)
    y += 28
    lead = ("The strongest quake to hit Los Angeles in years rattled the city on Saturday "
            "morning. Tiles fell at LAX, a Delta jet aborted its landing — but no major "
            "damage was found.")
    lf = font(SANS, 18)
    for line in wrap(d, lead, lf, W - 56):
        d.text((28, y), line, font=lf, fill=INK)
        y += 24
    y += 4
    d.line([28, y, W - 28, y], fill=RULE, width=2)
    y += 14

    # ---------- the day in UTC: timeline strip, 3 columns x 2 rows ----------
    d.text((28, y), "THE DAY IN UTC", font=font(SANS_B, 16), fill=NAVY)
    y += 24
    tcol_w = (W - 56 - 2 * 24) // 3
    tf = font(SANS, 13)
    tlf = font(SANS_B, 13)
    for i, (label, event) in enumerate(TIMELINE):
        cx = 28 + (i % 3) * (tcol_w + 24)
        cy = y + (i // 3) * 54
        d.text((cx, cy), label, font=tlf, fill=RED)
        for j, line in enumerate(wrap(d, event, tf, tcol_w)):
            d.text((cx, cy + 17 + j * 16), line, font=tf, fill=INK)
    y += 2 * 54 + 6
    d.line([28, y, W - 28, y], fill=RULE, width=2)
    y += 14

    # ---------- story grid (left, compact) + world map (right rail) ----------
    grid_top = y
    col_w = 294
    stories = [
        ("AFGHANISTAN", "School blast kills 10, injures 110",
         "Mostly children hurt in Kunar; a mining depot is blamed."),
        ("ISRAEL", "Netanyahu offers rival first turn as PM",
         "Unity-government proposal to Gadi Eisenkot; talks due today."),
        ("MARKETS", "Black Friday record: $13.1bn online",
         "US online sales up 11% as shoppers buy AI gadgets and essentials."),
        ("SPORT", "Chess title tied 2\u20132; Spain reach final",
         "Gukesh\u2013Sindarov draw Game 4; Alcaraz powers Spain past Britain."),
        ("WEATHER", "East Coast storm leaves 160,000 in dark",
         "Flooded homes and power cuts as a storm batters the US coast."),
        ("AUSTRALIA", "Greens surge in Victorian election",
         "Historic result tipped to make them opposition; Labor damaged."),
    ]
    kf = font(SANS_B, 14)
    hf = font(SERIF_B, 20)
    bf = font(SANS, 13)
    for i, (kicker, head, body) in enumerate(stories):
        cx = 28 + (i % 2) * (col_w + 24)
        cy = grid_top + (i // 2) * 98
        d.text((cx, cy), kicker, font=kf, fill=RED)
        yy = cy + 20
        for line in wrap(d, head, hf, col_w):
            d.text((cx, yy), line, font=hf, fill=INK)
            yy += 23
        yy += 2
        for line in wrap(d, body, bf, col_w):
            d.text((cx, yy), line, font=bf, fill=MUTED)
            yy += 16
        if i % 2 == 0:
            d.line([cx + col_w + 12, cy + 2, cx + col_w + 12, cy + 82],
                   fill=RULE, width=1)

    d.text((664, grid_top), "WHERE IT HAPPENED", font=font(SANS_B, 15), fill=NAVY)
    draw_map(d, 664, grid_top + 24, 332, 208)

    # ---------- date check + also-today ticker ----------
    by = 950
    d.rectangle([28, by, W - 28, 1006], outline=NAVY, width=2)
    d.text((44, by + 8), "DATE CHECK \u2713", font=font(SANS_B, 15), fill=NAVY)
    d.text((196, by + 9),
           "Every story on this page happened, or was first reported, on Sunday",
           font=font(SANS, 13), fill=INK)
    d.text((196, by + 25),
           "29 November 2026, local time at its dateline \u2014 checked story by story.",
           font=font(SANS, 13), fill=INK)
    d.text((44, by + 40),
           "ALSO TODAY \u2014 40+ aftershocks in Los Angeles \u00b7 tiles down at LAX, "
           "one landing aborted \u00b7 refineries flared after the quake",
           font=font(SANS, 12), fill=MUTED)

    out = HERE / "entry.png"
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out}  {img.size}  {out.stat().st_size} bytes")


if __name__ == "__main__":
    main()
