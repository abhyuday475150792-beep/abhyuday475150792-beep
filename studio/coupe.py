"""A pearl-white liftback with pop-up lights and bronze wheels."""

from math import sin

from pixels import (BLUE, DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED,
                    SKY, TAU, WHITE)

PEARL = "#f7f9ff"
SHADE = "#b6d8ff"
LOW = "#5868c4"
GLASS = "#121a3f"


def wheel(p, t):
    p.oval("#080a20", 0,0,17)
    p.arc("#3a3f8a", 0,0,16, 6,147)
    p.arc("#6a5ad0", 0,0,16, 185,300)
    p.oval("#5a5aa8", 0,0,13)
    p.oval("#15153a", 0,0,12, edge="#8fe9ff")
    p.oval("#3a3f8a", 0,0,8)
    p.oval(INK, 0,0,7)
    p.box(RED, -8,-3, -5,3)
    for i in range(6):
        a = TAU*(i/6 + 2*t)
        p.spoke("#5a5fd0", 0,0,a, 2,11, w=3, sweep=.16)
        p.spoke(GOLD, 0,0,a-.06, 2,10, w=1, sweep=.12)
    p.oval("#3a2a8a", 0,0,4, edge=GOLD)
    p.oval(WHITE, 0,0,2, edge="#5fe7ff")
    p.arc(WHITE, 0,0,12, 214,293)
    p.arc("#5fe7ff", 0,0,12, 27,114)
    p.arc("#b9f4ff", 0,0,11, 200,251)


def greenhouse(p, t):
    # The rear quarter glass, B pillar and front screen.
    p.poly(INK, 37,26, 76,5, 107,4, 121,5, 136,11, 158,26)
    p.poly("#3d4ea0", 43,24, 77,7, 89,7, 84,24)
    p.poly(GLASS, 50,23, 78,9, 85,8, 80,22)
    p.poly("#5f7ee0", 54,21, 77,8, 82,8, 65,20)
    p.line(ICE, 59,17, 76,8, 86,7)
    p.line(LOW, 49,24, 83,22)
    p.poly("#3a4aa0", 89,24, 94,7, 118,7, 143,24)
    p.poly("#161d44", 91,23, 96,9, 117,9, 138,23)
    p.poly("#3f55b0", 119,6, 128,7, 159,25, 149,25)
    p.poly(SKY, 125,8, 131,9, 157,24, 155,24)
    p.line(WHITE, 120,4, 128,6, 161,25)
    p.line(PEARL, 91,4, 116,4)
    # Bucket seat, driver and wheel.
    p.poly(INK, 92,24, 92,12, 98,12, 101,20, 107,24)
    p.poly(INK, 100,23, 104,18, 103,13, 106,10, 112,10, 115,14, 114,18,
           112,19, 113,21, 124,20, 127,23)
    p.line("#7f8fe0", 106,11, 111,10, 114,13)
    p.line(ORANGE, 113,15, 114,15)
    p.line(INK, 125,23, 128,17, w=2)
    p.line("#7f9be8", 95,8, 114,8, 121,11)
    p.line("#6f8ce0", 88,24, 142,24)
    p.line(ICE, 39,26, 82,25)
    p.line("#34449a", 88,8, 85,21)
    # A streetlamp slides through the glass.
    x = 146-round(110*((t*3) % 1))
    for i in range(16):
        u = x-i
        if max(95-i//3, 89) < u < 118+round(1.5*i) or 77-2*i < u < 87-i//3:
            p.line("#5f7ee0", u,8+i, u+2,8+i)
            p.dot("#9fe9ff", u,8+i)
    p.poly(INK, 129,25, 130,20, 135,18, 142,19, 143,23, 139,25, 135,25, 135,28)
    p.poly(SHADE, 131,21, 135,19, 141,20, 140,22, 132,22)
    p.line(WHITE, 134,19, 140,19)


def paint(p):
    p.poly(INK, 4,40, 7,27, 35,21, 59,9, 74,3, 92,2, 117,2, 128,5, 161,24,
           203,29, 216,34, 220,42, 222,50, 220,58, 224,63, 218,66,
           33,66, 6,61, 2,57, 2,49, 5,46)
    p.poly(PEARL, 7,41, 9,28, 36,23, 61,11, 76,5, 117,4, 127,7, 160,26, 203,31,
           215,35, 218,43, 221,51, 217,62, 27,63, 5,57, 4,50, 7,45)
    p.poly(LOW, 5,48, 29,46, 36,42, 62,42, 73,49, 149,48, 167,41, 199,41,
           218,43, 220,54, 218,62, 28,63, 5,57)
    p.poly(SHADE, 7,44, 23,41, 28,38, 61,38, 77,44, 143,44, 163,38, 210,39,
           218,43, 194,46, 165,49, 147,53, 84,55, 28,50, 5,48)
    p.poly("#c9f4ff", 8,36, 36,35, 62,33, 82,37, 147,36, 162,34, 205,35,
           208,38, 167,38, 142,43, 74,45, 53,40, 19,41)
    p.poly("#eefaff", 68,39, 84,37, 160,36, 146,40, 81,42)
    p.poly(SKY, 70,49, 152,47, 154,52, 70,55)
    p.poly("#1c2466", 7,55, 25,58, 72,58, 151,55, 190,51, 217,53, 217,62,
           32,65, 7,59)
    p.poly("#4a63c8", 66,60, 151,56, 148,62, 69,64)
    p.line("#b9f4ff", 65,58, 148,55)
    p.line(MINT, 70,63, 151,61, w=2)
    p.line(INK, 65,65, 153,63, w=2)
    p.line("#5a6fc8", 29,25, 80,4, 121,4, 128,6)
    p.line(WHITE, 13,28, 36,23, 73,6, 87,4, 118,3)
    p.line("#b9f4ff", 118,3, 127,6, 160,25, 207,31)
    p.line(PEARL, 32,30, 80,27, 157,27, 191,31)
    p.line(SHADE, 7,32, 29,31, 53,29, 153,28, 196,34)
    p.line(LOW, 11,34, 77,32, 151,31, 190,35)
    p.line(PEARL, 12,35, 148,33)
    # Shut lines and flush handle.
    p.line("#6f8ce0", 84,26, 79,34, 79,49, 81,55, 137,53, 143,48, 146,32, 142,27)
    p.line(PEARL, 144,49, 147,34)
    p.box(LOW, 84,30, 94,32)
    p.line(INK, 85,31, 93,31)
    p.line(ICE, 85,33, 94,33)
    p.line("#6f8ce0", 163,26, 188,30)
    p.line("#7f9be8", 155,28, 170,29, 182,31)
    p.line(INK, 161,30, 168,30)
    p.line(LOW, 165,32, 174,32)
    p.line(GOLD, 197,32, 211,34)


def stripes(p):
    # The broken stripe follows the sill rather than the horizon.
    p.poly("#242c74", 9,45, 70,43, 81,51, 120,51, 90,54, 73,54, 54,47, 6,49)
    p.poly("#2f6fe8", 7,48, 69,46, 80,53, 114,53, 75,56, 51,50, 10,51)
    p.poly(MINT, 24,40, 56,37, 72,39, 83,46, 117,47, 80,48, 64,42)
    for start, col in [(96, "#5a3fd0"), (104, "#ff456e"), (112, "#5fe7ff")]:
        p.poly(col, start,50, start+9,38, start+14,38, start+6,50)
    p.poly(INK, 119,48, 141,46, 137,50, 117,50)
    p.line(WHITE, 122,48, 137,47)
    p.line(PINK, 10,57, 29,59)
    p.line(ORANGE, 70,60, 103,59)


def lamps(p):
    # Rear wing, tail light and diffuser.
    p.poly(INK, 9,26, 11,17, 1,17, 1,12, 36,13, 34,17, 25,18, 22,26)
    p.line(PEARL, 2,13, 35,14)
    p.line(SHADE, 5,15, 30,15)
    p.line(LOW, 15,18, 13,25, w=2)
    p.line(INK, 2,12, 2,17, w=2)
    p.poly(INK, 5,31, 24,31, 27,34, 21,40, 5,42)
    p.poly(RED, 6,33, 24,32, 21,37, 6,39)
    p.line("#ff9fb4", 7,33, 21,33)
    p.line("#ffd0dc", 6,35, 17,35)
    p.line(INK, 6,42, 23,41)
    p.line(SKY, 6,51, 22,54)
    p.box(INK, 3,57, 18,61)
    p.line("#7f8fe0", 2,58, 12,58)
    p.line(PINK, 2,60, 9,60)
    # Far and near pop-ups.
    p.poly(INK, 197,31, 199,24, 209,25, 211,33)
    p.poly(GOLD, 200,26, 207,26, 208,31, 200,30)
    p.line(WHITE, 202,27, 207,28, w=2)
    p.poly(INK, 176,33, 187,22, 200,23, 203,35)
    p.poly("#2f3a8a", 180,32, 188,24, 191,32)
    p.line(PEARL, 181,29, 187,23, 199,24)
    p.poly("#8fe9ff", 189,25, 199,25, 201,33, 192,32)
    p.poly("#e6fbff", 191,26, 199,26, 200,31, 193,31)
    p.line("#ffffff", 192,28, 200,29, w=2)
    p.poly(INK, 190,37, 216,37, 219,44, 196,44)
    p.line("#5fe7ff", 193,39, 204,39, w=2)
    p.line(GOLD, 195,38, 203,38)
    p.line("#8fa8e8", 209,38, 216,38)
    p.line(PEARL, 197,45, 219,45, w=2)
    p.poly(INK, 199,49, 220,48, 218,57, 204,58)
    p.line("#3a4aa0", 208,50, 208,56, w=2)
    p.line("#8fa8e8", 212,51, 212,56)
    p.box(GOLD, 202,50, 206,53)
    p.line(WHITE, 202,51, 206,51)
    p.poly(SHADE, 195,58, 219,58, 222,62, 195,62)
    p.line(PEARL, 197,58, 219,58)
    p.line(INK, 188,64, 225,63, w=2)
    p.line(MINT, 195,62, 221,61)


def coupe(p, t):
    p = p.at(39+round(12*sin(TAU*t-.9)+4*sin(2*TAU*t)), 90)
    # Reflections ahead and behind the car belong to the road surface.
    p.oval("#080a20", 113,71,116,5)
    p.oval("#142a78", 114,68,105,4)
    p.line("#2f5fe0", 59,71, 176,71)
    p.line(MINT, 78,68, 150,68)
    p.line("#4a2a9a", -64,69, 36,69, w=2)
    p.line(RED, -24,69, 26,69)
    p.line("#5a5fd0", 203,66, 284,66, w=2)
    p.line(GOLD, 228,66, 278,66)
    p.line(WHITE, 249,65, 295,65)
    # Narrow cones keep the beams below the horizon.
    p.poly("#5a6be0", 212,41, 278,47, 305,60, 217,45)
    p.poly("#8fe9ff", 210,41, 272,47, 227,46)
    p.line("#b9f4ff", 208,40, 255,45)
    p.line("#e6fbff", 216,40, 273,40)
    body = p.at(0, -int(sin(t*TAU*6) > .77))
    paint(body)
    greenhouse(body, t)
    stripes(body)
    lamps(body)
    for x in [48, 174]:
        body.arch(INK, x,57,20)
        body.box(INK, x-20,57, x+20,64)
        body.arc(LOW, x,57,21, 175,359, w=2)
        body.arc(WHITE, x,57,22, 205,310)
        body.arc(ICE, x,57,20, 262,334)
        body.arc("#9eeaf9", x,57,22, 188,228)
        wheel(p.at(x,57), t)
    body.line("#5a3fd0", -72,38, 7,38, w=3)
    body.line(RED, -46,36, 11,36, w=2)
    body.line("#b9f4ff", -18,35, 13,35)
    body.line(PINK, -36,40, 5,40)
    body.line(WHITE, 199,29, 238,29)
    body.line("#8fe9ff", 217,30, 254,30)
    body.line("#e6fbff", 201,52, 230,52)
    if sin(TAU*3*t) > .55:
        body.star(WHITE, 199,29,2)
