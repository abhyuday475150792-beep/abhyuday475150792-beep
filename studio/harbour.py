"""A mountain, a broadcast tower and the coast road under a ringed moon."""

from functools import cache
from math import cos, sin, sqrt
from random import Random

from PIL import Image

from pixels import (BLUE, DEEP, GOLD, INK, ORANGE, PINK, RED, TAU, WHITE,
                    Pen, mix, ramp)

WIDTH, HEIGHT = 512, 208
SUN = 393, 69


def evening(p):
    # A Six Eyes moon over a Hollow Purple blue hour.
    stops = [(0, "#050817"), (23, "#0e1748"), (42, "#1c2478"), (59, "#34309f"),
             (77, "#573bb8"), (92, "#7f4fce"), (110, "#b77ee8")]
    disk = [(19, "#ffffff"), (46, "#e9f8ff"), (76, "#b6e9ff"), (106, "#8d9cff")]
    sx, sy = SUN
    for y in range(121):
        colour = ramp(stops, y // 3 * 3)
        p.line(colour, 0,y, WIDTH,y)
        for radius, strength in [(123, .075), (104, .10), (89, .15), (75, .21), (65, .31),
                                 (56, .45), (52, .68), (49, 1)]:
            if abs(y-sy) <= radius:
                half = round(sqrt(radius*radius-(y-sy)**2))
                light = ramp(disk, y // 4 * 4)
                p.line(mix(colour, light if radius <= 52 else "#7f6bff", strength),
                       sx-half,y, sx+half,y)


def galaxy(p):
    # Two dusty spiral arms, tilted towards the mountain in both crops.
    rng = Random(72)
    for sign in (-1, 1):
        for i in range(560):
            r = 42 * rng.random() ** 1.4
            a = r * .112 + rng.uniform(-.35, .35)
            dx = sign * r * cos(a) + rng.gauss(0, 2)
            dy = sign * r * sin(a) + rng.gauss(0, 3)
            colour = rng.choice(["#493b9f", "#785ece", "#42379a", "#31307c"])
            if r < 12:
                colour = rng.choice(["#9e8fff", "#7776e7", "#c4caff"])
            p.dot(colour, 217+round(dx), 26+round(.36*dy-.33*dx))
    p.oval("#b4d5ff", 217,26, 4,1)
    p.star(WHITE, 217,26, 2)

    # Hide the rear half of the rings behind the moon.
    sx, sy = SUN
    for radius, colour in [(80, "#9184ed"), (75, "#b8baff"), (73, "#e2f7ff")]:
        for i in range(600):
            a = TAU*i/600
            dx = round(radius*cos(a))
            dy = round(-.25*radius*sin(a) - .62*dx)
            inside = dx*dx + dy*dy < 49**2
            if inside and i >= 300:
                continue
            if inside:
                p.dot("#7388dc", sx+dx, sy+dy+1)
            p.dot(colour, sx+dx, sy+dy)


def cloud(p, x, y, forms, colours, seed):
    """Each cloud bank has its own silhouette and a broken, sunlit rim."""
    rng = Random(seed)
    length = max(cx+rx for cx, rx, ry in forms)
    heights = [0] * (length + 1)
    for cx, rx, ry in forms:
        for dx in range(-rx, rx + 1):
            i = cx+dx
            if i >= 0:
                height = round(ry * sqrt(max(0, 1 - (dx/rx)**2)))
                heights[i] = max(height, heights[i])
    noise = 0
    for i, h in enumerate(heights):
        if not h:
            continue
        if i % 3 == 0:
            noise = rng.choice([0, 0, 0, 1, 1, -1])
        h = max(1, h + noise)
        top = y-h
        shade = max(1, round(h*.20+sin(i*.36)*1.5))
        p.line(colours[0], x+i,top, x+i,y)
        if h > shade:
            p.line(colours[1], x+i,top+shade, x+i,y)
        if h > 5:
            p.line(colours[2], x+i,top+round(h*.48), x+i,y)
        if h > 12 and i % 3:
            p.dot(colours[1], x+i, y-2-rng.randrange(2))
    for _ in range(length//6):
        i = rng.randrange(length)
        dy = rng.choice([-1, 0, 1, 2, 4])
        p.line(rng.choice(colours[1:]), x+i-5,y+dy, x+i+rng.randrange(3,16),y+dy)


def clouds(p):
    far = ("#e2d4ff", "#9d7dff", "#6a4fd4")
    middle = ("#c6b8ff", "#7d6bf0", "#4b3cb4")
    near = ("#8b9cf4", "#555ccc", "#2a2c7c")
    cloud(p, -24, 75, [(16,27,36), (46,20,20), (63,20,12), (84,22,7),
                       (103,15,3)], near, 15)
    cloud(p, 49, 85, [(12,13,2),(38,21,4),(62,15,9),(83,26,5),
                      (108,15,2)], middle, 28)
    cloud(p, 229, 77, [(17,17,4),(37,14,9),(58,21,13),(89,19,22),
                       (110,9,11),(127,17,5),(155,9,2)], middle, 145)
    cloud(p, 267, 55, [(10,10,2),(28,14,5),(44,9,7),(57,10,5),(71,8,2)], near, 2)
    cloud(p, 440, 46, [(16,14,3),(36,12,6),(47,9,11),(69,17,19),
                       (84,22,31)], near, 5)
    cloud(p, 410, 71, [(23,17,3),(44,18,7),(65,11,14),(84,26,17),
                       (105,17,25)], middle, 6)
    cloud(p, 326, 88, [(18,17,4),(45,12,3),(65,15,2),(92,27,5),
                       (119,18,9),(150,21,8)], far, 10)
    rng = Random(183)
    for _ in range(67):
        y = rng.randint(34, 92)
        x = rng.randint(0, WIDTH)
        if (x-393)**2 + (y-69)**2 < 49**2:
            continue
        c = "#6f63e8" if y < 49 else ("#a67bff" if y < 66 else "#d9a6ff")
        p.line(c, x,y, x+rng.randint(3,28),y)
    for x,y,w in [(347,58,22), (341,60,52), (382,63,18), (397,69,53), (356,73,60),
                  (364,74,38), (413,76,19), (371,80,65), (334,82,49)]:
        p.line("#8f6bff", x,y, x+w,y)


def mountain(p):
    # Indigo ridge with snow-white caps that echo Gojo's hair.
    p.poly("#3f3a9c", 0,94, 67,82, 102,93, 130,87, 140,86, 159,81, 170,76,
           181,72, 198,63, 206,63, 210,65, 214,65, 232,76, 257,85, 274,88,
           286,92, 341,78, 389,95, 429,86, 470,91, 512,79, 512,120, 0,120)
    p.poly("#7d6ef0", 199,64, 211,66, 233,77, 257,85, 277,89, 302,99, 248,94,
           220,83, 232,90, 205,76, 202,74)
    p.poly("#24256a", 68,99, 127,89, 149,84, 175,76, 198,64, 193,71, 186,79,
           195,73, 193,80, 203,73, 209,87, 228,87, 244,101, 222,110, 74,110)
    p.poly("#c9c2ff", 161,81, 182,72, 198,63, 205,63, 208,65, 214,65,
           233,77, 243,81, 227,78, 231,79, 215,73, 223,80, 210,73, 211,78,
           204,72, 203,75, 201,70, 196,75, 196,71, 180,80, 186,74, 174,78)
    p.poly("#f2f8ff", 187,70, 198,63, 205,63, 208,65, 214,65, 226,73, 211,68,
           216,72, 205,67, 201,68, 202,65, 195,69, 197,66)
    p.poly("#8b7ce0", 163,81, 184,71, 195,67, 188,73, 198,69, 194,74, 182,79,
           188,74, 179,78, 182,76)
    p.line("#3f3a9c", 194,73, 175,83, 165,85)
    p.line("#3f3a9c", 193,77, 181,84)
    p.line("#3f3a9c", 169,83, 131,91)
    p.line("#a99aff", 216,75, 232,83)
    p.line("#a99aff", 243,82, 260,87)
    rng = Random(29)
    for layer, base in enumerate([95, 103]):
        colour = ["#25225f", "#1b1c4a"][layer]
        pts = []
        for x in range(0, WIDTH+10, 5):
            y = round(base + sin(x/25)*4 + sin(x/10)*2 + rng.randint(-2,2))
            pts.extend((x,y))
        p.poly(colour, *pts, WIDTH,122, 0,122)


def skyline(p, width, base, scale, seed, palette, lights):
    rng = Random(seed)
    x = -3
    while x < width:
        width_px = rng.randint(5,16) * scale
        h = round((rng.randint(7,23) + 8*sin(x/39) + 3*sin(x/12))*scale)
        y = base-max(h, 4)
        side, front, edge = rng.choice(palette)
        p.box(front, x,y, x+width_px,base)
        p.box(side, x,y, x+width_px//3,base)
        p.line(edge, x+width_px,y, x+width_px,base)
        if rng.random() < .53:
            p.box(front, x+2,y-3, x+width_px-3,y)
            if rng.random() < .65:
                p.line(side, x+2,y, x+2,y-rng.randint(4,10))
        dx, dy = rng.choice([(3,3), (4,2), (3,4)])
        for v in range(y+2, base, dy):
            for u in range(x+1, x+width_px-1, dx):
                if rng.random() < .45:
                    p.line(rng.choice(lights), u,v, u+1,v)
        x += width_px+rng.randint(0,3)


def tower(p):
    # The aerial and observation decks are drawn separately from the lattice.
    p.line(DEEP, 0,1, 0,35, w=2)
    p.line(RED, 0,3, 0,26)
    for y in [4, 9, 14, 20]:
        p.line(WHITE, 0,y, 0,y+2)
    p.poly("#2c2a7c", -1,21, 2,21, 5,45, 14,72, 8,72, 0,45, -8,72, -14,72, -5,45)
    for i in [-1, 1]:
        p.line("#4f8cff", i,23, 3*i,40, 7*i,55, 14*i,70, w=2)
        p.line("#c9f4ff", i,24, 4*i,40, 8*i,54, 15*i,70)
        p.line("#a78bff", i*4,45, -i*6,51, i*9,57, -i*10,63)
        p.line("#7a6bff", i*2,29, -i*3,34, i*4,39)
        p.line(WHITE, i*3,35, i*4,40, w=2)
    p.line("#7d76ff", -7,52, 7,52, w=2)
    for w, y in [(3,22),(7,40),(10,56)]:
        p.box(DEEP, -w,y, w,y+3)
        p.line("#8b6bff", -w,y, w,y)
        p.line(WHITE, 1-w,y+1, w-1,y+1)
        p.dot("#cbb4ff", w,y+2)


@cache
def background():
    scene = Image.new("RGB", (WIDTH, HEIGHT), INK)
    p = Pen(scene)
    evening(p)
    galaxy(p)
    clouds(p)
    mountain(p)
    skyline(p, WIDTH, 115, 1, 132,
            [("#2a2a78", "#3d3a9c", "#7f6be0"), ("#33308a", "#3f3a9e", "#8a70e8")],
            ["#8fe4ff","#b7a0ff","#7b8cff","#e5d4ff"])
    tower(p.at(288, 41))
    skyline(p, WIDTH, 119, 1, 291,
            [("#0f1440", "#1c2060", "#4a4bb0"), ("#141848", "#2a2878", "#6c4fc0"),
             ("#11143c", "#1f1e5c", "#7b4fd0")],
            ["#7f9cff","#b48cff","#66d9ff","#ff5c7a","#5fe7ff"])
    for x,y,w in [(0,60,16),(18,75,18),(25,71,9),(41,66,15),(58,80,10),
                  (77,77,12),(122,85,14),(130,79,10),(225,88,12),(254,82,14),
                  (307,85,11),(441,81,8),(465,72,19),(491,56,15),(504,69,12)]:
        b = p.at(x,y)
        h = 118-y
        b.box("#0c1032", 0,0, w,h)
        b.box("#24205e", w-4,0, w,h)
        b.line("#5fe7ff", w,0, w,h)
        b.line("#a99cff", 1,0, w,0)
        b.line("#1a1a4c", 3,0, 3,-5)
        if x % 2:
            b.box("#1f1d5a", 1,-3, w-4,0)
        rng = Random(x)
        for j in range(3,h-1,3):
            for i in range(2,w,3):
                if rng.random() < .68:
                    b.line(rng.choice([GOLD, "#6fd6ff", "#8b8cff", "#b07cff", "#5797cf"]),
                           i,j, i+1,j)
    p.box(DEEP, 0,116, WIDTH,118)
    p.line("#6f6be0", 0,119, WIDTH,119)
    p.box("#141a4a", 0,120, WIDTH,135)
    rng = Random(212)
    for i in range(320):
        x, y = rng.randrange(WIDTH), rng.randrange(120,135)
        p.line(rng.choice(["#2a327a", "#3b2c82", "#151b4a"]), x,y, x+rng.randrange(2,17),y)
    for x in range(3, WIDTH, 13):
        c = rng.choice([ORANGE,"#b07cff","#5fe7ff",GOLD,"#5797cf"])
        p.line(c, x,117, x+3,117)
        for y in range(120,133,2):
            d = rng.randrange(-3,4)
            if rng.random() > .18:
                p.line(mix(c, BLUE, (y-118)/16), x+d,y, x+d+rng.randrange(1,6),y)
    return scene


def sky_motion(p, t):
    rng = Random(37)
    for i in range(112):
        x, y = rng.randrange(WIDTH), rng.randrange(53)
        if (x-SUN[0])**2+(y-SUN[1])**2 < 58**2:
            continue
        a = sin(TAU*(t*2+i*.41))
        c = "#7f6be8" if a < .35 else ("#b9e8ff" if a < .95 else WHITE)
        if i%6 == 0 and a > .64:
            p.star(c, x,y)
        else:
            p.dot(c, x,y)
    # One meteor, leaving the frame before the end of the loop.
    if .14 < t < .37:
        f = (t-.14)/.23
        x, y = 410-round(135*f), round(2+39*f)
        for k in range(40):
            if k > min(40, min(f,1-f)*235):
                break
            p.dot(ramp([(0, WHITE),(13, "#5fe7ff"),(40, "#7a55d8")], k), x+k,y-round(k*.29))
        if f < .83:
            p.star(WHITE, x,y)
    for x,y in [(288,41), (41,60), (122,79), (468,67), (494,51)]:
        if sin(TAU*(t*3+x*.013)) > .33:
            p.star(RED, x,y)
            p.dot(WHITE, x,y)
    for i in range(64):
        x = (i*113+round(3*sin(TAU*(t*4+i/5)))) % WIDTH
        y = 121+(11*i)%12
        if sin(TAU*(3*t+i*.17)) > .30:
            p.line(["#c08aff","#7a6bff","#62d8ff",ORANGE][i%4], x,y, x+1+i%3,y)


def coast_road(p, t):
    # Multiples of each pattern's pitch travel past the camera in six seconds.
    p.box("#161a44", 0,145, WIDTH,207)
    for y, c in [(144,"#0a0c24"), (150,"#12143a"), (158,"#1a1c4e"), (164,"#171944"),
                 (172,"#111338"), (186,"#0d0f2c"), (199,"#070912")]:
        p.box(c, 0,y, WIDTH,207)
    p.line("#5fe7ff", 0,147, WIDTH,147)
    p.line("#7a6bff", 0,149, WIDTH,149)
    p.line("#3a3a8a", 0,163, WIDTH,163)
    for y in [132,137,142]:
        p.box("#11143a", 0,y, WIDTH,y+2)
        p.line("#8a8cff" if y == 132 else "#5a5fd0", 0,y, WIDTH,y)
        if y == 132:
            p.line("#b9f4ff", 0,y-1, WIDTH,y-1)
    for x in range(-round(576*t)%72-72, WIDTH+72, 72):
        p.box("#11143a", x,131, x+6,145)
        p.line("#5f6fe0", x,131, x,144)
        p.line("#3a3f96", x+5,131, x+5,144)
        p.box("#ff456e", x,134, x+5,136)
        p.line("#ffd0dc", x,134, x+5,134)
        p.line(ORANGE, x+8,132, x+25,132)
    p.line("#1b1648", 0,146, WIDTH,146)
    # Distant lanes travel less per frame than the near kerb.
    rng = Random(60)
    for j in range(52):
        y = rng.randint(150,207)
        speed = 1 if y < 165 else (2 if y < 184 else 3)
        c = rng.choice(["#3a3f96", "#2d3182", "#11143a", "#4a3aa8", "#1a1d52"])
        x = (rng.randrange(640)-round(speed*640*t)) % 640 - 100
        p.line(c, x,y, x+rng.randrange(12,92),y)
    for y, pitch, cycles, length, skew, light, shade in [
            (152,96,  9,47,5, "#8f9cff", "#4a4fb8"),
            (170,144, 8,74,8, "#b9f4ff", "#5a62d0"),
            (198,240, 8,139,14,"#6f8cff", "#343c94")]:
        for x in range(-round(cycles*pitch*t)%pitch-pitch, WIDTH+pitch, pitch):
            d = 1 if y == 152 else (2 if y == 170 else 4)
            p.poly(shade, x,y, x+length,y, x+length-skew,y+d, x-skew,y+d)
            p.line(light, x,y, x+length,y)
    p.line("#4a52b0", 0,206, WIDTH,206)
    p.line("#323a80", 0,207, WIDTH,207)
