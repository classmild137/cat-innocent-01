#!/usr/bin/env python3
"""Draw the entry: a saintly cat, and the goldfish tail giving it away.

One frame, one clue. The cat sits centre-left in a prayer pose, eyes
serenely shut, a gold halo floating over its ears — tilted, just a
little, the way halos get when they are worn as an alibi. Its mouth is
a small contented line. Sticking out of that mouth, far too big to
miss and far too big to explain, is the forked orange tail of a
goldfish.

To the right, on a little stand, sits the rest of the story: a round
fishbowl, still full of blue water, with no fish in it. A short trail
of wet pawprints crosses the floor from the bowl to the cat. Nobody
needs a caption. The alibi and the evidence are in the same glance,
which is the whole joke, and it reads at thumbnail size because every
shape is big, flat and outlined: teal wall, cream-and-ginger cat, gold
halo, red-orange tail, blue bowl.

Drawn deterministically with PIL at 2x and downscaled to 1024x1024, so
edges stay smooth and two runs write byte-identical files. Flat colour
keeps the PNG small, which also helps the size tie-break.
"""

from PIL import Image, ImageDraw

S = 2  # supersample factor; final image is 1024x1024


def P(*pts):
    return [(x * S, y * S) for x, y in pts]


def B(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


INK = (43, 32, 54)        # deep plum outline
WALL = (38, 128, 133)     # teal
WALL_D = (30, 105, 112)
FLOOR = (240, 201, 150)   # warm boards
FLOOR_D = (222, 178, 124)
RUG = (196, 74, 92)       # raspberry rug
RUG_D = (170, 58, 78)
CREAM = (255, 243, 222)
GINGER = (242, 140, 56)
GINGER_D = (214, 105, 38)
PINK = (244, 150, 160)
GOLD = (255, 205, 66)
GOLD_D = (232, 168, 32)
FISH = (240, 84, 44)      # goldfish red-orange
FISH_D = (205, 58, 30)
WATER = (110, 200, 235)
GLASS = (205, 240, 250)
WET = (90, 170, 205)


def render(path):
    img = Image.new("RGB", (1024 * S, 1024 * S), WALL)
    d = ImageDraw.Draw(img, "RGBA")
    w = 9 * S  # main outline width

    # --- room -------------------------------------------------------
    d.rectangle(B(0, 720, 1024, 1024), fill=FLOOR)
    for y in (790, 865, 945):
        d.line(P((0, y), (1024, y)), fill=FLOOR_D, width=5 * S)
    d.rectangle(B(0, 706, 1024, 726), fill=WALL_D)
    # soft wall spots, kept quiet behind the gag
    for cx, cy, r in ((120, 150, 46), (905, 120, 58), (845, 300, 34),
                      (95, 430, 30), (520, 105, 26)):
        d.ellipse(B(cx - r, cy - r, cx + r, cy + r), fill=WALL_D)
    # rug under the cat
    d.ellipse(B(70, 800, 700, 985), fill=RUG, outline=INK, width=w)
    d.ellipse(B(125, 832, 645, 955), outline=RUG_D, width=8 * S)

    # --- empty fishbowl on a stand (right) --------------------------
    # stand
    d.polygon(P((795, 700), (925, 700), (905, 905), (815, 905)),
              fill=(120, 76, 52), outline=INK, width=w)
    d.rectangle(B(765, 678, 955, 712), fill=(150, 98, 64),
                outline=INK, width=w)
    # bowl: big round glass, blue water, conspicuously no fish
    d.ellipse(B(712, 395, 1008, 695), fill=GLASS, outline=INK, width=w)
    # water, clipped by drawing a chord-ish blob inside the bowl
    d.pieslice(B(728, 412, 992, 680), start=18, end=162, fill=WATER)
    d.ellipse(B(742, 478, 978, 545), fill=WATER)
    d.rectangle(B(742, 508, 978, 560), fill=WATER)
    d.ellipse(B(712, 395, 1008, 695), outline=INK, width=w)
    # rim
    d.ellipse(B(768, 382, 952, 442), fill=GLASS, outline=INK, width=w)
    d.ellipse(B(792, 396, 928, 428), fill=WATER, outline=INK, width=5 * S)
    # gravel + a little plant, still no fish
    for cx, cy, r in ((800, 648, 20), (855, 662, 24), (912, 648, 20),
                      (828, 630, 15), (888, 628, 15)):
        d.ellipse(B(cx - r, cy - r, cx + r, cy + r), fill=(238, 190, 110),
                  outline=INK, width=4 * S)
    d.line(P((905, 645), (888, 560), (905, 500)), fill=(52, 160, 90),
           width=11 * S)
    d.line(P((905, 645), (930, 565), (922, 515)), fill=(52, 160, 90),
           width=11 * S)
    # glass shine
    d.arc(B(748, 435, 860, 600), start=105, end=165, fill=(255, 255, 255),
          width=13 * S)
    # two bubbles rising where a fish used to be
    for cx, cy, r in ((825, 500, 13), (850, 462, 9)):
        d.ellipse(B(cx - r, cy - r, cx + r, cy + r),
                  outline=(255, 255, 255), width=5 * S)

    # --- wet pawprints: bowl -> cat ---------------------------------
    def paw(cx, cy, scale, flip=1):
        d.ellipse(B(cx - 17 * scale, cy - 13 * scale,
                    cx + 17 * scale, cy + 13 * scale), fill=WET)
        for dx, dy in ((-20, -18), (-7, -24), (7, -24), (20, -18)):
            r = 7.5 * scale
            d.ellipse(B(cx + dx * scale * flip - r, cy + dy * scale - r,
                        cx + dx * scale * flip + r, cy + dy * scale + r),
                      fill=WET)

    paw(745, 945, 1.15)
    paw(655, 905, 1.05, flip=-1)
    paw(575, 950, 0.95)

    # --- the cat -----------------------------------------------------
    # tail curled around the base, tip flicking up at the left
    d.arc(B(105, 640, 520, 955), start=55, end=215, fill=GINGER,
          width=58 * S)
    d.arc(B(105, 640, 520, 955), start=55, end=215, fill=INK, width=4 * S)
    d.ellipse(B(118, 742, 196, 830), fill=GINGER_D, outline=INK, width=w)

    # body: a plump seated pear
    d.ellipse(B(195, 470, 575, 925), fill=CREAM, outline=INK, width=w)
    # ginger saddle over the back (left side)
    d.pieslice(B(195, 470, 575, 925), start=95, end=205, fill=GINGER)
    d.ellipse(B(195, 470, 575, 925), outline=INK, width=w)
    # belly
    d.ellipse(B(285, 600, 505, 905), fill=(255, 250, 238))
    # haunches + neat front feet together
    d.ellipse(B(205, 770, 360, 925), fill=CREAM, outline=INK, width=w)
    d.ellipse(B(425, 770, 575, 925), fill=CREAM, outline=INK, width=w)
    for fx in (330, 390, 450):
        d.line(P((fx, 875), (fx, 912)), fill=INK, width=6 * S)

    # prayer paws pressed together at the chest: the alibi pose
    d.ellipse(B(330, 540, 402, 735), fill=CREAM, outline=INK, width=w)
    d.ellipse(B(388, 540, 460, 735), fill=CREAM, outline=INK, width=w)
    d.line(P((395, 555), (395, 715)), fill=INK, width=6 * S)
    for fy in (590, 630):
        d.line(P((352, fy), (380, fy + 10)), fill=INK, width=5 * S)
        d.line(P((438, fy), (410, fy + 10)), fill=INK, width=5 * S)

    # head
    # ears first, behind the skull
    d.polygon(P((238, 300), (252, 128), (385, 225)), fill=GINGER,
              outline=INK, width=w)
    d.polygon(P((552, 300), (538, 128), (405, 225)), fill=GINGER,
              outline=INK, width=w)
    d.polygon(P((272, 272), (282, 178), (350, 232)), fill=PINK)
    d.polygon(P((518, 272), (508, 178), (440, 232)), fill=PINK)
    d.ellipse(B(215, 205, 575, 565), fill=CREAM, outline=INK, width=w)
    # ginger cap + forehead stripes
    d.pieslice(B(215, 205, 575, 565), start=180, end=360, fill=GINGER)
    d.ellipse(B(215, 205, 575, 565), outline=INK, width=w)
    for x0, x1 in ((330, 322), (395, 395), (460, 468)):
        d.line(P((x0, 232), (x1, 300)), fill=GINGER_D, width=15 * S)
    # muzzle
    d.ellipse(B(305, 420, 485, 545), fill=(255, 250, 238))

    # serenely shut eyes: two calm arcs, brows up in innocence
    d.arc(B(268, 345, 368, 425), start=15, end=165, fill=INK, width=11 * S)
    d.arc(B(422, 345, 522, 425), start=15, end=165, fill=INK, width=11 * S)
    d.arc(B(278, 318, 358, 368), start=200, end=340, fill=INK, width=7 * S)
    d.arc(B(432, 318, 512, 368), start=200, end=340, fill=INK, width=7 * S)
    # blush
    d.ellipse(B(258, 440, 330, 482), fill=PINK)
    d.ellipse(B(462, 440, 534, 482), fill=PINK)
    # nose
    d.polygon(P((372, 448), (418, 448), (395, 478)), fill=(226, 92, 110),
              outline=INK, width=5 * S)

    # THE CLUE: a goldfish tail sticking out of the mouth.
    # Drawn before the mouth line so the lips close over its base.
    # forked tail fin, big and red-orange, angled up-right
    d.polygon(P((420, 490), (580, 382), (540, 498), (595, 605),
                (428, 530)), fill=FISH, outline=INK, width=w)
    # fin rays
    for tx, ty in ((562, 412), (538, 498), (572, 572)):
        d.line(P((445, 508), (tx, ty)), fill=FISH_D, width=8 * S)
    # a sliver of fish body at the lips
    d.ellipse(B(398, 478, 470, 540), fill=FISH, outline=INK, width=6 * S)
    # small contented mouth closing over it
    d.arc(B(355, 468, 435, 528), start=20, end=150, fill=INK, width=9 * S)
    d.line(P((395, 478), (395, 500)), fill=INK, width=7 * S)

    # whiskers, unbothered
    for y0, y1 in ((462, 448), (492, 492), (520, 538)):
        d.line(P((300, y0), (168, y1)), fill=INK, width=6 * S)
    for y0, y1 in ((462, 440), (492, 486)):
        d.line(P((492, y0), (620, y1 - 18)), fill=INK, width=6 * S)

    # halo, floating and slightly crooked: innocence, worn as costume
    halo = Image.new("RGBA", (420 * S, 150 * S), (0, 0, 0, 0))
    hd = ImageDraw.Draw(halo)
    hd.ellipse(B(18, 30, 402, 122), outline=GOLD, width=26 * S)
    hd.ellipse(B(18, 30, 402, 122), outline=GOLD_D, width=5 * S)
    halo = halo.rotate(9, resample=Image.BICUBIC, expand=True)
    img.paste(halo, (185 * S, 28 * S), halo)
    # halo sparkles
    for cx, cy in ((205, 95), (600, 70), (545, 150)):
        d.line(P((cx - 20, cy), (cx + 20, cy)), fill=GOLD, width=8 * S)
        d.line(P((cx, cy - 20), (cx, cy + 20)), fill=GOLD, width=8 * S)

    img = img.resize((1024, 1024), Image.LANCZOS)
    # Flat shapes quantize cleanly; a smaller file also wins size ties.
    img = img.quantize(colors=256, method=Image.MEDIANCUT)
    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    print(render("entry.png"))
