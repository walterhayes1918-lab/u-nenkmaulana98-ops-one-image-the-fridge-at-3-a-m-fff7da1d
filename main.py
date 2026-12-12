"""One Image: The Fridge at 3 A.M.

The cake is pretending nothing happened. The missing slice is hiding
behind the milk. Everyone else saw everything.

Writes entry.png (1024x1024) to $MAKEFUN_OUTPUT_DIR or the cwd.
Deterministic: pure PIL shapes at 2x, downscaled once.
"""

import math
import os

from PIL import Image, ImageDraw

S = 2  # supersample factor
W = H = 1024

# Flexoki-leaning palette: warm paper, near-black ink, muted hues.
INK = (16, 15, 15)
PAPER = (255, 252, 240)
NIGHT = (18, 34, 43)        # deep teal fridge dark
NIGHT2 = (27, 52, 63)
SHELF = (52, 88, 99)
SHELF_EDGE = (94, 140, 150)
GLOW = (250, 225, 160)
CAKE_PINK = (206, 93, 151)  # Flexoki magenta 400
CAKE_CREAM = (255, 240, 214)
CAKE_SPONGE = (237, 197, 130)
CUT_FACE = (255, 246, 226)
CHERRY = (209, 77, 65)      # Flexoki red 400
MILK_BLUE = (67, 133, 190)  # Flexoki blue 400
CHEESE = (208, 162, 21)     # Flexoki yellow 400
CARROT = (218, 112, 44)     # Flexoki orange 400
LEAF = (135, 154, 57)       # Flexoki green 400
PIZZA = (188, 82, 21)


def P(v):
    return int(round(v * S))


def box(d, xy, **kw):
    d.rounded_rectangle([P(xy[0]), P(xy[1]), P(xy[2]), P(xy[3])],
                        radius=P(kw.pop("r", 10)), **kw)


def ell(d, xy, **kw):
    d.ellipse([P(xy[0]), P(xy[1]), P(xy[2]), P(xy[3])], **kw)


def poly(d, pts, **kw):
    d.polygon([(P(x), P(y)) for x, y in pts], **kw)


def line(d, pts, w=6, fill=INK):
    d.line([(P(x), P(y)) for x, y in pts], fill=fill, width=P(w),
           joint="curve")


def eye(d, cx, cy, r=13, dx=0, dy=0):
    ell(d, (cx - r, cy - r, cx + r, cy + r), fill=PAPER, outline=INK,
        width=P(4))
    ell(d, (cx + dx - 6, cy + dy - 6, cx + dx + 6, cy + dy + 6), fill=INK)


def draw():
    img = Image.new("RGB", (W * S, H * S), NIGHT)
    d = ImageDraw.Draw(img, "RGBA")

    # Fridge cavity + door frame
    box(d, (28, 28, 996, 996), r=42, fill=NIGHT2, outline=(10, 22, 29),
        width=P(10))
    box(d, (64, 64, 960, 960), r=30, outline=SHELF_EDGE, width=P(4))

    # Light cone from the little bulb, top centre
    poly(d, [(512, 110), (170, 928), (854, 928)], fill=(250, 225, 160, 30))
    ell(d, (472, 66, 552, 140), fill=GLOW, outline=INK, width=P(5))
    for ang in (-50, -25, 0, 25, 50):
        line(d, [(512 + 54 * math.sin(math.radians(ang)),
                  103 - 42 * math.cos(math.radians(ang))),
                 (512 + 82 * math.sin(math.radians(ang)),
                  103 - 66 * math.cos(math.radians(ang)))],
             w=5, fill=GLOW)

    # Wall clock: 3:00 sharp
    ell(d, (96, 110, 216, 230), fill=PAPER, outline=INK, width=P(7))
    line(d, [(156, 170), (156, 128)], w=8)
    line(d, [(156, 170), (192, 170)], w=8)
    ell(d, (148, 162, 164, 178), fill=CHERRY)

    # Shelves
    for y in (352, 700, 928):
        box(d, (84, y, 940, y + 22), r=10, fill=SHELF, outline=INK,
            width=P(4))
        line(d, [(96, y + 6), (928, y + 6)], w=4, fill=SHELF_EDGE)

    # --- Top shelf: sleepy jars (the ones who mind their business)
    for (x, c) in ((300, CHERRY), (420, LEAF), (660, CHEESE)):
        box(d, (x, 238, x + 92, 352), r=16, fill=c, outline=INK, width=P(5))
        box(d, (x - 6, 216, x + 98, 244), r=10, fill=PAPER, outline=INK,
            width=P(5))
        line(d, [(x + 22, 292), (x + 40, 292)], w=6)   # closed eyes
        line(d, [(x + 54, 292), (x + 72, 292)], w=6)
        d.arc([P(x + 34), P(300), P(x + 60), P(326)], 20, 160,
              fill=INK, width=P(5))
    box(d, (796, 226, 896, 352), r=16, fill=(58, 110, 84), outline=INK,
        width=P(5))
    box(d, (790, 204, 902, 232), r=10, fill=PAPER, outline=INK, width=P(5))
    line(d, [(822, 292), (840, 292)], w=6)
    line(d, [(854, 292), (872, 292)], w=6)
    for (zx, zy, zs) in ((912, 214, 15), (934, 182, 20), (958, 142, 27)):
        line(d, [(zx, zy), (zx + zs, zy), (zx, zy + zs), (zx + zs, zy + zs)],
             w=5, fill=(160, 200, 210))

    # --- Middle shelf: THE CAKE, pretending to be untouched
    ell(d, (316, 662, 720, 716), fill=PAPER, outline=INK, width=P(6))
    # main body ends at x=566; the pale cut face shows where the
    # slice was taken from
    box(d, (356, 468, 566, 676), r=24, fill=CAKE_SPONGE, outline=INK,
        width=P(7))
    box(d, (356, 468, 566, 546), r=24, fill=CAKE_PINK, outline=INK,
        width=P(7))
    box(d, (356, 588, 566, 628), r=6, fill=CAKE_CREAM)
    poly(d, [(566, 468), (668, 512), (668, 676), (566, 676)],
         fill=CUT_FACE, outline=INK, width=P(7))
    line(d, [(574, 552), (660, 584)], w=9, fill=CAKE_PINK)
    line(d, [(574, 622), (660, 638)], w=9, fill=CAKE_PINK)
    for x in range(382, 520, 42):  # frosting drips
        ell(d, (x, 526, x + 30, 570), fill=CAKE_PINK)
    for (cx, cy) in ((412, 450), (492, 440)):  # cherries left behind
        ell(d, (cx - 25, cy - 25, cx + 25, cy + 25), fill=CHERRY,
            outline=INK, width=P(5))
        ell(d, (cx - 11, cy - 15, cx + 2, cy - 4), fill=(255, 210, 200))
    # one cherry sitting alone on the cut edge
    ell(d, (606, 452, 656, 502), fill=CHERRY, outline=INK, width=P(5))
    ell(d, (620, 462, 633, 473), fill=(255, 210, 200))
    # guilty face: sunglasses, whistling mouth, sweat drop
    box(d, (396, 556, 472, 602), r=16, fill=INK)
    box(d, (486, 556, 562, 602), r=16, fill=INK)
    line(d, [(472, 572), (486, 572)], w=8)
    line(d, [(396, 568), (366, 554)], w=8)
    ell(d, (464, 634, 494, 662), outline=INK, width=P(6))
    # shrugging arm: nothing to see here
    line(d, [(362, 622), (306, 584)], w=13)
    line(d, [(306, 584), (292, 550)], w=11)
    ell(d, (278, 528, 308, 558), fill=CAKE_SPONGE, outline=INK, width=P(5))

    # Crumb trail from the cake toward the milk
    for (cx, cy, r) in ((692, 692, 9), (724, 700, 7), (752, 690, 8)):
        ell(d, (cx - r, cy - r, cx + r, cy + r), fill=CAKE_SPONGE,
            outline=INK, width=P(3))

    # --- The missing slice, peeking out from behind the milk
    poly(d, [(826, 700), (826, 548), (700, 700)], fill=CUT_FACE,
         outline=INK, width=P(7))
    poly(d, [(826, 548), (700, 700), (742, 700), (826, 600)],
         fill=CAKE_PINK)
    line(d, [(820, 632), (736, 700)], w=9, fill=CAKE_PINK)
    eye(d, 792, 642, 16, dx=7, dy=-3)
    ell(d, (750, 668, 778, 692), outline=INK, width=P(6))  # tiny o mouth

    # --- Milk carton, standing guard, looking the other way
    box(d, (824, 492, 936, 700), r=12, fill=PAPER, outline=INK, width=P(7))
    poly(d, [(824, 492), (880, 420), (936, 492)], fill=MILK_BLUE,
         outline=INK, width=P(7))
    box(d, (824, 558, 936, 638), r=6, fill=MILK_BLUE)
    eye(d, 862, 598, 15, dx=-7, dy=-4)
    eye(d, 908, 598, 15, dx=-7, dy=-4)
    line(d, [(870, 662), (900, 662)], w=6)  # flat: seen nothing
    # raised guard hand: halt, nothing happening
    line(d, [(828, 612), (796, 556)], w=13)
    ell(d, (774, 516, 818, 564), fill=PAPER, outline=INK, width=P(5))
    for fx in (784, 797, 810):
        line(d, [(fx, 520), (fx, 498)], w=6)

    # --- Witnesses on the left: cheese pointing, carrot gasping
    poly(d, [(104, 700), (104, 540), (292, 700)], fill=CHEESE,
         outline=INK, width=P(7))
    for (hx, hy, hr) in ((152, 648, 21), (212, 678, 14), (140, 592, 12)):
        ell(d, (hx - hr, hy - hr, hx + hr, hy + hr),
            fill=(176, 132, 16), outline=INK, width=P(4))
    eye(d, 168, 596, 15, dx=7)
    ell(d, (192, 626, 226, 664), fill=INK)  # gasp
    line(d, [(238, 676), (300, 640)], w=13)  # pointing at the cake
    ell(d, (294, 622, 328, 652), fill=CHEESE, outline=INK, width=P(5))

    poly(d, [(238, 700), (276, 500), (314, 700)], fill=CARROT,
         outline=INK, width=P(6))
    for dx in (-28, 0, 28):
        line(d, [(276, 510), (276 + dx, 440)], w=11, fill=LEAF)
    eye(d, 264, 578, 11, dx=5)
    eye(d, 294, 578, 11, dx=5)
    ell(d, (268, 606, 292, 634), fill=INK)

    # --- Bottom shelf: eggs awake, broccoli unimpressed, pizza filming
    box(d, (120, 838, 380, 928), r=14, fill=(196, 164, 128), outline=INK,
        width=P(6))
    for i, ex in enumerate((168, 250, 332)):
        ell(d, (ex - 36, 742, ex + 36, 852), fill=PAPER, outline=INK,
            width=P(6))
        eye(d, ex - 13, 796, 9, dx=4)
        eye(d, ex + 15, 796, 9, dx=4)
        if i == 1:
            ell(d, (ex - 9, 820, ex + 11, 842), fill=INK)
        else:
            line(d, [(ex - 10, 832), (ex + 12, 832)], w=5)

    # broccoli, arms crossed
    box(d, (520, 824, 576, 928), r=14, fill=(120, 160, 90), outline=INK,
        width=P(6))
    for (cx, cy, r) in ((492, 788, 52), (548, 752, 60), (606, 788, 52),
                        (548, 812, 54)):
        ell(d, (cx - r, cy - r, cx + r, cy + r), fill=(70, 120, 60),
            outline=INK, width=P(6))
    eye(d, 528, 796, 11, dx=-5)
    eye(d, 568, 796, 11, dx=-5)
    line(d, [(532, 836), (566, 828)], w=6)
    line(d, [(512, 884), (588, 856)], w=12)
    line(d, [(588, 884), (512, 856)], w=12)

    # leftover pizza in its box, filming the whole thing
    box(d, (686, 852, 922, 928), r=12, fill=(222, 205, 180), outline=INK,
        width=P(6))
    poly(d, [(722, 764), (886, 764), (804, 884)], fill=CHEESE,
         outline=INK, width=P(6))
    box(d, (714, 728, 894, 768), r=18, fill=PIZZA, outline=INK, width=P(6))
    for (cx, cy) in ((758, 798), (850, 798), (804, 848)):
        ell(d, (cx - 15, cy - 15, cx + 15, cy + 15), fill=CHERRY,
            outline=INK, width=P(4))
    eye(d, 784, 792, 11, dx=-5)
    eye(d, 820, 792, 11, dx=-5)
    d.arc([P(786), P(800), P(822), P(830)], 15, 165, fill=INK, width=P(6))
    box(d, (866, 756, 912, 836), r=8, fill=INK)          # phone
    box(d, (874, 766, 904, 818), r=4, fill=(150, 200, 220))
    ell(d, (882, 772, 896, 786), fill=CHERRY)            # REC dot
    line(d, [(852, 820), (872, 804)], w=11)

    return img.resize((W, H), Image.LANCZOS)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    draw().save(os.path.join(out_dir, "entry.png"), "PNG", optimize=True)


if __name__ == "__main__":
    main()
