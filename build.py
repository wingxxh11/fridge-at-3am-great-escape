#!/usr/bin/env python3
"""Candidate A: 'The Great Escape' — food rappelling down a spaghetti rope
past the sleeping milk-carton guard, inside a fridge at 3 a.m.
Drawn with PIL shapes at 2x, downscaled to 1024x1024 for smooth edges.
"""
import math
from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S


def sc(v):
    return int(v * S)


def rgba(hexstr, a=255):
    h = hexstr.lstrip("#")
    return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), a)


# palette
WALL_TOP = "#2b3a55"
WALL_BOT = "#141c2e"
SHELF = "#8fa3c4"
SHELF_D = "#5d6f92"
GLOW = "#ffd98a"
CHEESE = "#f7b731"
CHEESE_D = "#e08e1a"
SAUSAGE = "#c0392b"
SAUSAGE_D = "#922b21"
MILK = "#f4f6fb"
MILK_D = "#c9d4e8"
EGG = "#fdf3d8"
PICKLE = "#58a65c"
PICKLE_D = "#3e7d43"
SPAG = "#f2d492"
INK = "#1d2739"
OLIVE = "#7a9a3d"


def vgrad(img, top, bot):
    d = ImageDraw.Draw(img)
    t, b = rgba(top), rgba(bot)
    for y in range(H):
        f = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(t[i] + (b[i] - t[i]) * f) for i in range(3)) + (255,))


def glow_layer(cx, cy, r, color, max_a=110):
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    steps = 26
    for i in range(steps, 0, -1):
        rr = r * i / steps
        a = int(max_a * (1 - i / steps) ** 1.6)
        d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=rgba(color, a))
    return lay


def face(d, cx, cy, r, mood="happy", look=(0, 0)):
    """Simple readable face: two eyes + mouth. r = face radius px (scaled)."""
    er = max(3, r * 0.13)
    ex = r * 0.38
    ey = cy - r * 0.08
    lx, ly = look
    if mood == "sleep":
        for sgn in (-1, 1):
            x = cx + sgn * ex
            d.arc([x - er * 1.4, ey - er, x + er * 1.4, ey + er * 1.6], 15, 165, fill=rgba(INK), width=sc(3))
    elif mood == "determined":
        for sgn in (-1, 1):
            x = cx + sgn * ex
            d.ellipse([x - er, ey - er, x + er, ey + er], fill=rgba(INK))
            d.line([(x - er * 1.5, ey - er * 2.2 + (er if sgn < 0 else 0)), (x + er * 1.5, ey - er * 2.2 + (0 if sgn < 0 else er))], fill=rgba(INK), width=sc(3))
    elif mood == "wow":
        for sgn in (-1, 1):
            x = cx + sgn * ex
            d.ellipse([x - er * 1.3, ey - er * 1.3, x + er * 1.3, ey + er * 1.3], fill=rgba("#ffffff"))
            d.ellipse([x + lx - er * 0.6, ey + ly - er * 0.6, x + lx + er * 0.6, ey + ly + er * 0.6], fill=rgba(INK))
    else:  # happy
        for sgn in (-1, 1):
            x = cx + sgn * ex
            d.ellipse([x + lx - er, ey + ly - er, x + lx + er, ey + ly + er], fill=rgba(INK))
    my = cy + r * 0.34
    if mood == "sleep":
        d.ellipse([cx - r * 0.10, my, cx + r * 0.10, my + r * 0.16], fill=rgba(INK))
    elif mood == "determined":
        d.line([(cx - r * 0.22, my + r * 0.06), (cx + r * 0.22, my - r * 0.04)], fill=rgba(INK), width=sc(3))
    elif mood == "wow":
        d.ellipse([cx - r * 0.13, my - r * 0.05, cx + r * 0.13, my + r * 0.22], fill=rgba(INK))
    else:
        d.arc([cx - r * 0.3, my - r * 0.22, cx + r * 0.3, my + r * 0.2], 10, 170, fill=rgba(INK), width=sc(3))


def shelf(d, y, x0=70, x1=954):
    d.rounded_rectangle([sc(x0), sc(y), sc(x1), sc(y + 16)], radius=sc(7), fill=rgba(SHELF))
    d.rounded_rectangle([sc(x0), sc(y + 12), sc(x1), sc(y + 22)], radius=sc(5), fill=rgba(SHELF_D))


def clock(d, cx, cy, r):
    d.ellipse([sc(cx - r), sc(cy - r), sc(cx + r), sc(cy + r)], fill=rgba("#eef2fa"), outline=rgba(INK), width=sc(4))
    for ang in range(0, 360, 30):
        a = math.radians(ang)
        d.line([(sc(cx + math.sin(a) * r * 0.8), sc(cy - math.cos(a) * r * 0.8)),
                (sc(cx + math.sin(a) * r * 0.92), sc(cy - math.cos(a) * r * 0.92))], fill=rgba(INK), width=sc(3))
    # 3:00 — hour hand right, minute hand up
    d.line([(sc(cx), sc(cy)), (sc(cx + r * 0.55), sc(cy))], fill=rgba(INK), width=sc(6))
    d.line([(sc(cx), sc(cy)), (sc(cx), sc(cy - r * 0.75))], fill=rgba(INK), width=sc(4))
    d.ellipse([sc(cx - 4), sc(cy - 4), sc(cx + 4), sc(cy + 4)], fill=rgba("#c0392b"))


def jar(d, x, y, w, h, body="#bfe3c8", lid="#c0392b"):
    d.rounded_rectangle([sc(x), sc(y), sc(x + w), sc(y + h)], radius=sc(14), fill=rgba(body, 235), outline=rgba(INK), width=sc(4))
    d.rounded_rectangle([sc(x - 4), sc(y - 16), sc(x + w + 4), sc(y + 6)], radius=sc(8), fill=rgba(lid), outline=rgba(INK), width=sc(4))


def cheese_wedge(d, cx, cy, s, mood="determined"):
    # wedge: triangle with rounded corners + holes
    pts = [(cx - s, cy + s * 0.55), (cx + s, cy + s * 0.55), (cx + s * 0.15, cy - s * 0.85)]
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=rgba(CHEESE), outline=rgba(INK))
    for (hx, hy, hr) in [(-0.45, 0.25, 0.16), (0.35, 0.1, 0.12), (0.05, 0.38, 0.09)]:
        d.ellipse([sc(cx + hx * s - hr * s), sc(cy + hy * s - hr * s), sc(cx + hx * s + hr * s), sc(cy + hy * s + hr * s)],
                  fill=rgba(CHEESE_D), outline=rgba(INK), width=sc(2))
    face(d, sc(cx), sc(cy - s * 0.08), sc(s * 0.42), mood)


def sausage(d, cx, cy, s, mood="wow"):
    d.rounded_rectangle([sc(cx - s * 0.42), sc(cy - s), sc(cx + s * 0.42), sc(cy + s)], radius=sc(s * 0.42),
                        fill=rgba(SAUSAGE), outline=rgba(INK), width=sc(4))
    d.line([(sc(cx - s * 0.42), sc(cy - s * 0.55)), (sc(cx + s * 0.42), sc(cy - s * 0.55))], fill=rgba(SAUSAGE_D), width=sc(3))
    face(d, sc(cx), sc(cy - s * 0.25), sc(s * 0.4), mood)


def milk_carton(d, cx, cy, w, h, mood="sleep", tilt=0):
    lay = Image.new("RGBA", (sc(w * 2), sc(h * 2)), (0, 0, 0, 0))
    ld = ImageDraw.Draw(lay)
    x0, y0 = sc(w * 0.5), sc(h * 0.5)
    # body
    ld.rounded_rectangle([x0, y0 + sc(h * 0.18), x0 + sc(w), y0 + sc(h)], radius=sc(8), fill=rgba(MILK), outline=rgba(INK), width=sc(4))
    # gable top
    ld.polygon([(x0, y0 + sc(h * 0.18)), (x0 + sc(w * 0.5), y0), (x0 + sc(w), y0 + sc(h * 0.18))], fill=rgba(MILK_D), outline=rgba(INK))
    ld.rectangle([x0 + sc(w * 0.38), y0 - sc(6), x0 + sc(w * 0.62), y0 + sc(h * 0.05)], fill=rgba("#3f6fb5"), outline=rgba(INK), width=sc(3))
    # label band
    ld.rectangle([x0 + sc(6), y0 + sc(h * 0.62), x0 + sc(w - 6), y0 + sc(h * 0.78)], fill=rgba("#3f6fb5"))
    face(ld, x0 + sc(w * 0.5), y0 + sc(h * 0.42), sc(w * 0.3), mood)
    if tilt:
        lay = lay.rotate(tilt, resample=Image.BICUBIC, center=(x0 + sc(w * 0.5), y0 + sc(h)))
    return lay, (sc(cx) - x0 - sc(w * 0.5), sc(cy) - y0 - sc(h))


def egg(d, cx, cy, s, mood="happy", look=(0, 0)):
    d.ellipse([sc(cx - s * 0.62), sc(cy - s), sc(cx + s * 0.62), sc(cy + s)], fill=rgba(EGG), outline=rgba(INK), width=sc(4))
    face(d, sc(cx), sc(cy - s * 0.1), sc(s * 0.45), mood, look=(sc(look[0]), sc(look[1])))


def pickle(d, cx, cy, s, mood="happy"):
    d.rounded_rectangle([sc(cx - s * 0.4), sc(cy - s), sc(cx + s * 0.4), sc(cy + s)], radius=sc(s * 0.4),
                        fill=rgba(PICKLE), outline=rgba(INK), width=sc(4))
    for (bx, by) in [(-0.15, -0.5), (0.18, -0.1), (-0.1, 0.45)]:
        d.ellipse([sc(cx + bx * s - 4), sc(cy + by * s - 4), sc(cx + bx * s + 4), sc(cy + by * s + 4)], fill=rgba(PICKLE_D))
    face(d, sc(cx), sc(cy - s * 0.3), sc(s * 0.38), mood)


def main():
    img = Image.new("RGBA", (W, H), rgba(WALL_BOT))
    vgrad(img, WALL_TOP, WALL_BOT)
    d = ImageDraw.Draw(img)

    # fridge door frame (light leak edges)
    d.rectangle([0, 0, W, sc(26)], fill=rgba("#0d1424"))
    d.rectangle([0, 0, sc(26), H], fill=rgba("#0d1424"))
    d.rectangle([sc(998), 0, W, H], fill=rgba("#0d1424"))

    # shelves
    shelf(d, 300)
    shelf(d, 600)
    shelf(d, 880)

    # bulb + glow top-left
    img.alpha_composite(glow_layer(sc(150), sc(120), sc(430), GLOW, 120))
    d = ImageDraw.Draw(img)
    d.line([(sc(150), sc(26)), (sc(150), sc(78))], fill=rgba(INK), width=sc(5))
    d.ellipse([sc(118), sc(78), sc(182), sc(150)], fill=rgba("#ffe9a8"), outline=rgba(INK), width=sc(4))
    d.rectangle([sc(140), sc(66), sc(160), sc(84)], fill=rgba("#8a93a6"), outline=rgba(INK), width=sc(3))

    # clock 3:00 top-right
    clock(d, 880, 130, 62)

    # background food silhouettes on shelves (dim, context)
    jar(d, 120, 210, 86, 90, body="#9fb8d8", lid="#5d6f92")
    jar(d, 230, 222, 70, 78, body="#a8c8a0", lid="#5d6f92")
    jar(d, 800, 505, 80, 95, body="#d8b8a0", lid="#5d6f92")
    jar(d, 140, 510, 76, 90, body="#b0a8d8", lid="#5d6f92")

    # anchor jar on top shelf (right), lid open beside it
    jar(d, 700, 196, 110, 104, body="#bfe3c8", lid="#c0392b")
    d.ellipse([sc(828), sc(282), sc(892), sc(306)], fill=rgba("#c0392b"), outline=rgba(INK), width=sc(4))

    # spaghetti rope: wavy thick line from anchor jar down-left to middle shelf
    rope_pts = []
    x0, y0, x1, y1 = 730, 250, 470, 600
    for i in range(41):
        t = i / 40
        x = x0 + (x1 - x0) * t + math.sin(t * 9) * 10 * (1 - t)
        y = y0 + (y1 - y0) * t
        rope_pts.append((sc(x), sc(y)))
    d.line(rope_pts, fill=rgba(INK), width=sc(13))
    d.line(rope_pts, fill=rgba(SPAG), width=sc(8))
    # knot at anchor
    d.ellipse([sc(714), sc(232), sc(748), sc(266)], fill=rgba(SPAG), outline=rgba(INK), width=sc(3))

    # cheese climber on rope (upper), gripping with arms up
    chx, chy = 640, 350
    d.line([(sc(chx - 30), sc(chy - 40)), (sc(chx - 52), sc(chy - 92))], fill=rgba(INK), width=sc(9))
    d.line([(sc(chx + 26), sc(chy - 44)), (sc(chx + 34), sc(chy - 96))], fill=rgba(INK), width=sc(9))
    cheese_wedge(d, chx, chy, 78, "determined")
    # olive backpack
    d.ellipse([sc(chx + 52), sc(chy + 8), sc(chx + 92), sc(chy + 52)], fill=rgba(OLIVE), outline=rgba(INK), width=sc(3))
    d.ellipse([sc(chx + 66), sc(chy + 22), sc(chx + 78), sc(chy + 34)], fill=rgba("#c0392b"))
    # legs kicking
    d.line([(sc(chx - 26), sc(chy + 42)), (sc(chx - 48), sc(chy + 74))], fill=rgba(INK), width=sc(9))
    d.line([(sc(chx + 24), sc(chy + 42)), (sc(chx + 40), sc(chy + 70))], fill=rgba(INK), width=sc(9))

    # sausage climber below on rope
    sx, sy = 545, 505
    d.line([(sc(sx - 18), sc(sy - 70)), (sc(sx - 30), sc(sy - 118))], fill=rgba(INK), width=sc(9))
    d.line([(sc(sx + 18), sc(sy - 70)), (sc(sx + 26), sc(sy - 116))], fill=rgba(INK), width=sc(9))
    sausage(d, sx, sy, 72, "wow")
    d.line([(sc(sx - 16), sc(sy + 70)), (sc(sx - 34), sc(sy + 100))], fill=rgba(INK), width=sc(9))
    d.line([(sc(sx + 16), sc(sy + 70)), (sc(sx + 30), sc(sy + 98))], fill=rgba(INK), width=sc(9))

    # egg lookout on top shelf edge waving, pickle gripping the rope knot
    egg(d, 470, 252, 52, "happy", look=(4, 2))
    d.line([(sc(502), sc(240)), (sc(532), sc(206))], fill=rgba(INK), width=sc(8))  # waving arm
    d.ellipse([sc(526), sc(198), sc(542), sc(214)], fill=rgba(EGG), outline=rgba(INK), width=sc(3))
    pickle(d, 660, 240, 58, "happy")
    d.line([(sc(682), sc(252)), (sc(720), sc(250))], fill=rgba(INK), width=sc(9))  # arm to knot
    d.ellipse([sc(714), sc(242), sc(730), sc(258)], fill=rgba(PICKLE), outline=rgba(INK), width=sc(3))

    # sleeping milk guard, bottom shelf right, tilted in a chair
    d.rounded_rectangle([sc(690), sc(806), sc(830), sc(880)], radius=sc(10), fill=rgba("#6b4a2f"), outline=rgba(INK), width=sc(4))
    lay, pos = milk_carton(d, 760, 880, 120, 190, mood="sleep", tilt=14)
    img.alpha_composite(lay, pos)
    d = ImageDraw.Draw(img)
    # guard cap on floor + dropped flashlight (small, beam pooling on shelf)
    d.polygon([(sc(636), sc(884)), (sc(700), sc(884)), (sc(668), sc(856))], fill=rgba("#3f6fb5"), outline=rgba(INK))
    d.ellipse([sc(478), sc(858), sc(606), sc(884)], fill=rgba("#ffe9a8", 110))
    d.rounded_rectangle([sc(600), sc(858), sc(640), sc(884)], radius=sc(6), fill=rgba("#c0392b"), outline=rgba(INK), width=sc(3))
    d.rectangle([sc(596), sc(862), sc(604), sc(880)], fill=rgba("#ffe9a8"), outline=rgba(INK), width=sc(2))
    # escape goal: fridge door cracked open at bottom-left, warm light spilling in
    d.polygon([(sc(26), sc(620)), (sc(150), sc(700)), (sc(150), sc(880)), (sc(26), sc(880))], fill=rgba("#ffdf9e", 150))
    d.line([(sc(150), sc(700)), (sc(150), sc(880))], fill=rgba(INK), width=sc(5))
    d.line([(sc(26), sc(620)), (sc(150), sc(700))], fill=rgba(INK), width=sc(5))
    d.ellipse([sc(128), sc(776), sc(146), sc(794)], fill=rgba(INK))  # door handle
    d.polygon([(sc(150), sc(880)), (sc(430), sc(880)), (sc(300), sc(820))], fill=rgba("#ffdf9e", 45))
    # cracker landing pad where the rope ends on the middle shelf
    d.rounded_rectangle([sc(430), sc(578), sc(512), sc(600)], radius=sc(6), fill=rgba("#e3b96a"), outline=rgba(INK), width=sc(3))
    for (hx, hy) in [(448, 589), (472, 589), (496, 589)]:
        d.ellipse([sc(hx - 3), sc(hy - 3), sc(hx + 3), sc(hy + 3)], fill=rgba("#b98a3e"))
    # Zzz as soft circles rising (no text)
    for (zx, zy, zr, za) in [(856, 700, 10, 200), (880, 662, 15, 160), (910, 616, 21, 120)]:
        d.ellipse([sc(zx - zr), sc(zy - zr), sc(zx + zr), sc(zy + zr)], outline=rgba("#cfe0ff", za), width=sc(4))

    # cold mist at bottom
    mist = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    md = ImageDraw.Draw(mist)
    for (mx, my, mw) in [(200, 940, 260), (520, 960, 320), (820, 945, 240)]:
        md.ellipse([sc(mx - mw // 2), sc(my - 26), sc(mx + mw // 2), sc(my + 26)], fill=(200, 220, 255, 46))
    img.alpha_composite(mist.filter(ImageFilter.GaussianBlur(sc(10))))

    # vignette
    vig = Image.new("L", (W, H), 0)
    vd = ImageDraw.Draw(vig)
    vd.ellipse([sc(-160), sc(-160), sc(1184), sc(1184)], fill=255)
    vig = vig.filter(ImageFilter.GaussianBlur(sc(120)))
    dark = Image.new("RGBA", (W, H), (4, 8, 18, 255))
    img = Image.composite(img, dark, vig)

    out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    out.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
