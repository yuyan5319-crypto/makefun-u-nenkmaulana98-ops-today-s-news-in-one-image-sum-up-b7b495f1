#!/usr/bin/env python3
"""Draw the front page for Sunday 6 December 2026 and write entry.png.

Every story below was verified against a real news report dated
6 December 2026 (The Manila Times world pages, carrying AP / AFP /
Reuters wire copy). The program runs with no network: all text is
embedded here. Run:  python3 draw.py  ->  writes entry.png (1024x1024).
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (163, 18, 27)
NAVY = (31, 58, 95)
GREY = (90, 86, 78)
RULE = (180, 172, 152)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.28)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- scenes
def scene_mine(d, x, y, w, h):
    """Desert mountains, mine headframe, helicopter over Reko Diq."""
    d.rectangle([x, y, x + w, y + h], fill=(233, 214, 178))
    d.ellipse([x + w - 78, y + 14, x + w - 26, y + 66], fill=(240, 178, 90))
    d.polygon([(x, y + h), (x + w * 0.32, y + h * 0.30),
               (x + w * 0.55, y + h), ], fill=(168, 128, 84))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.18),
               (x + w, y + h)], fill=(140, 102, 66))
    d.rectangle([x, y + h - 46, x + w, y + h], fill=(122, 92, 62))
    # mine headframe
    bx, by = x + 52, y + h - 46
    d.line([bx, by, bx + 26, by - 118], fill=INK, width=5)
    d.line([bx + 84, by, bx + 58, by - 118], fill=INK, width=5)
    d.line([bx + 10, by - 60, bx + 74, by - 60], fill=INK, width=4)
    d.line([bx, by, bx + 84, by - 118], fill=INK, width=3)
    d.line([bx + 84, by, bx, by - 118], fill=INK, width=3)
    d.rectangle([bx + 18, by - 132, bx + 66, by - 112], fill=INK)
    d.line([bx + 42, by - 112, bx + 42, by - 60], fill=INK, width=3)
    # helicopter
    hx, hy = x + w - 210, y + 52
    d.line([hx - 46, hy, hx + 110, hy], fill=INK, width=4)
    d.ellipse([hx, hy + 8, hx + 74, hy + 34], fill=(58, 58, 58))
    d.rectangle([hx + 70, hy + 14, hx + 108, hy + 22], fill=(58, 58, 58))
    d.line([hx + 26, hy + 34, hx + 20, hy + 52], fill=INK, width=4)
    d.line([hx + 48, hy + 34, hx + 54, hy + 52], fill=INK, width=4)
    # tents / camp
    for i, tx in enumerate([x + 300, x + 380, x + 452]):
        d.polygon([(tx, y + h - 46), (tx + 26, y + h - 78),
                   (tx + 52, y + h - 46)], fill=(210, 190, 150) if i % 2 else (196, 172, 128))


def scene_tunnel(d, x, y, w, h):
    """Tunnel mouth, flames and smoke."""
    d.rectangle([x, y, x + w, y + h], fill=(52, 52, 58))
    d.rectangle([x, y, x + w, y + 26], fill=(70, 70, 78))
    # tunnel arch
    d.pieslice([x + w * 0.18, y + 8, x + w * 0.82, y + h + 40],
               180, 360, fill=(12, 12, 14))
    # flames
    for cx, cy, s, col in [(0.40, 0.72, 56, (240, 120, 20)),
                           (0.54, 0.78, 68, (250, 90, 10)),
                           (0.64, 0.68, 46, (250, 170, 40))]:
        px, py = x + w * cx, y + h * cy
        d.polygon([(px - s * 0.5, py), (px, py - s),
                   (px + s * 0.5, py), (px + s * 0.22, py - s * 0.45),
                   (px, py - s * 0.2), (px - s * 0.22, py - s * 0.45)],
                  fill=col)
    # smoke
    for cx, cy, r in [(0.30, 0.30, 16), (0.45, 0.20, 22), (0.62, 0.28, 18)]:
        d.ellipse([x + w * cx - r, y + h * cy - r, x + w * cx + r,
                   y + h * cy + r], fill=(120, 120, 128))
    # road lines
    d.line([x + w * 0.5, y + h, x + w * 0.5, y + h - 26], fill=(220, 200, 60), width=4)


def scene_gaza(d, x, y, w, h):
    """Flooded tent camp in the rain."""
    d.rectangle([x, y, x + w, y + h], fill=(168, 178, 186))
    d.rectangle([x, y + h - 30, x + w, y + h], fill=(110, 138, 158))
    for i, tx in enumerate([x + 8, x + 92, x + 176, x + 262, x + 346]):
        col = (228, 220, 200) if i % 2 == 0 else (200, 196, 178)
        d.polygon([(tx, y + h - 30), (tx + 34, y + h - 78),
                   (tx + 68, y + h - 30)], fill=col)
        d.line([tx + 34, y + h - 78, tx + 34, y + h - 30], fill=(90, 80, 66), width=2)
    # rain
    for rx in range(x + 14, x + w - 6, 26):
        d.line([rx, y + 8, rx - 8, y + 34], fill=(240, 244, 248), width=2)
        d.line([rx + 12, y + 44, rx + 4, y + 70], fill=(240, 244, 248), width=2)
    # puddle ripples
    for cx in (0.25, 0.6, 0.85):
        px = x + w * cx
        d.ellipse([px - 22, y + h - 22, px + 22, y + h - 12],
                  outline=(235, 240, 245), width=2)


def scene_texas(d, x, y, w, h):
    """City skyline at dusk with a street."""
    d.rectangle([x, y, x + w, y + h], fill=(214, 158, 92))
    d.ellipse([x + w - 66, y + 10, x + w - 18, y + 58], fill=(244, 214, 150))
    heights = [0.62, 0.85, 0.55, 0.95, 0.7, 0.8]
    bw = w / len(heights)
    for i, hf in enumerate(heights):
        bx = x + i * bw + 4
        d.rectangle([bx, y + h * (1 - hf), bx + bw - 8, y + h - 26],
                    fill=(52, 52, 66) if i % 2 else (66, 66, 82))
        for wy in range(int(y + h * (1 - hf)) + 8, y + h - 34, 16):
            d.rectangle([bx + 6, wy, bx + 12, wy + 8], fill=(250, 210, 110))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(40, 40, 48))
    d.line([x, y + h - 13, x + w, y + h - 13], fill=(230, 200, 60), width=3)


def scene_japan(d, x, y, w, h):
    """Rising sun over rooftops, yen coin."""
    d.rectangle([x, y, x + w, y + h], fill=(196, 214, 228))
    for i in range(5):
        bx = x + i * (w / 5)
        d.polygon([(bx, y + h - 34), (bx + w / 10, y + h - 66),
                   (bx + w / 5, y + h - 34)], fill=(70, 78, 92))
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(52, 60, 74))
    d.ellipse([x + w * 0.5 - 26, y + 2, x + w * 0.5 + 26, y + 54],
              fill=(196, 40, 48))
    d.ellipse([x + 12, y + h - 66, x + 62, y + h - 16], fill=(240, 200, 80),
              outline=(180, 140, 40), width=3)
    d.text((x + 24, y + h - 58), "¥", font=font(SANS_B, 30), fill=(120, 84, 20))


def scene_hack(d, x, y, w, h):
    """Circuit traces and a padlock."""
    d.rectangle([x, y, x + w, y + h], fill=(24, 40, 58))
    for i in range(5):
        yy = y + 12 + i * 16
        d.line([x + 10, yy, x + w - 90, yy], fill=(60, 140, 160), width=2)
        d.ellipse([x + w - 90, yy - 3, x + w - 84, yy + 3], fill=(90, 200, 220))
    # padlock
    lx, ly = x + w - 78, y + h - 62
    d.arc([lx, ly - 22, lx + 44, ly + 10], 180, 360, fill=(220, 220, 220), width=5)
    d.rectangle([lx - 4, ly, lx + 48, ly + 42], fill=(200, 170, 60))
    d.ellipse([lx + 16, ly + 12, lx + 28, ly + 24], fill=(24, 40, 58))
    d.rectangle([lx + 20, ly + 22, lx + 24, ly + 34], fill=(24, 40, 58))


def scene_train(d, x, y, w, h):
    """Railway tracks and the front of a train."""
    d.rectangle([x, y, x + w, y + h], fill=(206, 196, 168))
    d.polygon([(x + w * 0.42, y + h), (x + w * 0.5, y + 6),
               (x + w * 0.58, y + h)], fill=(120, 112, 96))
    d.polygon([(x + w * 0.18, y + h), (x + w * 0.42, y + 6),
               (x + w * 0.30, y + h)], fill=(140, 132, 114))
    d.polygon([(x + w * 0.82, y + h), (x + w * 0.58, y + 6),
               (x + w * 0.70, y + h)], fill=(140, 132, 114))
    # train front
    tx, ty = x + w * 0.5 - 52, y + 10
    d.rounded_rectangle([tx, ty, tx + 104, ty + 58], radius=10,
                        fill=(178, 40, 44))
    d.rounded_rectangle([tx + 12, ty + 12, tx + 92, ty + 34], radius=6,
                        fill=(220, 230, 238))
    d.ellipse([tx + 20, ty + 44, tx + 34, ty + 56], fill=(250, 230, 140))
    d.ellipse([tx + 70, ty + 44, tx + 84, ty + 56], fill=(250, 230, 140))


# ---------------------------------------------------------------- page
def card(d, x, y, w, h, scene, kicker, headline, body, source):
    d.rectangle([x, y, x + w, y + h], outline=RULE, width=2)
    ih = 64
    scene(d, x + 2, y + 2, w - 4, ih)
    d.rectangle([x, y + ih + 2, x + w, y + ih + 2 + 3], fill=RED)
    tx = x + 10
    ty = y + ih + 10
    d.text((tx, ty), kicker, font=font(SANS_B, 13), fill=RED)
    ty += 19
    ty = draw_wrapped(d, tx, ty, headline, font(SERIF_B, 21), w - 20,
                      leading=25)
    ty += 3
    ty = draw_wrapped(d, tx, ty, body, font(SANS, 15), w - 20, leading=19)
    d.text((tx, y + h - 21), source, font=font(SANS, 12), fill=GREY)
    assert ty <= y + h - 24, f"card overflow: {kicker} text ends at {ty}, card ends {y + h}"


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # margin

    # ---- masthead
    d.text((M, 8), "THE WORLD IN ONE PAGE", font=font(SERIF_B, 52), fill=INK)
    d.line([M, 78, W - M, 78], fill=INK, width=3)
    d.line([M, 84, W - M, 84], fill=INK, width=1)
    d.text((M, 92), "SUNDAY 6 DECEMBER 2026", font=font(SANS_B, 20), fill=RED)
    right = "SEVEN STORIES  •  ALL SOURCED AND DATED"
    d.text((W - M - d.textlength(right, font=font(SANS_B, 15)), 96),
           right, font=font(SANS_B, 15), fill=GREY)
    d.line([M, 122, W - M, 122], fill=INK, width=2)

    # ---- lead story
    ly, lh = 134, 330
    d.rectangle([M, ly, W - M, ly + lh], outline=INK, width=3)
    ix, iy, iw, ih = M + 10, ly + 10, 500, lh - 20
    scene_mine(d, ix, iy, iw, ih)
    tx = M + 530
    tw = W - M - tx - 14
    ty = ly + 14
    d.text((tx, ty), "LEAD  •  BALOCHISTAN, PAKISTAN", font=font(SANS_B, 15),
           fill=RED)
    ty += 26
    ty = draw_wrapped(d, tx, ty, "Gunmen storm copper mine camp and seize 30 hostages",
                      font(SERIF_B, 33), tw, leading=38)
    ty += 8
    ty = draw_wrapped(
        d, tx, ty,
        "Militants attacked the Reko Diq copper-and-gold project, taking "
        "about 30 miners hostage, including two Australians. Security "
        "forces launched an operation to free them, and officials blamed "
        "the Balochistan Liberation Army for the assault.",
        font(SANS, 18), tw, leading=23)
    d.text((tx, ly + lh - 26), "Source: Associated Press — 6 December 2026",
           font=font(SANS_B, 14), fill=GREY)

    # ---- rows of three cards
    cw = (W - 2 * M - 2 * 14) // 3
    rows = [
        (476, 250, [
            (scene_tunnel, "CHINA",
             "26 killed in tunnel fire, the deadliest in years",
             "A truck caught fire in the Jikeng Tunnel in Fujian, trapping "
             "a bus behind it in smoke. The driver survived and was detained.",
             "Source: Agence France-Presse — 6 Dec 2026"),
            (scene_gaza, "GAZA",
             "Gaza tent camps flood as winter bites",
             "Heavy rain flooded camps sheltering 1.4 million displaced "
             "Palestinians. Aid groups warn of disease as sanitation fails.",
             "Source: Associated Press — 6 Dec 2026"),
            (scene_texas, "TEXAS, USA",
             "ICE agent shoots man in Texas",
             "An ICE agent shot Jose Marcos Izaguirre of Honduras in San "
             "Antonio on Friday, leaving him in critical condition.",
             "Source: Agence France-Presse — 6 Dec 2026"),
        ]),
        (738, 250, [
            (scene_japan, "TOKYO, JAPAN",
             "Japan weighs $18.8bn a year to help households",
             "Tokyo may pay up to ¥100,000 a year per worker from 2029, "
             "covering about 34 million workers — 60% of the workforce.",
             "Source: Reuters — 6 Dec 2026"),
            (scene_hack, "WASHINGTON, USA",
             "'China hackers used AI to breach US agencies'",
             "Hackers tied to China are suspected of using an AI tool, "
             "Artex, to break into US systems, including CIA and FBI "
             "networks.",
             "Source: Reuters — 6 Dec 2026"),
            (scene_train, "DANANG, VIETNAM",
             "Old friend drags man off the tracks before train",
             "A rider blacked out on a crossing in Danang and was pulled "
             "clear by Than Nhon, a friend unseen for years. Both men "
             "survived; Nhon was commended.",
             "Source: Agence France-Presse — 6 Dec 2026"),
        ]),
    ]
    for y, h, cards in rows:
        for i, (scene, kicker, headline, body, source) in enumerate(cards):
            x = M + i * (cw + 14)
            card(d, x, y, cw, h, scene, kicker, headline, body, source)

    # ---- footer
    d.line([M, 1002, W - M, 1002], fill=INK, width=1)
    foot = ("All seven stories were reported on Sunday 6 December 2026 by the sources "
            "named on each card.  •  Page drawn by program; scenes are illustrations.")
    d.text(((W - d.textlength(foot, font=font(SANS, 12))) / 2, 1008),
           foot, font=font(SANS, 12), fill=GREY)

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()
