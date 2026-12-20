"""Pixel sprites for the skill tiles, work links and helmet signature."""

from math import cos, sin

from PIL import Image

from banner import AQUA, CORAL, PANEL
from bike import helmet
from pixels import (DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED, TAU,
                    WHITE, Pen, infinity as infinity_glyph, mix)

WARM_ROOF = "#7d63e0"


def python(p, t):
    for side in (0, 1):
        head = Image.new("RGBA", (32,32))
        q = Pen(head)
        primary, shade, edge = (
            ("#428edb", "#2a489a", "#94d6ff") if not side
            else ("#ebb852", "#ca663e", "#ffe89d")
        )
        q.poly(primary, 9,9, 9,5, 12,2, 20,2, 23,5, 23,12, 20,15,
               12,15, 8,19, 8,23, 5,23, 2,20, 2,13, 5,10, 16,10, 16,9)
        q.line(shade, 3,18, 5,21, 8,21, 8,18, 11,15, 20,15, 23,12, 23,7, w=2)
        q.line(edge, 10,6, 13,3, 20,3)
        q.line(edge, 3,15, 6,11, 13,11)
        q.box(INK, 12,5, 14,7)
        if not .68 < (t+side*.24)%1 < .81:
            q.box(WHITE, 12,5, 13,6)
        if side:
            head = head.transpose(Image.Transpose.ROTATE_180)
        offset = round(1.5*(1-cos(TAU*t))) * (1 if side else -1)
        p.image.paste(head, (offset,0), head)


def java(p, t):
    p.oval("#2a3478", 15,28,14,2)
    p.line("#5f8fe8", 3,26, 7,28, 22,28, 28,26, w=2)
    p.line(ICE, 7,27, 22,27)
    p.oval("#ff5c7a", 24,18,5,5)
    p.oval(PANEL, 24,18,3,3)
    p.poly("#ff456e", 5,13, 24,13, 23,21, 19,25, 10,25, 6,21)
    p.poly("#a01f55", 5,14, 10,14, 10,21, 14,25, 10,25, 6,21)
    p.line("#ffd0dc", 21,15, 20,20, 18,22, w=2)
    p.oval(WHITE, 14,13,9,2)
    p.oval("#4a1f4a", 14,13,7,1)
    for i in range(3):
        for y in range(11):
            if (y+round(12*t)+i*3)%12 > 8:
                continue
            x = round(10+5*i+sin(TAU*t*2+y*.65+i))
            p.line(WHITE if y > 5 else "#c9b4ff", x,y, x+1,y)


def c_language(p, t):
    # A C prompt and its cursor on a pocket terminal.
    p.box("#2a3480", 1,5, 30,26)
    p.box("#3f7cff", 2,4, 29,25)
    p.box("#0e1644", 3,9, 28,23)
    for i in range(3):
        p.box([CORAL, GOLD, AQUA][i], 4+3*i,6, 5+3*i,7)
    p.line(ICE, 22,6, 27,6)
    p.line(WHITE, 17,12, 12,12, 9,15, 9,19, 11,21, 17,21, w=2)
    p.line(WHITE, 16,12, 17,13, w=2)
    if t < .62:
        p.box(AQUA, 19,20, 24,21)
    p.box("#3a4494", 12,27, 19,28)
    p.line("#8fa8f0", 8,29, 23,29)


def cpp(p, t):
    p.poly("#8b6bff", 2,9, 16,1, 29,8, 29,23, 16,31, 2,23)
    p.poly("#3a2390", 2,23, 16,15, 29,22, 16,31)
    p.poly("#5f3fd0", 29,8, 16,15, 29,23)
    p.line("#d5bfff", 3,9, 16,2, 26,7)
    p.line(WHITE, 18,10, 15,8, 11,8, 7,12, 7,19, 11,23, 15,23, 18,21, w=3)
    for i in range(2):
        y = 16-round(2*max(0,sin(TAU*t-i*1.6)))
        c = AQUA if y < 16 else WHITE
        p.line(c, 17+i*6,y, 21+i*6,y, w=2)
        p.line(c, 19+i*6,y-2, 19+i*6,y+2, w=2)


def html(p, t):
    dx = round(1.5*(1+sin(TAU*t)))
    for x, s in [(10-dx, -1), (21+dx, 1)]:
        p.line("#a01f55", x,11, x+s*6,17, x,23, w=3)
        p.line(CORAL, x,9, x+s*6,15, x,21, w=3)
    p.line(GOLD, 18,6, 13,25, w=3)
    y = 7 + round(16*t)
    p.line(WHITE, 18-round(5*t),y, 18-round(5*t),y+2, w=2)


def sql(p, t):
    for i in [2,1,0]:
        y = 6+i*8
        front = mix("#1c2f80", "#2f7fe0", i/2)
        p.oval(front, 16,y+7,12,3, edge=INK)
        p.box(front, 4,y, 28,y+6)
        p.line("#8fe9ff", 5,y+2, 5,y+6)
        p.oval("#1a2a6a" if i else AQUA, 16,y,12,3, edge=INK)
        if i == 0:
            p.line(WHITE, 10,5, 18,4)
        p.line(ICE, 8,y+5, 8,y+7, w=2)
        on = int(t*3)%3 == i
        p.box(GOLD if on else "#101c55", 22,y+4, 25,y+6)
        if on:
            p.line(WHITE, 23,y+4, 24,y+4)


def robot(p, t):
    p = p.at(16,17+round(sin(TAU*t)))
    p.line("#6f8fe8", 0,-8, 0,-13, w=2)
    p.oval(INK, 0,-13,2)
    p.oval(GOLD if t < .5 else CORAL, 0,-13,1)
    p.box(INK, -15,-3, 14,5)
    p.box("#3f6fe0", -14,-2, 13,3)
    p.poly(INK, -13,-5, -9,-9, 8,-9, 12,-5, 12,6, 8,10, -9,10, -13,6)
    p.poly("#e6eeff", -11,-4, -8,-7, 7,-7, 10,-4, 10,5, 7,8, -8,8, -11,5)
    p.line(WHITE, -9,-5, -7,-7, 6,-7)
    p.box(INK, -9,-4, 8,5)
    p.line("#2a3478", -7,-3, 6,-3)
    for x in [-5,4]:
        if .72<t<.86:
            p.line(MINT, x-1,1, x+1,1)
        else:
            p.box(AQUA, x-1,-1, x+1,2)
            p.dot(WHITE, x-1,-1)
    p.line(PINK, -2,3, 1,3)
    p.line("#3a4494", -3,9, 2,9)
    p.line("#2f4fb0", -8,13, 7,13)


def home(p, t):
    p.box("#141c4a", 0,0, 47,47)
    p.box("#1b2a66", 0,31, 47,47)
    p.line("#2f4fb0", 2,40, 45,40, w=3)
    p.oval("#0a1238", 24,41,19,1)
    p.poly(INK, 4,24, 20,10, 37,25, 34,25, 34,40, 7,40, 7,25)
    p.poly("#dfe8ff", 9,24, 20,15, 32,24, 32,38, 9,38)
    p.poly("#8f8fd8", 24,22, 32,26, 32,38, 24,38)
    p.poly(INK, 2,24, 18,9, 23,9, 39,24, 35,27, 20,15, 6,28)
    p.line("#5f4fd0", 4,24, 20,11, 36,24, w=3)
    p.line("#a98cff", 5,22, 19,10)
    p.box(INK, 16,29, 23,40)
    p.box("#ff5c7a", 18,31, 21,38)
    p.dot(WHITE, 21,35)
    for x in [10,25]:
        p.box(DEEP, x,25, x+5,31)
        p.box(GOLD if t<.5 else ORANGE, x+1,26, x+4,30)
        p.line(WHITE, x+1,26, x+3,26)
        p.line(WARM_ROOF, x+2,28, x+4,28)
    p.oval("#3a2f9e", 7,37,4)
    p.oval("#5f52d8", 37,36,5)
    p.oval("#9f92ff", 40,38,3)
    b = p.at(33,11+round(1.5*sin(TAU*t)))
    b.poly(INK, -10,-5, -7,-8, 7,-8, 10,-5, 10,5, 7,8, -1,8,
           -7,13, -7,8, -10,5)
    b.poly(WHITE, -8,-4, -6,-6, 6,-6, 8,-4, 8,4, 6,6, 0,6, -5,9, -5,6, -8,4)
    b.poly(RED, -5,-2,-3,-4,-1,-4,0,-2,2,-4,4,-4,5,-2,5,0,0,5,-5,0)
    b.dot("#ffd0dc", -3,-2)
    if t < .38:
        p.star(WHITE, 7,9,2)


def retail(p, t):
    # Back wall, shelves and the shop counter.
    p.box("#101a3c", 0, 0, 47, 47)
    p.box("#152450", 0, 0, 47, 10)
    p.box("#0c1534", 0, 11, 47, 12)
    for x, colour in [(3, "#3f6fd8"), (8, "#ff5c7a"), (13, "#2f9fd8"),
                      (18, "#8b6bff")]:
        p.box(colour, x, 4, x+3, 9)
        p.line("#e8eef9" if x % 2 else "#a9d6e5", x, 5, x+3, 5)
    p.box("#172a5a", 0, 38, 47, 47)
    p.line("#3f5fb0", 0, 38, 47, 38)
    p.line("#080f28", 0, 46, 47, 46)

    # A paper shopping bag on the counter.
    p.box("#0b1322", 3, 23, 21, 41)
    p.box("#d7a05f", 4, 24, 19, 40)
    p.box("#a86c43", 15, 24, 19, 40)
    p.line("#f6d29b", 5, 25, 14, 25)
    p.line("#7e4f38", 9, 22, 9, 27, w=2)
    p.line("#7e4f38", 14, 22, 14, 27, w=2)
    p.line("#f1bd7a", 10, 21, 13, 21, w=2)
    p.line("#7e4f38", 10, 24, 13, 24)
    # Barcode label scanned at the till.
    p.box("#f4f7ff", 6, 29, 14, 37)
    for x in [7, 9, 10, 12, 13]:
        p.line("#0a1238", x, 31, x, 35)

    # Point-of-sale terminal.
    p.box("#080f28", 22, 17, 45, 42)
    p.box("#22386e", 24, 19, 43, 40)
    p.line("#4f74c8", 25, 20, 42, 20)
    p.line("#101c48", 25, 39, 42, 39)
    p.poly("#080f28", 26, 12, 42, 12, 44, 21, 24, 21)
    p.poly("#0b1a44", 27, 14, 41, 14, 42, 19, 26, 19)
    # A tiny sales bar chart jumps after each scan.
    bars = [2, 3, 2, 4]
    if .25 < t < .5:
        bars = [2, 3, 4, 4]
    elif .5 <= t < .75:
        bars = [3, 3, 3, 4]
    for i, (x, height) in enumerate(zip([28, 31, 34, 37], bars)):
        p.line("#5fe7ff" if i % 2 else ICE, x, 18-height, x, 18, w=2)
    for y in [24, 28]:
        for x in [27, 31, 35, 39]:
            p.box("#5fe7ff" if (x, y) == (39, 28) else "#15265a",
                  x, y, x+2, y+2)

    # Receipt paper feeding from the printer slot.
    p.box("#080f28", 32, 7, 39, 13)
    p.box("#f4f7ff", 33, 3, 38, 12)
    for k in range(4):
        y = 4 + (k*3 + round(t*12)) % 8
        if y < 12:
            p.line("#6f7fe0" if k % 2 else "#ff5c7a", 34, y, 37, y)

    # Cash drawer opens after a completed sale.
    slide = 3 if .5 <= t < .82 else 0
    p.box("#080f28", 23, 33, 44+slide, 39)
    p.box("#2f4a94", 25, 34, 43+slide, 38)
    p.line(WHITE if slide else "#7f9be0", 27, 36, 39+slide, 36, w=2)
    if slide:
        p.oval(GOLD, 35, 36, 2, 2)
        p.dot("#f4f7ff", 34, 35)

    # The scanner beam sweeps across the barcode.
    sweep = (t*2) % 1
    x = 5 + round(10*sweep)
    p.line("#f5f9ff", x, 28, x, 37)
    p.line("#5fe7ff", x+1 if sweep < .5 else x-1, 29,
           x+1 if sweep < .5 else x-1, 36)
    if int(t*16) % 3 == 0:
        p.star("#f5f9ff", 15, 27, 1)
    if .82 <= t < .98:
        y = 28 + round((t-.82)/.16*8)
        p.oval(GOLD, 22, y, 2, 2)
        p.dot("#f4f7ff", 21, y-1)


def quantum(p, t):
    # The filter wheel steps through blue, yellow and orange bands.
    filters = [("#79aaff", "#315d9b"), ("#ffd866", "#a8873e"),
               ("#ff9a5c", "#ad5a45")]
    step = min(2, int(t*3))
    light, shade = filters[step]

    # Dark lab and the optical bench.
    p.box("#0f1233", 0, 0, 47, 47)
    p.box("#151a48", 0, 0, 47, 8)
    for x, y in [(6, 4), (19, 6), (35, 4), (43, 7)]:
        p.dot("#5a6bd0", x, y)
    p.box("#181d52", 0, 39, 47, 47)
    p.line("#5f6fd0", 0, 39, 47, 39)
    p.line("#070912", 0, 47, 47, 47)
    p.line("#2f3a8a", 2, 38, 45, 38)

    # Photons cross the bench from the lamp to the photocell.
    p.line("#2f3f9a", 11, 23, 25, 23)
    for k in range(3):
        q = (t*3 + k/3) % 1
        x = 11 + round(13*q)
        if x <= 24:
            p.line("#f4f7ff" if x < 15 else light, x, 23, x+1, 23)
            if x < 15 and int(t*16) % 2:
                p.dot("#f4f7ff", x, 22)

    # Mercury lamp on its stand.
    p.box("#080d28", 5, 16, 11, 29)
    p.box("#2f3f8a", 6, 17, 10, 28)
    p.line("#8fa8f0", 7, 18, 9, 18)
    p.box("#080d28", 7, 29, 9, 39)
    p.line("#6f80d0", 8, 30, 8, 38)
    p.box("#080d28", 4, 31, 12, 34)
    p.oval("#3a2f7a", 10, 23, 6, 6)
    p.oval("#b8a0e0", 10, 23, 4, 5)
    p.oval(GOLD if int(t*16) % 2 else "#e6fbff", 10, 23, 3, 4)
    p.dot(WHITE, 10, 22)
    p.dot("#ffffff", 11, 23)

    # Colour filter on a post.
    p.line("#7f8fe0", 16, 31, 16, 39, w=2)
    p.box("#080d28", 14, 13, 18, 32)
    p.box(light, 15, 14, 17, 31)
    p.line("#eef4ff", 16, 15, 16, 19)
    p.line(shade, 17, 20, 17, 30)

    # Evacuated photocell with cathode and anode plates.
    p.oval("#080d28", 33, 23, 12, 10)
    p.oval("#6f8fe8", 33, 23, 11, 9)
    p.oval("#0e1440", 33, 23, 9, 7)
    p.arc("#b9d8ff", 33, 23, 10, 190, 300)
    p.line("#0e1440", 27, 16, 27, 30, w=3)
    p.line("#c9b4ff", 27, 17, 27, 29)
    p.line("#0e1440", 39, 16, 39, 30, w=3)
    p.line("#a9c4ff", 39, 17, 39, 29)

    # Photoelectrons cross the gap; the highest-voltage band turns one back.
    for k in range(3):
        q = (t*2 + k/3) % 1
        x = 28 + (round(5*sin(q*TAU)) if step == 2 and k == 1
                  else round(10*q))
        y = 20 + (k-1)*3
        p.box("#080d28", x-1, y-1, x+2, y+2)
        p.box("#b9f4ff" if k != 1 else "#ff5c7a", x, y, x+1, y+1)

    # Moving-coil microammeter on the bench.
    p.box("#080d28", 29, 34, 46, 43)
    p.box("#22307a", 30, 35, 45, 42)
    p.line("#6f88e0", 31, 36, 44, 36)
    p.oval("#0c1440", 37, 39, 5, 3)
    p.line("#9fb4ff", 32, 41, 33, 40)
    p.line("#9fb4ff", 41, 41, 40, 40)
    angle = .55*sin(TAU*t*2)
    p.line("#b9f4ff", 37, 40, 37+round(4*sin(angle)),
           40-round(2*cos(angle)))
    p.dot(WHITE, 37, 40)


def infinity(p, t):
    # Gojo's Six Eyes behind a dark blindfold, inside a turning Infinity ring.
    p.box("#070a18", 0,0, 31,31)
    p.arc("#1b3f8a", 16,17, 15, 0, 360)
    start = (t*360) % 360
    p.arc(AQUA, 16,17, 15, start, start+54)
    p.arc("#2f6fe0", 16,17, 14, (start+180) % 360, (start+234) % 360)
    for k in range(3):
        a = TAU*(t + k/3)
        x, y = round(16+14*cos(a)), round(17+14*sin(a))
        p.box(ICE if k == 0 else AQUA, x-1,y-1, x,y)
    # High-collar uniform and neck.
    p.poly("#0d1230", 4,31, 7,24, 12,22, 20,22, 25,24, 28,31)
    p.poly("#1b2a6a", 8,25, 24,25, 23,31, 9,31)
    p.line(AQUA, 10,25, 13,29)
    p.line("#3f7cff", 22,25, 19,29)
    p.poly("#f4e3e0", 12,19, 20,19, 20,24, 12,24)
    p.line("#c9a4b8", 13,22, 19,22)
    # Face.
    p.poly("#f4e3e0", 9,10, 23,10, 24,15, 23,19, 20,22, 12,22, 9,19, 8,15)
    p.poly("#d9b9c8", 19,11, 23,11, 24,15, 23,19, 20,21, 19,16)
    p.line("#c9a4b8", 11,20, 15,21)
    # Blindfold with a leaking Six Eyes glow.
    p.poly(INK, 7,12, 25,12, 25,16, 7,16)
    p.line("#2a3478", 8,13, 24,13)
    glow = WHITE if .2 < (t*2) % 1 < .5 else AQUA
    p.line(glow, 11,15, 15,15)
    p.line(glow, 18,15, 22,15)
    p.dot(WHITE, 13,15)
    p.dot(WHITE, 20,15)
    p.line("#2f8dff", 12,16, 15,16)
    p.line("#2f8dff", 18,16, 21,16)
    # White hair: crown spikes and a fringe over the blindfold.
    p.poly("#8597d8", 5,11, 4,7, 7,8, 8,2, 11,5, 14,0, 16,4, 19,0, 21,5, 25,2, 25,7, 28,6, 26,11, 24,13, 21,11, 19,13, 16,11, 13,13, 11,11, 8,13)
    p.poly(WHITE, 6,10, 5,7, 8,8, 9,3, 12,6, 14,1, 16,5, 19,1, 21,6, 25,3, 24,8, 27,7, 25,11, 23,12, 21,10, 19,12, 16,10, 13,12, 11,10, 8,12)
    p.line("#b9c9f4", 9,8, 11,10)
    p.line("#b9c9f4", 14,5, 15,8)
    p.line("#b9c9f4", 19,5, 18,9)
    p.line("#b9c9f4", 23,7, 22,10)
    p.line("#ffffff", 14,2, 15,5)
    p.line(ICE, 11,5, 12,7)
    p.dot("#ffffff", 20,6)
    infinity_glyph(p, 14, 27, AQUA, 1)


def blue(p, t):
    # Lapse: Blue pulls pixels into a pulsing Limitless orb.
    p.box("#060a1c", 0,0, 31,31)
    p.oval("#081638", 16,16, 15,15)
    p.oval("#0b2352", 16,16, 11,11)
    start = (t*360) % 360
    p.arc("#2f5fe0", 16,16, 12, start, start+70)
    p.arc("#3f7cff", 16,16, 13, (start+180) % 360, (start+250) % 360)
    for k in range(8):
        q = (t + k/8) % 1
        radius = 1 + 13*(1-q)**1.25
        angle = TAU*k/8 + q*1.4
        x, y = round(16 + radius*cos(angle)), round(16 + radius*sin(angle))
        colour = "#8fb4ff" if q < .45 else (AQUA if q < .8 else WHITE)
        p.box(colour, x-1,y-1, x,y)
    r = 5 + (1 if sin(TAU*t*2) > 0 else 0)
    p.oval("#173fae", 16,16, r+3, r+3)
    p.oval("#2f6fe8", 16,16, r+1, r+1)
    p.oval(AQUA, 16,16, r, r)
    p.oval("#d6fbff", 16,16, max(1, r-2), max(1, r-2))
    p.dot(WHITE, 14,14)
    p.dot(WHITE, 15,13)
    if .2 < (t*2) % 1 < .5:
        p.star(WHITE, 16,16, 2)


def red(p, t):
    # Reversal: Red throws pixels away from a crimson orb.
    p.box("#0b0718", 0,0, 31,31)
    p.oval("#2a0c2a", 16,16, 15,15)
    p.oval("#45102e", 16,16, 11,11)
    start = (t*360) % 360
    p.arc(RED, 16,16, 12, start, start+65)
    p.arc("#b02a7a", 16,16, 13, (start+180) % 360, (start+245) % 360)
    for k in range(8):
        q = (t + k/8) % 1
        radius = 2 + 12*q
        angle = TAU*k/8 + q*1.1
        x, y = round(16 + radius*cos(angle)), round(16 + radius*sin(angle))
        colour = WHITE if q < .2 else ("#ff8fa8" if q < .5 else RED)
        if q < .3:
            p.dot(colour, x,y)
        else:
            p.box(colour, x-1,y-1, x,y)
            if q > .55:
                p.dot("#b02a7a", round(16+(radius+2)*cos(angle)),
                      round(16+(radius+2)*sin(angle)))
    r = 5 + (1 if sin(TAU*t*2) < 0 else 0)
    p.oval("#8a1a4e", 16,16, r+3, r+3)
    p.oval("#d92f5c", 16,16, r+1, r+1)
    p.oval(RED, 16,16, r, r)
    p.oval("#ffb8c8", 16,16, max(1, r-2), max(1, r-2))
    p.dot(WHITE, 14,14)
    p.dot(WHITE, 15,13)
    if .2 < (t*2 + .5) % 1 < .5:
        p.star(WHITE, 16,16, 2)


def purple(p, t):
    # Hollow Purple: Lapse Blue and Reversal Red collide and collapse into violet.
    p.box("#08071a", 0,0, 31,31)
    for x, y, c in [(4,5,"#3a2a8a"), (27,7,"#5a2a7a"), (6,25,"#1f2a6e"),
                    (25,26,"#4a2a8a"), (15,3,"#2a3478")]:
        p.dot(c, x,y)
    if t < .32:
        q = t/.32
        off = round(10*(1-q)**1.15)
        merging = True
    elif t < .72:
        merging = False
        q = (t-.32)/.40
    else:
        q = (t-.72)/.28
        off = round(10*q**1.3)
        merging = True
    if merging:
        for cx, glow, main, core in [
                (16-off, "#173fae", "#3f7cff", AQUA),
                (16+off, "#8a1a4e", RED, "#ffd0dc")]:
            p.oval(glow, cx, 16, 5, 5)
            p.oval(main, cx, 16, 3, 3)
            p.oval(core, cx, 16, 1, 1)
        if off <= 3:
            p.star(WHITE, 16,16, 2)
    else:
        r = round(3 + 5*(q/.5)) if q < .5 else round(8 - 4*((q-.5)/.5))
        ring = min(15, 5 + round(10*q))
        p.oval(None, 16,16, ring, ring, edge="#5a2fb0")
        p.arc("#c9a8ff", 16,16, ring, (t*720) % 360, ((t*720) % 360)+90)
        p.oval("#4a1f9e", 16,16, r+4, r+4)
        p.oval("#7a3fe0", 16,16, r+2, r+2)
        p.oval("#a56bff", 16,16, r, r)
        p.oval("#e6d4ff", 16,16, max(1, r-2), max(1, r-2))
        if q < .25:
            p.oval(WHITE, 16,16, max(1, r-4), max(1, r-4))
        p.star(WHITE, 16,16, max(1, r-3))
        for k in range(6):
            a = TAU*k/6 + q*1.2
            rad = 4 + 11*q
            sx, sy = round(16+rad*cos(a)), round(16+rad*sin(a))
            p.dot("#c9a8ff" if k % 2 else AQUA, sx, sy)


def signature(p, t):
    helmet(p.at(-94,2))
    if t < .38:
        x = round(28+t*42)
        p.line(WHITE, x,19, x-4,24, w=2)
        p.star(WHITE, x,19,1)
    if .58 < t < .81:
        p.star(AQUA, 6,8,3)
