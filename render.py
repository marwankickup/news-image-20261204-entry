#!/usr/bin/env python3
"""Draw the 4 December 2026 front page (1024x1024 PNG) with PIL only.

Deterministic: no randomness, no timestamps, no network. Running this
script twice must produce byte-identical entry.png files.
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
RULE = (17, 17, 17)
RED = (178, 34, 34)
DARK = (24, 28, 38)
GOLD = (201, 162, 39)
SAFFRON = (255, 153, 51)
GREEN = (19, 136, 8)
NAVY = (6, 51, 140)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap using the font's real metrics."""
    lines = []
    for para in text.split("\n"):
        words, cur = para.split(), ""
        for word in words:
            trial = (cur + " " + word).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill=INK, x0=0, x1=W):
    w = draw.textlength(text, font=fnt)
    draw.text(((x0 + x1 - w) / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


def draw_parliament(draw, x, y, w, h):
    """Flat illustration of India's new Parliament House with flag.

    Panel is h pixels tall; all features are placed relative to it.
    """
    # sky
    draw.rectangle([x, y, x + w, y + h], fill=(183, 214, 232))
    # sun
    cx, cy, r = x + w - 90, y + 52, 30
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 214, 120))
    # distant skyline
    draw.rectangle([x, y + h - 150, x + w, y + h - 110], fill=(150, 178, 198))
    for bx in range(x + 20, x + w - 60, 90):
        draw.rectangle([bx, y + h - 185, bx + 46, y + h - 110], fill=(138, 168, 190))
    # ground
    draw.rectangle([x, y + h - 110, x + w, y + h], fill=(96, 122, 88))
    # steps
    draw.rectangle([x, y + h - 110, x + w, y + h - 96], fill=(210, 198, 176))
    draw.rectangle([x, y + h - 96, x + w, y + h - 84], fill=(198, 186, 164))
    # main block (triangular-fronted parliament)
    bx0, bx1 = x + 130, x + w - 130
    by0, by1 = y + 30, y + h - 84
    draw.rectangle([bx0, by0 + 34, bx1, by1], fill=(232, 222, 200))
    draw.polygon([(bx0 - 14, by0 + 36), ((bx0 + bx1) // 2, by0), (bx1 + 14, by0 + 36)],
                 fill=(214, 200, 172))
    draw.rectangle([bx0 - 14, by0 + 34, bx1 + 14, by0 + 46], fill=(188, 172, 140))
    # columns
    for i in range(7):
        cxp = bx0 + 40 + i * ((bx1 - bx0 - 80) // 6)
        draw.rectangle([cxp - 9, by0 + 54, cxp + 9, by1], fill=(246, 240, 224))
        draw.rectangle([cxp - 13, by0 + 48, cxp + 13, by0 + 56], fill=(246, 240, 224))
    # door
    draw.rectangle([(bx0 + bx1) // 2 - 26, by1 - 56, (bx0 + bx1) // 2 + 26, by1],
                   fill=(90, 70, 52))
    # flag pole + tricolour
    fx = x + 64
    draw.rectangle([fx - 3, y + 16, fx + 3, y + h - 84], fill=(60, 60, 60))
    fw, fh = 92, 60
    draw.rectangle([fx + 3, y + 16, fx + 3 + fw, y + 16 + fh // 3], fill=SAFFRON)
    draw.rectangle([fx + 3, y + 16 + fh // 3, fx + 3 + fw, y + 16 + 2 * fh // 3],
                   fill=(255, 255, 255))
    draw.rectangle([fx + 3, y + 16 + 2 * fh // 3, fx + 3 + fw, y + 16 + fh],
                   fill=GREEN)
    draw.ellipse([fx + 3 + fw // 2 - 9, y + 16 + fh // 2 - 9,
                  fx + 3 + fw // 2 + 9, y + 16 + fh // 2 + 9],
                 outline=NAVY, width=2)


def draw_dunes(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(242, 214, 160))
    draw.ellipse([x + w - 52, y + 12, x + w - 12, y + 52], fill=(255, 214, 120))
    draw.polygon([(x, y + h), (x + w * 0.35, y + 46), (x + w * 0.7, y + h)],
                 fill=(224, 178, 110))
    draw.polygon([(x + w * 0.45, y + h), (x + w * 0.8, y + 66), (x + w, y + h)],
                 fill=(206, 158, 92))
    # broken chain link, drawn as two separated arcs
    draw.arc([x + 34, y + h - 66, x + 74, y + h - 26], 90, 270, fill=INK, width=5)
    draw.arc([x + 76, y + h - 66, x + 116, y + h - 26], 270, 90, fill=INK, width=5)
    draw.line([x + 74, y + h - 46, x + 76, y + h - 46], fill=RED, width=5)


def draw_wheat(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(240, 228, 196))
    # bowl
    draw.pieslice([x + 52, y + h - 62, x + w - 52, y + h + 6], 0, 180, fill=(178, 34, 34))
    draw.rectangle([x + 52, y + h - 62, x + w - 52, y + h - 52], fill=(178, 34, 34))
    # wheat stalks
    for sx in (x + w // 2 - 44, x + w // 2, x + w // 2 + 44):
        draw.line([sx, y + h - 58, sx, y + 30], fill=(146, 110, 40), width=4)
        for k in range(4):
            yy = y + 44 + k * 18
            draw.ellipse([sx - 12, yy, sx - 2, yy + 12], fill=GOLD)
            draw.ellipse([sx + 2, yy, sx + 12, yy + 12], fill=GOLD)
        draw.ellipse([sx - 6, y + 24, sx + 6, y + 38], fill=GOLD)


def draw_chess(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(226, 220, 208))
    sq = 10
    ox, oy = x + (w - 8 * sq) // 2, y + 12
    for r in range(8):
        for c in range(8):
            col = (245, 240, 228) if (r + c) % 2 == 0 else (96, 96, 96)
            draw.rectangle([ox + c * sq, oy + r * sq,
                            ox + (c + 1) * sq, oy + (r + 1) * sq], fill=col)
    # king on e4, pawn on d5, as small discs with crowns
    for (c, r, col) in [(4, 4, (255, 255, 255)), (3, 3, (30, 30, 30))]:
        cxp, cyp = ox + c * sq + sq // 2, oy + r * sq + sq // 2
        draw.ellipse([cxp - 4, cyp - 4, cxp + 4, cyp + 4], fill=col,
                     outline=INK, width=1)
        draw.polygon([(cxp - 3, cyp - 4), (cxp - 1, cyp - 8), (cxp, cyp - 5),
                      (cxp + 1, cyp - 8), (cxp + 3, cyp - 4)], fill=col,
                     outline=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=3)

    # ---- masthead ----
    y = 26
    y = center(d, y, "THE WORLD IN ONE DAY", font(SERIF_B, 62))
    d.line([40, y + 6, W - 40, y + 6], fill=RULE, width=3)
    y += 16
    y = center(d, y, "FRIDAY, 4 DECEMBER 2026", font(SANS_B, 30), fill=RED)
    y = center(d, y + 4, "ONE DAY  •  ONE PAGE  •  THE WORLD'S NEWS",
               font(SANS, 17))
    d.line([40, y + 10, W - 40, y + 10], fill=RULE, width=2)

    # ---- hero headline ----
    y = 196
    f_head = font(SERIF_B, 40)
    for line in ["INDIA PASSES WOMEN'S RESERVATION", "AND DELIMITATION BILLS"]:
        y = center(d, y, line, f_head)
    y = center(d, y + 2, "Parliament clears the Constitution (132nd Amendment) Bill;",
               font(SERIF, 22))
    y = center(d, y, "Rajya Sabha adjourns sine die after a special session",
               font(SERIF, 22))

    # ---- hero illustration ----
    draw_parliament(d, 40, 336, W - 80, 250)
    d.rectangle([40, 336, W - 40, 586], outline=INK, width=2)
    # caption bar at the foot of the illustration
    d.rectangle([40, 552, 470, 586], fill=(0, 0, 0))
    d.text((52, 560), "NEW DELHI — THE NEW PARLIAMENT HOUSE",
           font=font(SANS, 15), fill=(255, 255, 255))

    # ---- three secondary columns ----
    cols = [
        ("UAE QUITS THE", "SUDAN QUAD",
         "The Emirates leaves the group working on the Sudan conflict, "
         "citing differences over peace.",
         draw_dunes),
        ("UN SEEKS $2.8BN", "TO FIGHT HUNGER",
         "Guterres appeals for aid as famine and malnutrition threaten "
         "the Horn of Africa.",
         draw_wheat),
        ("GUKESH DRAWS", "GAME 7 IN GENEVA",
         "The world champion holds Sindarov in game seven of the "
         "championship in Geneva.",
         draw_chess),
    ]
    col_w, gap = 300, 22
    x0, y0 = 40, 606
    for i, (h1, h2, body, art) in enumerate(cols):
        x = x0 + i * (col_w + gap)
        art(d, x, y0, col_w, 108)
        d.rectangle([x, y0, x + col_w, y0 + 108], outline=INK, width=2)
        yy = y0 + 118
        yy = center(d, yy, h1, font(SERIF_B, 25), x0=x, x1=x + col_w)
        yy = center(d, yy - 2, h2, font(SERIF_B, 25), x0=x, x1=x + col_w)
        for line in wrap(d, body, font(SERIF, 17), col_w - 8)[:3]:
            d.text((x + 4, yy), line, font=font(SERIF, 17), fill=INK)
            yy += 22
        if i < 2:
            d.line([x + col_w + 11, y0, x + col_w + 11, y0 + 218], fill=RULE, width=1)

    # ---- ticker ----
    ty = 856
    d.rectangle([40, ty, W - 40, 972], fill=DARK)
    d.text((56, ty + 12), "ALSO TODAY", font=font(SANS_B, 19), fill=GOLD)
    ticker1 = ("STRONGEST EL NIÑO ON RECORD TO PEAK IN DEC–JAN, SAYS UN   •   "
               "NVIDIA CHIEF GRILLED BY US SENATE")
    ticker2 = ("KIM MEETS XI IN BEIJING ON FIRST STATE VISIT IN 15 YEARS   •   "
               "NEPAL FLOOD TOLL RISES TO 5,366")
    ticker3 = ("ISRAEL COALITION TALKS UNDER WAY   •   NORWAY MOVES TO OUST "
               "NOBEL COMMITTEE CHIEF")
    yy = ty + 38
    for t in (ticker1, ticker2, ticker3):
        d.text((56, yy), t, font=font(SANS, 17), fill=(235, 235, 235))
        yy += 24

    # ---- footer ----
    d.line([40, 984, W - 40, 984], fill=RULE, width=1)
    center(d, 990, "Drawn from reports published on 4 December 2026",
           font(SANS, 14))

    img.save("entry.png", format="PNG")
    print("saved entry.png")


if __name__ == "__main__":
    main()
