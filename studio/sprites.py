"""Pixel sprites for the skill tiles, work links and helmet signature."""

from math import cos, sin

from PIL import Image

from banner import AQUA, CORAL, PANEL
from bike import helmet
from pixels import (DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED, TAU,
                    WHITE, Pen, mix)

WARM_ROOF = "#b66a55"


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
    p.oval("#35446f", 15,28,14,2)
    p.line("#508fdd", 3,26, 7,28, 22,28, 28,26, w=2)
    p.line(ICE, 7,27, 22,27)
    p.oval("#e26449", 24,18,5,5)
    p.oval(PANEL, 24,18,3,3)
    p.poly("#dc5243", 5,13, 24,13, 23,21, 19,25, 10,25, 6,21)
    p.poly("#982a46", 5,14, 10,14, 10,21, 14,25, 10,25, 6,21)
    p.line("#ffb24e", 21,15, 20,20, 18,22, w=2)
    p.oval(WHITE, 14,13,9,2)
    p.oval("#5e293d", 14,13,7,1)
    for i in range(3):
        for y in range(11):
            if (y+round(12*t)+i*3)%12 > 8:
                continue
            x = round(10+5*i+sin(TAU*t*2+y*.65+i))
            p.line(WHITE if y > 5 else "#cc9ec4", x,y, x+1,y)


def c_language(p, t):
    # A C prompt and its cursor on a pocket terminal.
    p.box("#36467e", 1,5, 30,26)
    p.box("#538ddc", 2,4, 29,25)
    p.box("#192655", 3,9, 28,23)
    for i in range(3):
        p.box([CORAL, GOLD, AQUA][i], 4+3*i,6, 5+3*i,7)
    p.line(ICE, 22,6, 27,6)
    p.line(WHITE, 17,12, 12,12, 9,15, 9,19, 11,21, 17,21, w=2)
    p.line(WHITE, 16,12, 17,13, w=2)
    if t < .62:
        p.box(AQUA, 19,20, 24,21)
    p.box("#46548b", 12,27, 19,28)
    p.line("#8094d2", 8,29, 23,29)


def cpp(p, t):
    p.poly("#8056de", 2,9, 16,1, 29,8, 29,23, 16,31, 2,23)
    p.poly("#432980", 2,23, 16,15, 29,22, 16,31)
    p.poly("#6339b1", 29,8, 16,15, 29,23)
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
        p.line("#ae3a51", x,11, x+s*6,17, x,23, w=3)
        p.line(CORAL, x,9, x+s*6,15, x,21, w=3)
    p.line(GOLD, 18,6, 13,25, w=3)
    y = 7 + round(16*t)
    p.line(WHITE, 18-round(5*t),y, 18-round(5*t),y+2, w=2)


def sql(p, t):
    for i in [2,1,0]:
        y = 6+i*8
        front = mix("#1b416e", "#137d92", i/2)
        p.oval(front, 16,y+7,12,3, edge=INK)
        p.box(front, 4,y, 28,y+6)
        p.line("#70e5dd", 5,y+2, 5,y+6)
        p.oval("#203763" if i else AQUA, 16,y,12,3, edge=INK)
        if i == 0:
            p.line(WHITE, 10,5, 18,4)
        p.line(ICE, 8,y+5, 8,y+7, w=2)
        on = int(t*3)%3 == i
        p.box(GOLD if on else "#123364", 22,y+4, 25,y+6)
        if on:
            p.line(WHITE, 23,y+4, 24,y+4)


def robot(p, t):
    p = p.at(16,17+round(sin(TAU*t)))
    p.line("#528aa1", 0,-8, 0,-13, w=2)
    p.oval(INK, 0,-13,2)
    p.oval(GOLD if t < .5 else CORAL, 0,-13,1)
    p.box(INK, -15,-3, 14,5)
    p.box(CORAL, -14,-2, 13,3)
    p.poly(INK, -13,-5, -9,-9, 8,-9, 12,-5, 12,6, 8,10, -9,10, -13,6)
    p.poly("#88c1db", -11,-4, -8,-7, 7,-7, 10,-4, 10,5, 7,8, -8,8, -11,5)
    p.line(WHITE, -9,-5, -7,-7, 6,-7)
    p.box(INK, -9,-4, 8,5)
    p.line("#34415e", -7,-3, 6,-3)
    for x in [-5,4]:
        if .72<t<.86:
            p.line(MINT, x-1,1, x+1,1)
        else:
            p.box(AQUA, x-1,-1, x+1,2)
            p.dot(WHITE, x-1,-1)
    p.line(PINK, -2,3, 1,3)
    p.line("#354a70", -3,9, 2,9)
    p.line("#1a5965", -8,13, 7,13)


def home(p, t):
    p.box("#184054", 0,0, 47,47)
    p.box("#175865", 0,31, 47,47)
    p.line("#227481", 2,40, 45,40, w=3)
    p.oval("#0c263f", 24,41,19,1)
    p.poly(INK, 4,24, 20,10, 37,25, 34,25, 34,40, 7,40, 7,25)
    p.poly("#b5b6db", 9,24, 20,15, 32,24, 32,38, 9,38)
    p.poly("#7979a9", 24,22, 32,26, 32,38, 24,38)
    p.poly(INK, 2,24, 18,9, 23,9, 39,24, 35,27, 20,15, 6,28)
    p.line("#6350a5", 4,24, 20,11, 36,24, w=3)
    p.line("#b18bfd", 5,22, 19,10)
    p.box(INK, 16,29, 23,40)
    p.box("#bd5061", 18,31, 21,38)
    p.dot(WHITE, 21,35)
    for x in [10,25]:
        p.box(DEEP, x,25, x+5,31)
        p.box(GOLD if t<.5 else ORANGE, x+1,26, x+4,30)
        p.line(WHITE, x+1,26, x+3,26)
        p.line(WARM_ROOF, x+2,28, x+4,28)
    p.oval("#513989", 7,37,4)
    p.oval("#745fc5", 37,36,5)
    p.oval("#aa86ec", 40,38,3)
    b = p.at(33,11+round(1.5*sin(TAU*t)))
    b.poly(INK, -10,-5, -7,-8, 7,-8, 10,-5, 10,5, 7,8, -1,8,
           -7,13, -7,8, -10,5)
    b.poly(WHITE, -8,-4, -6,-6, 6,-6, 8,-4, 8,4, 6,6, 0,6, -5,9, -5,6, -8,4)
    b.poly(RED, -5,-2,-3,-4,-1,-4,0,-2,2,-4,4,-4,5,-2,5,0,0,5,-5,0)
    b.dot("#ffbf90", -3,-2)
    if t < .38:
        p.star(WHITE, 7,9,2)


def retail(p, t):
    # Back wall, shelves and the shop counter.
    p.box("#122138", 0, 0, 47, 47)
    p.box("#172b44", 0, 0, 47, 10)
    p.box("#0f1c30", 0, 11, 47, 12)
    for x, colour in [(3, "#3e6a86"), (8, "#b66a63"), (13, "#4b8a87"),
                      (18, "#a782b8")]:
        p.box(colour, x, 4, x+3, 9)
        p.line("#e8eef9" if x % 2 else "#a9d6e5", x, 5, x+3, 5)
    p.box("#1b3049", 0, 38, 47, 47)
    p.line("#3c627c", 0, 38, 47, 38)
    p.line("#0a1220", 0, 46, 47, 46)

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
    p.box("#f6f2df", 6, 29, 14, 37)
    for x in [7, 9, 10, 12, 13]:
        p.line("#172033", x, 31, x, 35)

    # Point-of-sale terminal.
    p.box("#0a1220", 22, 17, 45, 42)
    p.box("#263d58", 24, 19, 43, 40)
    p.line("#4d728f", 25, 20, 42, 20)
    p.line("#16263c", 25, 39, 42, 39)
    p.poly("#0a1220", 26, 12, 42, 12, 44, 21, 24, 21)
    p.poly("#0d2238", 27, 14, 41, 14, 42, 19, 26, 19)
    # A tiny sales bar chart jumps after each scan.
    bars = [2, 3, 2, 4]
    if .25 < t < .5:
        bars = [2, 3, 4, 4]
    elif .5 <= t < .75:
        bars = [3, 3, 3, 4]
    for i, (x, height) in enumerate(zip([28, 31, 34, 37], bars)):
        p.line("#4ed6c7" if i % 2 else ICE, x, 18-height, x, 18, w=2)
    for y in [24, 28]:
        for x in [27, 31, 35, 39]:
            p.box("#4ed6c7" if (x, y) == (39, 28) else "#152a41",
                  x, y, x+2, y+2)

    # Receipt paper feeding from the printer slot.
    p.box("#0a1220", 32, 7, 39, 13)
    p.box("#f6f2df", 33, 3, 38, 12)
    for k in range(4):
        y = 4 + (k*3 + round(t*12)) % 8
        if y < 12:
            p.line("#71809b" if k % 2 else "#b24c5e", 34, y, 37, y)

    # Cash drawer opens after a completed sale.
    slide = 3 if .5 <= t < .82 else 0
    p.box("#0a1220", 23, 33, 44+slide, 39)
    p.box("#31506c", 25, 34, 43+slide, 38)
    p.line(WHITE if slide else "#7c98b0", 27, 36, 39+slide, 36, w=2)
    if slide:
        p.oval(GOLD, 35, 36, 2, 2)
        p.dot("#fff3c9", 34, 35)

    # The scanner beam sweeps across the barcode.
    sweep = (t*2) % 1
    x = 5 + round(10*sweep)
    p.line("#f5f9ff", x, 28, x, 37)
    p.line("#4ed6c7", x+1 if sweep < .5 else x-1, 29,
           x+1 if sweep < .5 else x-1, 36)
    if int(t*16) % 3 == 0:
        p.star("#f5f9ff", 15, 27, 1)
    if .82 <= t < .98:
        y = 28 + round((t-.82)/.16*8)
        p.oval(GOLD, 22, y, 2, 2)
        p.dot("#fff3c9", 21, y-1)


def quantum(p, t):
    # The filter wheel steps through blue, yellow and orange bands.
    filters = [("#79aaff", "#315d9b"), ("#ffd866", "#a8873e"),
               ("#ff9a5c", "#ad5a45")]
    step = min(2, int(t*3))
    light, shade = filters[step]

    # Dark lab and the optical bench.
    p.box("#11152f", 0, 0, 47, 47)
    p.box("#181d3f", 0, 0, 47, 8)
    for x, y in [(6, 4), (19, 6), (35, 4), (43, 7)]:
        p.dot("#444f8f", x, y)
    p.box("#1b2146", 0, 39, 47, 47)
    p.line("#4d5890", 0, 39, 47, 39)
    p.line("#090c20", 0, 47, 47, 47)
    p.line("#2b3665", 2, 38, 45, 38)

    # Photons cross the bench from the lamp to the photocell.
    p.line("#2a3568", 11, 23, 25, 23)
    for k in range(3):
        q = (t*3 + k/3) % 1
        x = 11 + round(13*q)
        if x <= 24:
            p.line("#f4f7ff" if x < 15 else light, x, 23, x+1, 23)
            if x < 15 and int(t*16) % 2:
                p.dot("#f4f7ff", x, 22)

    # Mercury lamp on its stand.
    p.box("#0a0f24", 5, 16, 11, 29)
    p.box("#2d3b68", 6, 17, 10, 28)
    p.line("#7d8ec9", 7, 18, 9, 18)
    p.box("#0a0f24", 7, 29, 9, 39)
    p.line("#5a6aa3", 8, 30, 8, 38)
    p.box("#0a0f24", 4, 31, 12, 34)
    p.oval("#3a315e", 10, 23, 6, 6)
    p.oval("#b78e55", 10, 23, 4, 5)
    p.oval(GOLD if int(t*16) % 2 else "#ffe29a", 10, 23, 3, 4)
    p.dot(WHITE, 10, 22)
    p.dot("#fff4c9", 11, 23)

    # Colour filter on a post.
    p.line("#7180b1", 16, 31, 16, 39, w=2)
    p.box("#0a0f24", 14, 13, 18, 32)
    p.box(light, 15, 14, 17, 31)
    p.line("#eef4ff", 16, 15, 16, 19)
    p.line(shade, 17, 20, 17, 30)

    # Evacuated photocell with cathode and anode plates.
    p.oval("#0a0f24", 33, 23, 12, 10)
    p.oval("#6b86b9", 33, 23, 11, 9)
    p.oval("#121a3a", 33, 23, 9, 7)
    p.arc("#a7c0df", 33, 23, 10, 190, 300)
    p.line("#121a3a", 27, 16, 27, 30, w=3)
    p.line("#d7b17d", 27, 17, 27, 29)
    p.line("#121a3a", 39, 16, 39, 30, w=3)
    p.line("#a9bde0", 39, 17, 39, 29)

    # Photoelectrons cross the gap; the highest-voltage band turns one back.
    for k in range(3):
        q = (t*2 + k/3) % 1
        x = 28 + (round(5*sin(q*TAU)) if step == 2 and k == 1
                  else round(10*q))
        y = 20 + (k-1)*3
        p.box("#0a0f24", x-1, y-1, x+2, y+2)
        p.box("#d6eea7" if k != 1 else "#f3a079", x, y, x+1, y+1)

    # Moving-coil microammeter on the bench.
    p.box("#0a0f24", 29, 34, 46, 43)
    p.box("#26335e", 30, 35, 45, 42)
    p.line("#5f74ae", 31, 36, 44, 36)
    p.oval("#0f1734", 37, 39, 5, 3)
    p.line("#8fa4d8", 32, 41, 33, 40)
    p.line("#8fa4d8", 41, 41, 40, 40)
    angle = .55*sin(TAU*t*2)
    p.line("#d6eea7", 37, 40, 37+round(4*sin(angle)),
           40-round(2*cos(angle)))
    p.dot(WHITE, 37, 40)


def signature(p, t):
    helmet(p.at(-94,2))
    if t < .38:
        x = round(28+t*42)
        p.line(WHITE, x,19, x-4,24, w=2)
        p.star(WHITE, x,19,1)
    if .58 < t < .81:
        p.star(GOLD, 6,8,3)
