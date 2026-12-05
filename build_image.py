#!/usr/bin/env python3
"""Build the Dec 4, 2026 world-news summary image (1536x1024 PNG).
Drawn with PIL only; all text is set in code so nothing is garbled.
Stories first reported on Dec 4, 2026, verified from Dec 4 reporting
(SCMP, WION live blog, Firstpost, Just Security Early Edition) citing
Reuters, AP and official statements.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1536, 1024
BG = (247, 245, 240)      # paper
NAVY = (15, 27, 45)       # header band
INK = (20, 20, 20)
GREY = (90, 90, 90)
CARD = (255, 255, 255)

FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("KYIV", (30, 90, 160),
     "Deadly strikes rock Kyiv",
     "Fresh Russian strikes hit Kyiv as Moscow summoned British and French "
     "envoys over a disputed call transcript both capitals call fake."),
    ("ISRAEL", (0, 110, 90),
     "Eisenkot vows government next week",
     "Former military chief Gadi Eisenkot said he will announce a new "
     "government next week, as Netanyahu offered last-minute unity terms."),
    ("VENEZUELA", (150, 100, 0),
     "Gonzalez returns after exile",
     "Opposition leader Edmundo Gonzalez arrived in Caracas after two "
     "years in exile in Spain, months after Maduro's capture by the US."),
    ("INDIA", (90, 60, 160),
     "Lok Sabha set to grow to 850 seats",
     "Parliament passed the delimitation bill expanding the lower house "
     "from 550 to 850 seats, with 33% of seats reserved for women."),
    ("U.S. ECONOMY", (178, 34, 34),
     "US sheds 6,000 jobs in November",
     "The US economy shed 6,000 jobs in November, missing expectations, "
     "in the latest monthly employment report."),
    ("RUSSIA", (180, 90, 20),
     "Five die in Sarov nuclear-centre fire",
     "Five staff were killed in a fire at the Russian Federal Nuclear "
     "Center in Sarov; officials said radiation levels are normal."),
]

img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# Header band
d.rectangle([0, 0, W, 140], fill=NAVY)
d.text((36, 18), "THE WORLD IN ONE PICTURE",
       font=font(FONT_B, 28), fill=(255, 255, 255))
d.text((36, 52), "Friday, December 4, 2026",
       font=font(FONT_B, 42), fill=(255, 210, 90))
d.text((36, 106), "Six stories that defined the day  •  World news",
       font=font(FONT_R, 20), fill=(200, 205, 215))

# Story cards: 3 cols x 2 rows
M, GAP = 28, 20
CW = (W - 2 * M - 2 * GAP) // 3
CH = 360
TOP = 158
for i, (tag, color, head, body) in enumerate(STORIES):
    col, row = i % 3, i // 3
    x0 = M + col * (CW + GAP)
    y0 = TOP + row * (CH + GAP)
    d.rounded_rectangle([x0, y0, x0 + CW, y0 + CH], radius=14, fill=CARD,
                        outline=(220, 220, 220), width=2)
    d.rounded_rectangle([x0, y0, x0 + CW, y0 + 48], radius=14, fill=color)
    d.rectangle([x0, y0 + 34, x0 + CW, y0 + 48], fill=color)
    d.text((x0 + 16, y0 + 11), tag, font=font(FONT_B, 21),
           fill=(255, 255, 255))
    tx, tw = x0 + 16, CW - 32
    hl = wrap(d, head, font(FONT_B, 29), tw)
    y = y0 + 62
    for ln in hl[:2]:
        d.text((tx, y), ln, font=font(FONT_B, 29), fill=INK)
        y += 36
    bl = wrap(d, body, font(FONT_R, 22), tw)
    for ln in bl[:5]:
        d.text((tx, y), ln, font=font(FONT_R, 22), fill=(60, 60, 60))
        y += 28

# Footer
fy = TOP + 2 * CH + GAP + 6
d.text((M, fy), "Sources: Reuters, AP, South China Morning Post, WION, Firstpost — as reported on Dec 4, 2026.",
       font=font(FONT_R, 17), fill=GREY)
d.text((M, fy + 24), "Summary image of world news for Friday, December 4, 2026.",
       font=font(FONT_R, 17), fill=GREY)

img.save("/home/hatch/workspace/goals/make-fun-bounty-trial/hidden_files/dec4/entry.png")
print("saved")
