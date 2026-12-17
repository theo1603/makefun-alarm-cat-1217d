#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat.

Draws one caption-free cartoon with Pillow: an exhausted alarm clock
shouting through a megaphone at an impossibly sleepy orange cat.
No text, letters, or numerals appear anywhere in the picture.
Deterministic: fixed geometry, no randomness, no network.
"""
import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor; final image is 1024x1024
W = 1024 * S


def b(box):
    return [v * S for v in box]


def pts(points):
    return [(x * S, y * S) for x, y in points]


def ell(d, box, fill=None, outline=None, width=1):
    d.ellipse(b(box), fill=fill, outline=outline, width=width * S)


def rrect(d, box, radius, fill=None, outline=None, width=1):
    d.rounded_rectangle(b(box), radius=radius * S, fill=fill,
                        outline=outline, width=width * S)


def line(d, points, fill, width=4):
    d.line(pts(points), fill=fill, width=width * S, joint="curve")
    for x, y in (points[0], points[-1]):
        r = width / 2
        ell(d, [x - r, y - r, x + r, y + r], fill=fill)


def poly(d, points, fill=None, outline=None, width=1):
    d.polygon(pts(points), fill=fill)
    if outline:
        line(d, points + [points[0]], outline, width)


def arc(d, box, start, end, fill, width=4):
    d.arc(b(box), start=start, end=end, fill=fill, width=width * S)


INK = (43, 32, 54)
WALL_TOP = (38, 48, 92)
WALL_BOT = (74, 62, 118)
FLOOR = (92, 62, 84)
RUG = (46, 128, 138)
RUG_EDGE = (240, 198, 110)
CREAM = (255, 243, 214)
RED = (226, 72, 72)
RED_DARK = (178, 44, 54)
GOLD = (248, 190, 72)
GOLD_DARK = (214, 148, 40)
ORANGE = (244, 146, 58)
ORANGE_DARK = (214, 106, 36)
ORANGE_LIGHT = (255, 190, 110)
PINK = (248, 150, 170)
TEAL = (64, 170, 180)


def background(d):
    # Wall gradient in horizontal bands.
    for i in range(64):
        t = i / 63
        col = tuple(int(WALL_TOP[c] + (WALL_BOT[c] - WALL_TOP[c]) * t)
                    for c in range(3))
        d.rectangle(b([0, i * 13, 1024, i * 13 + 14]), fill=col)
    # Floor and rug.
    d.rectangle(b([0, 800, 1024, 1024]), fill=FLOOR)
    line(d, [(0, 800), (1024, 800)], (66, 44, 66), 6)
    ell(d, [40, 806, 990, 1006], fill=RUG, outline=RUG_EDGE, width=8)
    ell(d, [110, 838, 920, 976], outline=(90, 180, 188), width=6)
    # Window with moon and stars, top right.
    rrect(d, [742, 58, 966, 300], 26, fill=(24, 30, 68), outline=CREAM, width=10)
    line(d, [(854, 62), (854, 296)], CREAM, 8)
    line(d, [(746, 180), (962, 180)], CREAM, 8)
    ell(d, [876, 92, 940, 156], fill=(255, 232, 150))
    ell(d, [898, 84, 956, 150], fill=(24, 30, 68))
    for x, y, r in [(782, 104, 7), (822, 140, 5), (786, 232, 6),
                    (918, 222, 6), (888, 262, 5), (812, 268, 5)]:
        poly(d, [(x, y - r * 2), (x + r * 0.6, y - r * 0.6), (x + r * 2, y),
                 (x + r * 0.6, y + r * 0.6), (x, y + r * 2),
                 (x - r * 0.6, y + r * 0.6), (x - r * 2, y),
                 (x - r * 0.6, y - r * 0.6)], fill=(255, 238, 170))
    # Small framed picture of a fish, top left (shapes only, no text).
    rrect(d, [66, 70, 252, 222], 14, fill=(250, 226, 190), outline=GOLD_DARK, width=9)
    ell(d, [104, 122, 196, 176], fill=TEAL)
    poly(d, [(192, 149), (228, 122), (228, 176)], fill=TEAL)
    ell(d, [122, 138, 138, 154], fill=(255, 255, 255))
    ell(d, [127, 143, 135, 151], fill=INK)


def pillow_and_blanket(d):
    # Huge pillow the cat has completely taken over.
    rrect(d, [326, 676, 988, 892], 96, fill=(250, 238, 218), outline=INK, width=7)
    rrect(d, [362, 706, 952, 862], 76, outline=(226, 204, 172), width=6)
    for x, y in [(386, 730), (930, 730), (386, 840), (930, 840)]:
        ell(d, [x - 12, y - 12, x + 12, y + 12], fill=PINK, outline=INK, width=4)


def cat(d):
    # Tail curling off the pillow, tip twitching (motion ticks).
    tail = [(918, 706), (954, 668), (970, 614), (962, 562), (932, 524), (894, 506)]
    line(d, tail, INK, 52)
    line(d, tail, ORANGE, 42)
    for x, y in [(958, 600), (940, 552)]:
        line(d, [(x - 20, y), (x + 16, y - 12)], ORANGE_DARK, 13)
    ell(d, [862, 480, 922, 534], fill=ORANGE_LIGHT, outline=INK, width=6)

    # Body: one big horizontal loaf, belly up-ish and unbothered.
    ell(d, [470, 540, 968, 838], fill=ORANGE, outline=INK, width=8)
    ell(d, [560, 636, 900, 824], fill=(255, 224, 178))
    # Back stripes.
    for x, y in [(640, 566), (730, 552), (820, 560), (896, 590)]:
        arc(d, [x - 30, y - 34, x + 30, y + 52], 300, 80, ORANGE_DARK, 15)
    # Blanket tucked over the rear half, polka dots and all.
    top = [(676, 726), (724, 704), (792, 694), (862, 702), (922, 736),
           (952, 780)]
    poly(d, top + [(940, 824), (896, 844), (764, 848), (700, 834),
                   (678, 786)], fill=(120, 92, 190))
    line(d, top, INK, 7)
    for x, y in [(752, 762), (838, 748), (902, 786), (796, 812)]:
        ell(d, [x - 13, y - 13, x + 13, y + 13], fill=(168, 146, 228))
    # Hind leg kicked straight up in the air, toes splayed.
    line(d, [(856, 640), (902, 470)], ORANGE, 62)
    line(d, [(856, 640), (902, 470)], ORANGE, 62)
    ell(d, [856, 402, 952, 492], fill=ORANGE, outline=INK, width=7)
    for i, dx in enumerate((-30, -10, 12, 32)):
        ell(d, [904 + dx - 13, 382 - (10 if i in (1, 2) else 0),
                904 + dx + 13, 414 - (10 if i in (1, 2) else 0)],
            fill=ORANGE_LIGHT, outline=INK, width=5)
    ell(d, [884, 424, 928, 466], fill=PINK, outline=INK, width=5)
    # Other hind paw flopped over the pillow edge.
    ell(d, [800, 786, 916, 856], fill=ORANGE, outline=INK, width=7)
    for dx in (-28, 0, 28):
        line(d, [(858 + dx, 806), (858 + dx, 830)], ORANGE_DARK, 7)

    # Head resting sideways on the pillow, facing the clock.
    ell(d, [392, 512, 668, 780], fill=ORANGE, outline=INK, width=8)
    # Ears: one folded flat, one with a bright ear plug.
    poly(d, [(438, 548), (420, 452), (516, 512)], fill=ORANGE, outline=INK, width=7)
    poly(d, [(452, 532), (446, 482), (496, 514)], fill=PINK)
    poly(d, [(566, 524), (636, 446), (648, 552)], fill=ORANGE, outline=INK, width=7)
    poly(d, [(584, 522), (624, 478), (630, 538)], fill=PINK)
    # Ear plug jammed in the ear nearest the noise.
    ell(d, [588, 486, 646, 544], fill=(80, 220, 160), outline=INK, width=6)
    ell(d, [604, 500, 632, 528], fill=(150, 240, 200))
    line(d, [(632, 540), (652, 574)], (80, 220, 160), 8)
    # Forehead stripes.
    for x in (500, 540, 580):
        line(d, [(x, 528), (x - 4, 566)], ORANGE_DARK, 12)
    # Muzzle, nose, open snoring mouth with tongue out.
    ell(d, [430, 636, 600, 764], fill=(255, 224, 178))
    poly(d, [(486, 656), (528, 656), (507, 682)], fill=PINK, outline=INK, width=5)
    ell(d, [462, 690, 556, 764], fill=(122, 52, 66), outline=INK, width=6)
    ell(d, [486, 726, 540, 776], fill=(248, 128, 150), outline=INK, width=5)
    line(d, [(507, 736), (507, 762)], (214, 92, 118), 6)
    # Whiskers drooping.
    for y0, y1 in [(668, 648), (692, 692), (714, 734)]:
        line(d, [(452, y0), (372, y1)], CREAM, 6)
        line(d, [(566, y0), (640, y1 - 6)], CREAM, 6)
    # Sleep mask pushed up on the forehead.
    rrect(d, [448, 566, 624, 622], 28, fill=(96, 84, 190), outline=INK, width=6)
    line(d, [(448, 590), (404, 578)], (96, 84, 190), 14)
    line(d, [(624, 590), (664, 574)], (96, 84, 190), 14)
    for x in (496, 576):
        arc(d, [x - 26, 578, x + 26, 612], 15, 165, CREAM, 8)
    # Closed, blissful eyes under the mask.
    arc(d, [452, 612, 512, 656], 10, 170, INK, 9)
    arc(d, [548, 612, 608, 656], 10, 170, INK, 9)
    # Blush.
    ell(d, [428, 688, 478, 716], fill=(250, 170, 140))
    ell(d, [584, 688, 634, 716], fill=(250, 170, 140))


def clock(d):
    cx, cy, r = 208, 560, 160
    # Shaking motion arcs around the whole clock.
    for rr, a0, a1 in [(196, 130, 215), (222, 140, 205), (196, -35, 50),
                       (222, -25, 40)]:
        arc(d, [cx - rr, cy - rr, cx + rr, cy + rr], a0, a1, GOLD, 11)
    # Legs, knees buckling.
    line(d, [(140, 700), (112, 786), (80, 792)], INK, 20)
    line(d, [(278, 700), (312, 780), (348, 776)], INK, 20)
    ell(d, [42, 776, 122, 812], fill=RED_DARK, outline=INK, width=6)
    ell(d, [310, 760, 390, 796], fill=RED_DARK, outline=INK, width=6)
    # Left arm hanging limp; right arm holds the megaphone (drawn below).
    line(d, [(64, 560), (30, 656), (42, 724)], INK, 20)
    ell(d, [20, 712, 68, 760], fill=CREAM, outline=INK, width=6)
    # Bells: left one drooping sideways on a bent stalk, right one ringing.
    line(d, [(128, 436), (84, 394)], INK, 16)
    dome = []
    for i in range(25):
        t = math.pi * i / 24
        x, y = 78 * math.cos(t), -62 * math.sin(t)
        a = math.radians(52)
        dome.append((76 + x * math.cos(a) - y * math.sin(a),
                     394 + x * math.sin(a) + y * math.cos(a)))
    poly(d, dome, fill=GOLD, outline=INK, width=7)
    line(d, [(292, 436), (336, 370)], INK, 16)
    d.pieslice(b([262, 274, 414, 400]), start=180, end=360, fill=GOLD)
    arc(d, [262, 274, 414, 400], 180, 360, INK, 7)
    line(d, [(262, 337), (414, 337)], INK, 7)
    ell(d, [320, 256, 356, 292], fill=RED, outline=INK, width=6)
    # Ringing ticks off the right bell.
    for x0, y0, x1, y1 in [(414, 302, 446, 282), (424, 346, 460, 346),
                            (272, 284, 250, 254)]:
        line(d, [(x0, y0), (x1, y1)], GOLD, 11)
    # Body and face.
    ell(d, [cx - r, cy - r, cx + r, cy + r], fill=RED, outline=INK, width=9)
    ell(d, [cx - r + 26, cy - r + 26, cx + r - 26, cy + r - 26],
        fill=CREAM, outline=INK, width=6)
    # Tick marks only -- no numerals.
    for i in range(12):
        a = math.radians(i * 30)
        big = i % 3 == 0
        r1, r2 = (104, 128) if big else (114, 128)
        line(d, [(cx + r1 * math.sin(a), cy - r1 * math.cos(a)),
                 (cx + r2 * math.sin(a), cy - r2 * math.cos(a))],
             INK, 11 if big else 7)
    # Hands at seven o'clock sharp: wake-up time, ignored.
    line(d, [(cx, cy), (cx, cy - 96)], INK, 13)
    line(d, [(cx, cy), (cx - 52, cy + 74)], INK, 15)
    ell(d, [cx - 15, cy - 15, cx + 15, cy + 15], fill=RED, outline=INK, width=5)
    # Exhausted face: half-lidded eyes glancing at the cat, wavy mouth.
    for ex in (cx - 58, cx + 58):
        ell(d, [ex - 30, cy - 66, ex + 30, cy - 6], fill=(255, 255, 255),
            outline=INK, width=6)
        ell(d, [ex + 2, cy - 48, ex + 26, cy - 24], fill=INK)
        # heavy eyelid
        d.pieslice(b([ex - 30, cy - 66, ex + 30, cy - 6]), start=180, end=360,
                   fill=(255, 214, 170))
        arc(d, [ex - 30, cy - 66, ex + 30, cy - 6], 180, 360, INK, 6)
        line(d, [(ex - 30, cy - 38), (ex + 30, cy - 44)], INK, 7)
        # eye bag
        arc(d, [ex - 24, cy - 22, ex + 24, cy + 12], 20, 160, (196, 150, 120), 6)
    # Sweat drops flying off.
    for x, y, s in [(58, 292, 16), (36, 452, 12)]:
        poly(d, [(x, y - s * 1.6), (x + s * 0.8, y + s * 0.6),
                 (x - s * 0.8, y + s * 0.6)], fill=(130, 210, 250),
             outline=INK, width=4)
        ell(d, [x - s * 0.8, y - s * 0.2, x + s * 0.8, y + s * 1.1],
             fill=(130, 210, 250))
    # Wavy, strained mouth under the hands.
    wave = [(cx - 52 + i * 13, cy + 96 + (10 if i % 2 else -10))
            for i in range(9)]
    line(d, wave, INK, 9)
    # Snooze button on top, about to be pressed by the cat's paw.
    rrect(d, [cx - 44, cy - r - 26, cx + 44, cy - r + 8], 14,
          fill=TEAL, outline=INK, width=6)


def megaphone_and_noise(d):
    # Right arm raised high, megaphone aimed down at the cat's plugged ear.
    line(d, [(356, 546), (446, 462)], INK, 20)
    poly(d, [(438, 424), (556, 348), (556, 486), (438, 478)],
         fill=(250, 250, 250), outline=INK, width=7)
    ell(d, [520, 340, 596, 494], fill=RED, outline=INK, width=7)
    ell(d, [542, 374, 584, 460], fill=(140, 34, 44))
    rrect(d, [414, 418, 458, 488], 12, fill=RED_DARK, outline=INK, width=6)
    ell(d, [424, 440, 470, 486], fill=CREAM, outline=INK, width=6)
    # Sound arcs blasting right, bouncing off the ear plug.
    for rr in (44, 80, 116):
        arc(d, [600 - rr, 418 - rr, 600 + rr, 418 + rr], -48, 48, GOLD, 13)


def cat_paw_on_snooze(d):
    # The cat's paw, drawn over everything, mashing the snooze button.
    arm = [(528, 766), (452, 792), (412, 706), (406, 548), (368, 452), (262, 396)]
    line(d, arm, INK, 48)
    line(d, arm, ORANGE, 38)
    for x, y in [(412, 640), (398, 500)]:
        line(d, [(x - 16, y - 10), (x + 14, y + 12)], ORANGE_DARK, 11)
    ell(d, [158, 322, 264, 418], fill=ORANGE, outline=INK, width=7)
    for dx in (-36, -12, 12, 36):
        ell(d, [211 + dx - 14, 300, 211 + dx + 14, 342],
            fill=ORANGE_LIGHT, outline=INK, width=5)
    ell(d, [188, 360, 236, 400], fill=PINK, outline=INK, width=5)


def feathers_and_bubbles(d):
    # Feathers from the pillow, drifting after all that ringing.
    for x, y, ang in [(296, 196, -28), (688, 238, 22), (764, 436, -16)]:
        a = math.radians(ang)
        shape = []
        for i in range(25):
            t = 2 * math.pi * i / 24
            lx = 40 * math.cos(t)
            ly = 15 * math.sin(t) * (1 - 0.45 * math.cos(t))
            shape.append((x + lx * math.cos(a) - ly * math.sin(a),
                          y + lx * math.sin(a) + ly * math.cos(a)))
        poly(d, shape, fill=(255, 255, 255), outline=INK, width=4)
        line(d, [(x - 38 * math.cos(a), y - 38 * math.sin(a)),
                 (x + 44 * math.cos(a), y + 44 * math.sin(a))],
             (200, 200, 220), 4)
    # Snore bubbles drifting from the cat's mouth (shapes, not letters).
    for x, y, r in [(608, 706, 15), (660, 652, 22)]:
        ell(d, [x - r, y - r, x + r, y + r], outline=(170, 220, 255), width=7)
        ell(d, [x - r * 0.55, y - r * 0.62, x - r * 0.1, y - r * 0.2],
            fill=(220, 242, 255))


def main():
    img = Image.new("RGB", (W, W), WALL_TOP)
    d = ImageDraw.Draw(img)
    background(d)
    pillow_and_blanket(d)
    cat(d)
    clock(d)
    megaphone_and_noise(d)
    cat_paw_on_snooze(d)
    feathers_and_bubbles(d)
    img = img.resize((1024, 1024), Image.LANCZOS)
    out = os.environ.get("OUTPUT_PATH", "/output/entry.png")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        img.save(out, "PNG", optimize=True)
    except OSError:
        img.save("entry.png", "PNG", optimize=True)


if __name__ == "__main__":
    main()
