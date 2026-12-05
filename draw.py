#!/usr/bin/env python3
"""Build-time renderer: draws the 6 December 2026 front page as entry.png.

Run once locally:  python3 draw.py
The runtime entrypoint (main.py) only copies the finished entry.png;
no drawing, no fonts and no network are needed at run time.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (248, 243, 230)
INK = (26, 24, 20)
RED = (178, 34, 34)
RULE = (26, 24, 20)
MUTED = (96, 90, 78)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_text_block(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def scene_jet(draw, x, y, w, h):
    # Dusk sky over the Strait of Hormuz, jet silhouette above the sea.
    for i in range(h):
        t = i / max(1, h - 1)
        r = int(246 - 90 * t)
        g = int(178 - 60 * t)
        b = int(120 + 40 * t)
        draw.line([(x, y + i), (x + w, y + i)], fill=(r, g, b))
    draw.ellipse([x + w - 78, y + 22, x + w - 18, y + 82], fill=(255, 214, 130))
    draw.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=(38, 78, 110))
    for k in range(3):
        yy = y + int(h * 0.72) + k * 12
        draw.arc([x + 10 + k * 40, yy, x + 90 + k * 40, yy + 14], 200, 340,
                 fill=(200, 220, 235), width=2)
    # jet silhouette
    cx, cy = x + w // 2 - 30, y + int(h * 0.34)
    jet = [(cx - 70, cy), (cx - 10, cy - 8), (cx + 55, cy - 4), (cx + 78, cy),
           (cx + 55, cy + 4), (cx - 10, cy + 8), (cx - 30, cy + 16),
           (cx - 45, cy + 4)]
    draw.polygon(jet, fill=(30, 30, 34))
    draw.polygon([(cx - 10, cy - 8), (cx + 8, cy - 26), (cx + 22, cy - 8)],
                 fill=(30, 30, 34))
    draw.polygon([(cx - 55, cy - 2), (cx - 40, cy - 18), (cx - 28, cy - 2)],
                 fill=(30, 30, 34))
    draw.text((x + 12, y + h - 26), "STRAIT OF HORMUZ",
              font=font(SANS_B, 13), fill=(255, 255, 255))


def scene_court(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 205, 184))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(120, 110, 96))
    draw.rectangle([x + 14, y + 18, x + w - 14, y + 30], fill=(90, 82, 70))
    for k in range(4):
        cx = x + 24 + k * ((w - 48) // 3)
        draw.rectangle([cx, y + 30, cx + 10, y + h - 26], fill=(240, 235, 220))
    draw.polygon([(x + 8, y + 18), (x + w // 2, y + 2), (x + w - 8, y + 18)],
                 fill=(90, 82, 70))


def scene_mine(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(232, 214, 178))
    draw.ellipse([x + w - 34, y + 10, x + w - 6, y + 38], fill=(255, 200, 90))
    draw.polygon([(x, y + h), (x + w * 0.32, y + h * 0.30),
                  (x + w * 0.62, y + h)], fill=(150, 118, 82))
    draw.polygon([(x + w * 0.42, y + h), (x + w * 0.72, y + h * 0.42),
                  (x + w, y + h)], fill=(120, 92, 62))
    draw.rectangle([x, y + h - 18, x + w, y + h], fill=(96, 74, 52))


def scene_city(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(36, 48, 74))
    for k in range(5):
        bx = x + 6 + k * 22
        bh = 40 + (k % 3) * 16
        draw.rectangle([bx, y + h - 20 - bh, bx + 16, y + h - 20],
                       fill=(90, 104, 140))
        for wy in range(3):
            draw.rectangle([bx + 3, y + h - 16 - bh + wy * 12, bx + 7,
                            y + h - 12 - bh + wy * 12], fill=(255, 214, 120))
    draw.line([(x + 8, y + 16), (x + w - 30, y + h - 44)], fill=(255, 120, 60),
              width=3)
    draw.ellipse([x + w - 34, y + h - 50, x + w - 26, y + h - 42],
                 fill=(255, 120, 60))
    draw.rectangle([x, y + h - 20, x + w, y + h], fill=(20, 28, 46))


def scene_street(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 118, 112))
    draw.rectangle([x + 8, y + 26, x + 52, y + h - 34], fill=(168, 92, 70))
    draw.rectangle([x + 60, y + 44, x + w - 8, y + h - 34], fill=(120, 130, 150))
    for k in range(3):
        draw.rectangle([x + 66 + k * 16, y + 52, x + 76 + k * 16, y + 64],
                       fill=(255, 230, 150))
    draw.ellipse([x + w - 30, y + 8, x + w - 8, y + 30], fill=(255, 205, 90))


def scene_rain(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(148, 168, 182))
    for k in range(6):
        rx = x + 8 + k * 18
        draw.line([(rx, y + 8), (rx - 6, y + 40)], fill=(230, 238, 244),
                  width=2)
    draw.polygon([(x + 12, y + h - 30), (x + 46, y + h - 62),
                  (x + 80, y + h - 30)], fill=(120, 96, 70))
    draw.polygon([(x + w - 82, y + h - 30), (x + w - 48, y + h - 58),
                  (x + w - 14, y + h - 30)], fill=(96, 78, 58))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(110, 96, 78))


def scene_market(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(240, 226, 200))
    draw.ellipse([x + w // 2 - 26, y + 12, x + w // 2 + 26, y + 64],
                 fill=(200, 52, 52))
    draw.rectangle([x + 8, y + h - 46, x + w - 8, y + h - 38],
                   fill=(70, 90, 120))
    for k in range(4):
        bx = x + 10 + k * 26
        draw.rectangle([bx, y + h - 38, bx + 18, y + h - 14],
                       fill=(90, 110, 140))
    draw.rectangle([x, y + h - 14, x + w, y + h], fill=(60, 70, 90))


SCENES = {
    "jet": scene_jet, "court": scene_court, "mine": scene_mine,
    "city": scene_city, "street": scene_street, "rain": scene_rain,
    "market": scene_market,
}

LEAD = {
    "kicker": "LEAD STORY  —  MIDDLE EAST",
    "headline": "F-16 GOES DOWN OVER HORMUZ; PILOT RESCUED BY DRONE BOAT",
    "body": ("A US F-16 fighter went down near the Strait of Hormuz on Friday "
             "and its pilot was rescued by an unmanned drone boat, US officials "
             "said. President Donald Trump said the pilot was in \u201cgreat "
             "shape\u201d. The cause is under investigation."),
    "source": "The Wall Street Journal",
    "scene": "jet",
}

SMALL = [
    {"kicker": "UNITED STATES", "scene": "court",
     "headline": "Fort Hood gunman executed by firing squad",
     "body": ("Nidal Hasan was executed on Saturday at Fort Hood, where "
              "he killed 13 people in 2009."),
     "source": "Associated Press"},
    {"kicker": "PAKISTAN", "scene": "mine",
     "headline": "Gunmen attack Pakistan mine camp; eight killed",
     "body": ("Militants seized hostages at a mine in Balochistan; eight "
              "were killed and 14 wounded."),
     "source": "South China Morning Post"},
    {"kicker": "MIDDLE EAST", "scene": "city",
     "headline": "Saudi coalition downs missile aimed at Riyadh",
     "body": ("Air defences shot down a Houthi missile headed for Riyadh "
              "on Saturday, the coalition said."),
     "source": "Agence France-Presse"},
    {"kicker": "UNITED STATES", "scene": "street",
     "headline": "ICE agent shoots man in San Antonio",
     "body": ("A man was left in critical condition after an officer shot "
              "him on Friday in San Antonio."),
     "source": "Associated Press"},
    {"kicker": "GAZA", "scene": "rain",
     "headline": "Gaza flooding raises health risks in tents",
     "body": ("Heavy rain flooded camps across Gaza, raising health risks "
              "for families in tents."),
     "source": "Associated Press"},
    {"kicker": "ECONOMY", "scene": "market",
     "headline": "Japan eyes up to $18.8bn a year in household support",
     "body": ("Tokyo is weighing measures worth up to $18.8 billion a year "
              "to ease the cost of living."),
     "source": "Reuters"},
]

DATE = "6 December 2026"


def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=2)

    # ---- Masthead ----
    d.text((512, 26), "THE SUNDAY GLOBE", font=font(SERIF_B, 62),
           fill=INK, anchor="ma")
    d.line([(28, 104), (996, 104)], fill=RULE, width=2)
    d.text((28, 112), "WORLD NEWS IN ONE PAGE", font=font(SANS_B, 14),
           fill=RED)
    d.text((996, 112), "SUNDAY 6 DECEMBER 2026", font=font(SANS_B, 14),
           fill=INK, anchor="ra")
    d.line([(28, 136), (996, 136)], fill=RULE, width=1)

    # ---- Lead story ----
    lx, ly, lw, lh = 28, 148, 968, 408
    d.rectangle([lx, ly, lx + lw, ly + lh], outline=INK, width=2)
    d.text((lx + 18, ly + 14), LEAD["kicker"], font=font(SANS_B, 15),
           fill=RED)
    head_f = font(SERIF_B, 40)
    lines = wrap(d, LEAD["headline"], head_f, 540)
    y = ly + 42
    y = draw_text_block(d, lx + 18, y, lines, head_f, INK, 46)
    body_f = font(SANS, 18)
    blines = wrap(d, LEAD["body"], body_f, 540)
    y = draw_text_block(d, lx + 18, y + 12, blines, body_f, INK, 25)
    d.text((lx + 18, ly + lh - 34),
           "Source: %s  —  %s" % (LEAD["source"], DATE),
           font=font(SANS_B, 15), fill=MUTED)
    # lead illustration, right side
    ix, iy, iw, ih = lx + 584, ly + 12, lw - 596, lh - 24
    SCENES[LEAD["scene"]](d, ix, iy, iw, ih)
    d.rectangle([ix, iy, ix + iw, iy + ih], outline=INK, width=1)

    # ---- Small stories: 2 columns x 3 rows ----
    gx, gy = 28, 572
    cw, ch, gap = 479, 132, 10
    for i, s in enumerate(SMALL):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], outline=INK, width=1)
        # thumbnail scene
        tx, ty, tw, th = cx + 8, cy + 8, 100, ch - 16
        SCENES[s["scene"]](d, tx, ty, tw, th)
        d.rectangle([tx, ty, tx + tw, ty + th], outline=INK, width=1)
        tx0 = cx + 118
        d.text((tx0, cy + 7), s["kicker"], font=font(SANS_B, 12), fill=RED)
        hf = font(SERIF_B, 18)
        hl = wrap(d, s["headline"], hf, cw - 128)
        y = draw_text_block(d, tx0, cy + 24, hl[:2], hf, INK, 22)
        bf = font(SANS, 13)
        bl = wrap(d, s["body"], bf, cw - 128)
        y = draw_text_block(d, tx0, y + 3, bl[:2], bf, (58, 54, 46), 17)
        d.text((tx0, cy + ch - 19),
               "Source: %s  —  6 Dec 2026" % s["source"],
               font=font(SANS_B, 12), fill=MUTED)

    # ---- Footer ----
    d.line([(28, 994), (996, 994)], fill=RULE, width=1)
    d.text((512, 998), "All stories reported on Sunday 6 December 2026  •  "
           "Sources: AP, AFP, Reuters, SCMP, WSJ",
           font=font(SANS, 10), fill=MUTED, anchor="ma")

    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, img.size, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
