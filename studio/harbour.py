"""The bay at sunset: a mountain, a broadcast tower and the coast road."""

from functools import cache
from math import sin, sqrt
from random import Random

from PIL import Image

from bike import bike
from coupe import coupe
from pixels import (BLUE, DEEP, GOLD, INK, ORANGE, PINK, RED, TAU, WHITE,
                    Pen, mix, ramp, title)

WIDTH, HEIGHT = 512, 208
SUN = 393, 69


def evening(p):
    stops = [(0, "#181549"), (23, "#413187"), (42, "#8043b4"), (59, "#e15ca6"),
             (77, "#ff7770"), (92, "#ffa051"), (110, "#ffcf6b")]
    disk = [(19, "#fffbd6"), (46, "#fff5ab"), (76, "#ffce65"), (106, "#ff8455")]
    sx, sy = SUN
    for y in range(121):
        colour = ramp(stops, y // 3 * 3)
        p.line(colour, 0,y, WIDTH,y)
        for radius, strength in [(123, .075), (104, .10), (89, .15), (75, .21), (65, .31),
                                 (56, .45), (52, .68), (49, 1)]:
            if abs(y-sy) <= radius:
                half = round(sqrt(radius*radius-(y-sy)**2))
                light = ramp(disk, y // 4 * 4)
                p.line(mix(colour, light if radius <= 52 else "#ff9367", strength),
                       sx-half,y, sx+half,y)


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
    far = ("#ffd597", "#ffa17c", "#fa7185")
    middle = ("#ffcc87", "#f67f89", "#b04da0")
    near = ("#f897ae", "#a352af", "#613695")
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
        c = "#be64b2" if y < 49 else ("#ff9b9d" if y < 66 else "#ffbd8c")
        p.line(c, x,y, x+rng.randint(3,28),y)
    for x,y,w in [(347,58,22), (341,60,52), (382,63,18), (397,69,53), (356,73,60),
                  (364,74,38), (413,76,19), (371,80,65), (334,82,49)]:
        p.line("#ff966f", x,y, x+w,y)


def mountain(p):
    p.poly("#9b549b", 0,94, 67,82, 102,93, 130,87, 140,86, 159,81, 170,76,
           181,72, 198,63, 206,63, 210,65, 214,65, 232,76, 257,85, 274,88,
           286,92, 341,78, 389,95, 429,86, 470,91, 512,79, 512,120, 0,120)
    p.poly("#eb7691", 199,64, 211,66, 233,77, 257,85, 277,89, 302,99, 248,94,
           220,83, 232,90, 205,76, 202,74)
    p.poly("#654397", 68,99, 127,89, 149,84, 175,76, 198,64, 193,71, 186,79,
           195,73, 193,80, 203,73, 209,87, 228,87, 244,101, 222,110, 74,110)
    p.poly("#ffb790", 161,81, 182,72, 198,63, 205,63, 208,65, 214,65,
           233,77, 243,81, 227,78, 231,79, 215,73, 223,80, 210,73, 211,78,
           204,72, 203,75, 201,70, 196,75, 196,71, 180,80, 186,74, 174,78)
    p.poly("#ffe0a3", 187,70, 198,63, 205,63, 208,65, 214,65, 226,73, 211,68,
           216,72, 205,67, 201,68, 202,65, 195,69, 197,66)
    p.poly("#aa67b7", 163,81, 184,71, 195,67, 188,73, 198,69, 194,74, 182,79,
           188,74, 179,78, 182,76)
    p.line("#9b549b", 194,73, 175,83, 165,85)
    p.line("#9b549b", 193,77, 181,84)
    p.line("#9b549b", 169,83, 131,91)
    p.line("#ffc687", 216,75, 232,83)
    p.line("#ffc687", 243,82, 260,87)
    rng = Random(29)
    for layer, base in enumerate([95, 103]):
        colour = ["#593d89", "#423379"][layer]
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
    p.poly("#772655", -1,21, 2,21, 5,45, 14,72, 8,72, 0,45, -8,72, -14,72, -5,45)
    for i in [-1, 1]:
        p.line(RED, i,23, 3*i,40, 7*i,55, 14*i,70, w=2)
        p.line("#ffb859", i,24, 4*i,40, 8*i,54, 15*i,70)
        p.line(GOLD, i*4,45, -i*6,51, i*9,57, -i*10,63)
        p.line(ORANGE, i*2,29, -i*3,34, i*4,39)
        p.line(WHITE, i*3,35, i*4,40, w=2)
    p.line("#ad396a", -7,52, 7,52, w=2)
    for w, y in [(3,22),(7,40),(10,56)]:
        p.box(DEEP, -w,y, w,y+3)
        p.line(ORANGE, -w,y, w,y)
        p.line(WHITE, 1-w,y+1, w-1,y+1)
        p.dot(GOLD, w,y+2)


@cache
def background():
    scene = Image.new("RGB", (WIDTH, HEIGHT), INK)
    p = Pen(scene)
    evening(p)
    clouds(p)
    mountain(p)
    skyline(p, WIDTH, 115, 1, 132,
            [("#4f367f", "#70418a", "#c16299"), ("#563883","#653681","#c45b8a")],
            ["#fc9095","#a777c6","#8e67b6","#f8a668"])
    tower(p.at(288, 41))
    skyline(p, WIDTH, 119, 1, 291,
            [("#211c56", "#322764", "#694691"), ("#241f5c","#482e74","#9a488d"),
             ("#211950","#362460","#b84d88")],
            ["#7670cb","#964b9e","#fd7874","#fa9c60","#63baec"])
    for x,y,w in [(0,60,16),(18,75,18),(25,71,9),(41,66,15),(58,80,10),
                  (77,77,12),(122,85,14),(130,79,10),(225,88,12),(254,82,14),
                  (307,85,11),(441,81,8),(465,72,19),(491,56,15),(504,69,12)]:
        b = p.at(x,y)
        h = 118-y
        b.box("#261f55", 0,0, w,h)
        b.box("#472968", w-4,0, w,h)
        b.line("#f55780", w,0, w,h)
        b.line(PINK, 1,0, w,0)
        b.line("#241946", 3,0, 3,-5)
        if x % 2:
            b.box("#291951", 1,-3, w-4,0)
        rng = Random(x)
        for j in range(3,h-1,3):
            for i in range(2,w,3):
                if rng.random() < .68:
                    b.line(rng.choice([GOLD, "#da508a", "#8571c8", "#8571c8", "#5797cf"]),
                           i,j, i+1,j)
    p.box(DEEP, 0,116, WIDTH,118)
    p.line("#a5498d", 0,119, WIDTH,119)
    p.box("#313079", 0,120, WIDTH,135)
    rng = Random(212)
    for i in range(320):
        x, y = rng.randrange(WIDTH), rng.randrange(120,135)
        p.line(rng.choice(["#45388b", "#633c8e", "#292659"]), x,y, x+rng.randrange(2,17),y)
    for x in range(3, WIDTH, 13):
        c = rng.choice([ORANGE,"#f5519a","#47c9ff",GOLD,"#875dde"])
        p.line(c, x,117, x+3,117)
        for y in range(120,133,2):
            d = rng.randrange(-3,4)
            if rng.random() > .18:
                p.line(mix(c, BLUE, (y-118)/16), x+d,y, x+d+rng.randrange(1,6),y)
    return scene


def sky_motion(p, t):
    rng = Random(37)
    for i in range(63):
        x, y = rng.randrange(WIDTH), rng.randrange(45)
        if (x-SUN[0])**2+(y-SUN[1])**2 < 90**2 or 16 < x < 302 and y > 12:
            continue
        a = sin(TAU*(t*2+i*.41))
        c = "#8466cc" if a < .35 else ("#e1a8ff" if a < .95 else WHITE)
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
            p.dot(ramp([(0, WHITE),(13, PINK),(40, "#844597")], k), x+k,y-round(k*.29))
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
            p.line([PINK,"#8263c5","#62b5e4",ORANGE][i%4], x,y, x+1+i%3,y)


def coast_road(p, t):
    # Multiples of each pattern's pitch travel past the camera in six seconds.
    p.box("#282153", 0,145, WIDTH,207)
    for y, c in [(144,"#111333"), (150,"#211849"), (158,"#302158"), (164,"#2b2053"),
                 (172,"#201d43"), (186,"#181835"), (199,"#11112e")]:
        p.box(c, 0,y, WIDTH,207)
    p.line("#e85c9f", 0,147, WIDTH,147)
    p.line("#8054b0", 0,149, WIDTH,149)
    p.line("#493472", 0,163, WIDTH,163)
    for y in [132,137,142]:
        p.box("#18183c", 0,y, WIDTH,y+2)
        p.line("#b868ad" if y == 132 else "#6a54a3", 0,y, WIDTH,y)
        if y == 132:
            p.line("#ffc489", 0,y-1, WIDTH,y-1)
    for x in range(-round(576*t)%72-72, WIDTH+72, 72):
        p.box("#161433", x,131, x+6,145)
        p.line("#6653a1", x,131, x,144)
        p.line("#433775", x+5,131, x+5,144)
        p.box("#f84e71", x,134, x+5,136)
        p.line("#ffdb80", x,134, x+5,134)
        p.line(ORANGE, x+8,132, x+25,132)
    p.line("#271641", 0,146, WIDTH,146)
    # Distant lanes travel less per frame than the near kerb.
    rng = Random(60)
    for j in range(52):
        y = rng.randint(150,207)
        speed = 1 if y < 165 else (2 if y < 184 else 3)
        c = rng.choice(["#493373", "#392c69", "#171635", "#58307a", "#231c47"])
        x = (rng.randrange(640)-round(speed*640*t)) % 640 - 100
        p.line(c, x,y, x+rng.randrange(12,92),y)
    for y, pitch, cycles, length, skew, light, shade in [
            (152,96,  9,47,5, "#c76bb0", "#713981"),
            (170,144, 8,74,8, "#ffb6a0", "#904886"),
            (198,240, 8,139,14,"#6477b8", "#3c3e83")]:
        for x in range(-round(cycles*pitch*t)%pitch-pitch, WIDTH+pitch, pitch):
            d = 1 if y == 152 else (2 if y == 170 else 4)
            p.poly(shade, x,y, x+length,y, x+length-skew,y+d, x-skew,y+d)
            p.line(light, x,y, x+length,y)
    p.line("#494990", 0,206, WIDTH,206)
    p.line("#393665", 0,207, WIDTH,207)


def night_run(t):
    image = background().copy()
    p = Pen(image)
    sky_motion(p, t)
    coast_road(p, t)
    shine = round((t-.52)*1500) if .51 <= t < .75 else None
    title(p, "DABI-VOID", 18,12,33,5, shine)
    coupe(p, t)
    bike(p, t)
    return image
