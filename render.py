#!/usr/bin/env python3
"""Render the newspaper front page for Sunday 6 December 2026.

Build tooling only: the entry program (main.ts) ships the rendered PNG
(assets/entry.png) and copies it to /output/entry.png. Run:
    python3 render.py
"""
import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 244, 232)
INK = (22, 22, 22)
RED = (163, 22, 33)
MUTED = (90, 84, 72)
RULE = (180, 172, 150)
CARD_BG = (255, 253, 246)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, f, max_w, fill=INK, leading=None):
    lh = leading or int(f.size * 1.28)
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=fill)
        y += lh
    return y


def sky(d, box, top, bottom):
    x0, y0, x1, y1 = box
    steps = y1 - y0
    for i in range(steps):
        t = i / max(1, steps - 1)
        c = tuple(int(top[j] + (bottom[j] - top[j]) * t) for j in range(3))
        d.line([(x0, y0 + i), (x1, y0 + i)], fill=c)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 14], fill=INK)
d.text((28, 24), "SUNDAY, 6 DECEMBER 2026", font=font(SANS_B, 16), fill=INK)
d.text((28, 46), "WORLD EDITION", font=font(SANS, 13), fill=MUTED)
d.text((W - 28, 24), "No. 340", font=font(SANS_B, 16), fill=INK, anchor="ra")
d.text((W - 28, 46), "PRICE: FREE", font=font(SANS, 13), fill=MUTED, anchor="ra")
d.text((W // 2, 34), "THE WORLD TODAY", font=font(SERIF_B, 54), fill=INK, anchor="ma")
d.text((W // 2, 96), "ONE DAY, ONE PAGE", font=font(SANS_B, 12), fill=MUTED, anchor="ma")
d.line([(28, 116), (W - 28, 116)], fill=INK, width=3)
d.line([(28, 122), (W - 28, 122)], fill=INK, width=1)

# ================================================================ LEAD STORY
LX, LY, LW, LH = 28, 132, 968, 336
d.rectangle([LX, LY, LX + LW, LY + LH], fill=CARD_BG, outline=INK, width=2)
# --- illustration: jet over the strait at dusk (left 520x332)
ix, iy, iw, ih = LX + 2, LY + 2, 520, LH - 4
sky(d, (ix, iy, ix + iw, iy + ih), (232, 122, 62), (58, 48, 92))
# sun
d.ellipse([ix + 400, iy + 26, ix + 470, iy + 96], fill=(255, 214, 130))
# distant headland
d.polygon([(ix, iy + 210), (ix + 130, iy + 150), (ix + 260, iy + 210)], fill=(74, 52, 84))
d.polygon([(ix + 300, iy + 210), (ix + 430, iy + 165), (ix + iw, iy + 210)], fill=(64, 46, 78))
# sea
d.rectangle([ix, iy + 210, ix + iw, iy + ih], fill=(38, 74, 110))
for k in range(6):
    yy = iy + 226 + k * 14
    d.line([(ix + 12 + (k % 2) * 40, yy), (ix + 120 + (k % 2) * 60, yy)], fill=(96, 140, 175), width=2)
# jet silhouette, banking down with smoke trail (nose to the right)
d.polygon([(ix + 128, iy + 118), (ix + 258, iy + 100), (ix + 292, iy + 108),
           (ix + 258, iy + 118), (ix + 132, iy + 130)], fill=(16, 16, 20))
d.polygon([(ix + 176, iy + 116), (ix + 196, iy + 140), (ix + 210, iy + 118)], fill=(16, 16, 20))
d.polygon([(ix + 226, iy + 108), (ix + 244, iy + 128), (ix + 232, iy + 110)], fill=(16, 16, 20))
d.polygon([(ix + 128, iy + 118), (ix + 140, iy + 96), (ix + 148, iy + 118)], fill=(16, 16, 20))
for s in range(6):
    r = 7 - s
    d.ellipse([ix + 96 - s * 15 - r, iy + 122 - s * 3 - r, ix + 96 - s * 15 + r, iy + 122 - s * 3 + r],
              fill=(205, 205, 205))
# parachute + pilot
d.polygon([(ix + 330, iy + 150), (ix + 372, iy + 150), (ix + 351, iy + 118)], fill=(240, 80, 60))
d.line([(ix + 336, iy + 150), (ix + 350, iy + 172)], fill=(40, 40, 40), width=2)
d.line([(ix + 366, iy + 150), (ix + 352, iy + 172)], fill=(40, 40, 40), width=2)
d.ellipse([ix + 346, iy + 170, ix + 358, iy + 184], fill=(30, 30, 34))
# drone boat
d.polygon([(ix + 430, iy + 268), (ix + 520, iy + 268), (ix + 505, iy + 288), (ix + 445, iy + 288)],
          fill=(210, 214, 218))
d.rectangle([ix + 462, iy + 252, ix + 488, iy + 268], fill=(90, 96, 104))
d.line([(ix + 475, iy + 252), (ix + 475, iy + 236)], fill=(60, 64, 70), width=3)
d.ellipse([ix + 470, iy + 230, ix + 480, iy + 240], fill=RED)
# caption
d.rectangle([ix, iy + ih - 26, ix + iw, iy + ih], fill=(0, 0, 0))
d.text((ix + 10, iy + ih - 22), "An F-16 over the Strait of Hormuz. Illustration.",
       font=font(SANS, 12), fill=(235, 235, 235))

# --- lead text (right)
tx = LX + 552
d.text((tx, LY + 18), "LEAD STORY  •  MIDDLE EAST", font=font(SANS_B, 15), fill=RED)
d.text((tx, LY + 44), "F-16 GOES DOWN", font=font(SERIF_B, 38), fill=INK)
d.text((tx, LY + 88), "OVER HORMUZ;", font=font(SERIF_B, 38), fill=INK)
d.text((tx, LY + 132), "PILOT RESCUED", font=font(SERIF_B, 38), fill=INK)
d.text((tx, LY + 176), "BY DRONE BOAT", font=font(SERIF_B, 38), fill=INK)
body = ("A U.S. Air Force F-16 went down near the Strait of Hormuz on Friday. "
        "The pilot ejected off Oman and was pulled from the sea by an unmanned "
        "Saronic Corsair drone boat. He is in good condition; the cause is "
        "under investigation.")
draw_wrapped(d, tx, LY + 226, body, font(SERIF, 16), LW - 552 - 22, leading=20)
d.text((tx, LY + LH - 24), "Source: Associated Press  •  6 December 2026",
       font=font(SANS_B, 13), fill=MUTED)

# ================================================================ SMALL CARDS
def card(x, y, w, h, kicker, headline, body, source, scene):
    d.rectangle([x, y, x + w, y + h], fill=CARD_BG, outline=INK, width=2)
    scene(x + 2, y + 2, w - 4, 76)
    d.text((x + 12, y + 86), kicker, font=font(SANS_B, 12), fill=RED)
    hy = draw_wrapped(d, x + 12, y + 104, headline, font(SERIF_B, 20), w - 24, leading=23)
    bf = font(SERIF, 12.5)
    max_lines = max(1, int(((y + h - 30) - (hy + 4)) // 15))
    lines = wrap(d, body, bf, w - 24)[:max_lines]
    yy = hy + 4
    for line in lines:
        d.text((x + 12, yy), line, font=bf, fill=INK)
        yy += 15
    d.text((x + 12, y + h - 22), source, font=font(SANS_B, 11.5), fill=MUTED)


def scene_mine(x, y, w, h):
    sky(d, (x, y, x + w, y + h), (214, 178, 120), (150, 110, 70))
    d.polygon([(x, y + h), (x + 70, y + 18), (x + 150, y + h)], fill=(120, 88, 58))
    d.polygon([(x + 120, y + h), (x + 210, y + 30), (x + w, y + h)], fill=(100, 72, 48))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(86, 60, 40))
    # headframe
    d.line([(x + 210, y + h - 26), (x + 222, y + 8)], fill=(30, 30, 30), width=4)
    d.line([(x + 246, y + h - 26), (x + 234, y + 8)], fill=(30, 30, 30), width=4)
    d.line([(x + 214, y + 20), (x + 242, y + 20)], fill=(30, 30, 30), width=3)
    d.rectangle([x + 218, y + 2, x + 238, y + 12], fill=(30, 30, 30))


def scene_riyadh(x, y, w, h):
    sky(d, (x, y, x + w, y + h), (24, 34, 66), (70, 60, 110))
    for sx, sy in [(x + 40, y + 18), (x + 120, y + 30), (x + 200, y + 12), (x + 270, y + 26)]:
        d.ellipse([sx, sy, sx + 3, sy + 3], fill=(255, 255, 255))
    # skyline
    for bx, bw, bh in [(x, 46, 34), (x + 52, 34, 52), (x + 92, 30, 40), (x + 128, 40, 62),
                       (x + 174, 36, 44), (x + 216, 44, 58), (x + 266, 34, 36)]:
        d.rectangle([bx, y + h - bh, bx + bw, y + h], fill=(16, 20, 40))
        for wy in range(y + h - bh + 6, y + h - 4, 10):
            for wx in range(bx + 5, bx + bw - 5, 11):
                d.rectangle([wx, wy, wx + 4, wy + 5], fill=(255, 214, 120))
    # interceptor burst
    d.line([(x + 150, y + 6), (x + 150, y + 40)], fill=(255, 200, 90), width=3)
    for a in range(8):
        ang = a * math.pi / 4
        d.line([(x + 150, y + 40), (x + 150 + int(16 * math.cos(ang)), y + 40 + int(16 * math.sin(ang)))],
               fill=(255, 170, 60), width=2)
    d.ellipse([x + 142, y + 32, x + 158, y + 48], fill=(255, 240, 180))


def scene_texas(x, y, w, h):
    sky(d, (x, y, x + w, y + h), (196, 214, 228), (150, 170, 190))
    d.rectangle([x, y + 52, x + w, y + h], fill=(120, 118, 110))
    d.rectangle([x + 18, y + 22, x + 120, y + 58], fill=(168, 158, 140))
    d.rectangle([x + 140, y + 12, x + 210, y + 58], fill=(150, 140, 124))
    d.rectangle([x + 228, y + 28, x + w - 14, y + 58], fill=(176, 166, 148))
    # police car (white, dark windows, light bar)
    d.rectangle([x + 90, y + 56, x + 220, y + 72], fill=(240, 240, 238))
    d.rectangle([x + 112, y + 46, x + 188, y + 58], fill=(200, 214, 224))
    d.rectangle([x + 112, y + 46, x + 148, y + 58], fill=(40, 50, 66))
    d.rectangle([x + 156, y + 46, x + 188, y + 58], fill=(40, 50, 66))
    d.ellipse([x + 104, y + 68, x + 122, y + 78], fill=(16, 16, 16))
    d.ellipse([x + 184, y + 68, x + 202, y + 78], fill=(16, 16, 16))
    d.rectangle([x + 136, y + 40, x + 152, y + 46], fill=RED)
    d.rectangle([x + 156, y + 40, x + 172, y + 46], fill=(40, 90, 220))


def scene_gaza(x, y, w, h):
    sky(d, (x, y, x + w, y + h), (120, 134, 150), (80, 92, 110))
    d.rectangle([x, y + 58, x + w, y + h], fill=(96, 96, 84))
    # tents
    for tx0, tw in [(x + 12, 84), (x + 108, 96), (x + 216, 80)]:
        d.polygon([(tx0, y + 60), (tx0 + tw // 2, y + 22), (tx0 + tw, y + 60)], fill=(226, 220, 200))
        d.line([(tx0 + tw // 2, y + 22), (tx0 + tw // 2, y + 60)], fill=(160, 152, 132), width=2)
    # rain streaks
    for rx in range(x + 8, x + w - 4, 18):
        d.line([(rx, y + 4), (rx - 5, y + 18)], fill=(210, 220, 230), width=2)
    # puddle
    d.ellipse([x + 40, y + 66, x + w - 40, y + 80], fill=(70, 96, 122))


def scene_whitehouse(x, y, w, h):
    sky(d, (x, y, x + w, y + h), (170, 196, 220), (120, 150, 185))
    d.rectangle([x, y + 60, x + w, y + h], fill=(88, 110, 84))
    # white house block
    d.rectangle([x + 86, y + 26, x + 226, y + 62], fill=(245, 243, 236))
    d.polygon([(x + 120, y + 26), (x + 156, y + 8), (x + 192, y + 26)], fill=(230, 226, 214))
    for cx in range(x + 98, x + 218, 20):
        d.rectangle([cx, y + 34, cx + 10, y + 58], fill=(120, 130, 140))
    d.rectangle([x + 148, y + 44, x + 164, y + 62], fill=(90, 80, 70))
    # flags
    d.line([(x + 60, y + 14), (x + 60, y + 62)], fill=(60, 60, 60), width=3)
    d.polygon([(x + 60, y + 14), (x + 82, y + 20), (x + 60, y + 27)], fill=RED)
    d.line([(x + 252, y + 14), (x + 252, y + 62)], fill=(60, 60, 60), width=3)
    d.polygon([(x + 252, y + 14), (x + 274, y + 20), (x + 252, y + 27)], fill=(40, 70, 160))


def scene_chess(x, y, w, h):
    sq = w // 8
    for r in range(2):
        for c in range(8):
            col = (240, 232, 214) if (r + c) % 2 == 0 else (52, 52, 58)
            d.rectangle([x + c * sq, y + r * (h // 2), x + (c + 1) * sq, y + (r + 1) * (h // 2)], fill=col)

    def pawn(cx, cy, fill, outline):
        d.ellipse([cx - 8, cy - 16, cx + 8, cy - 2], fill=fill, outline=outline, width=2)
        d.polygon([(cx - 12, cy + 12), (cx - 5, cy - 4), (cx + 5, cy - 4), (cx + 12, cy + 12)],
                  fill=fill, outline=outline)
    pawn(x + 2 * sq + sq // 2, y + h // 4 + 4, (250, 248, 240), (30, 30, 30))
    pawn(x + 5 * sq + sq // 2, y + 3 * h // 4 + 4, (20, 20, 24), (200, 200, 200))


ROW_Y1, ROW_Y2 = 480, 728
CARD_H = 240
CW = 312
GAP = 16
X0 = 28
cards_row1 = [
    ("PAKISTAN", "Gunmen storm mine camp; foreign hostages seized",
     "Militants attacked the Reko Diq copper-gold mine in Balochistan early Saturday, "
     "killing five. About two dozen hostages are still held, including two Australians.",
     "Source: Associated Press  •  6 Dec 2026", scene_mine),
    ("MIDDLE EAST", "Saudi defences down Houthi missile aimed at Riyadh",
     "The Saudi-led coalition said it intercepted a Houthi ballistic missile and a "
     "drone launched towards Riyadh early Saturday.",
     "Source: Agence France-Presse  •  6 Dec 2026", scene_riyadh),
    ("UNITED STATES", "ICE agent shoots man in San Antonio; two inquiries open",
     "An ICE agent shot Jose Marcos Izaguirre in San Antonio, Texas, on Friday after "
     "a traffic stop. Police say he is critical; ICE says stable.",
     "Source: Agence France-Presse  •  6 Dec 2026", scene_texas),
]
cards_row2 = [
    ("GAZA", "Rains flood Gaza tent camps as winter bites",
     "Heavy rain flooded tent camps housing about 1.4 million displaced Palestinians. "
     "The U.N. says 40,000 shelters were damaged since November.",
     "Source: Associated Press  •  6 Dec 2026", scene_gaza),
    ("WASHINGTON", "Trump names Mike Waltz as press secretary",
     "President Donald Trump picked U.N. Ambassador Mike Waltz as his next White House "
     "press secretary. He starts on 1 January 2027.",
     "Source: The Daily Jagran  •  6 Dec 2026", scene_whitehouse),
    ("SPORT", "Gukesh draws Game 8 in world chess title match",
     "India's D. Gukesh drew the eighth game of the World Chess Championship "
     "against Uzbekistan's Javokhir Sindarov on Sunday.",
     "Source: The Daily Jagran  •  6 Dec 2026", scene_chess),
]
for i, c in enumerate(cards_row1):
    card(X0 + i * (CW + GAP), ROW_Y1, CW, CARD_H, *c)
for i, c in enumerate(cards_row2):
    card(X0 + i * (CW + GAP), ROW_Y2, CW, CARD_H, *c)

# ---------------------------------------------------------------- footer
d.line([(28, 978), (W - 28, 978)], fill=INK, width=1)
d.text((28, 986),
       "All stories reported on Sunday 6 December 2026.  •  THE WORLD TODAY — one day, one page.",
       font=font(SANS, 13), fill=MUTED)
d.text((W - 28, 986), "END OF EDITION", font=font(SANS_B, 13), fill=MUTED, anchor="ra")
d.rectangle([0, H - 14, W, H], fill=INK)

img.save("assets/entry.png", optimize=True)
print("saved assets/entry.png")
