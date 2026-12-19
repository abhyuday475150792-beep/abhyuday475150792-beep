"""Family Nexus AI: after the ride, the same bay from an upstairs window."""

from functools import cache
from math import sin
from random import Random

from PIL import Image

from harbour import skyline, tower
from pixels import (BLUE, DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED,
                    TAU, WHITE, Pen, mix, ramp, title)

WIDTH, HEIGHT = 512, 144
WOOD = "#703251"
BRICK = "#a54b5e"
WARM = "#e17b62"
PEACH = "#ffc080"
VIOLET = "#673d83"
LILAC = "#9585c8"
NIGHT = "#14123b"
LCD = "#142b43"
SEA = "#208896"


@cache
def window():
    view = Image.new("RGB", (WIDTH, HEIGHT), INK)
    p = Pen(view)
    sky = [(0,"#0f1241"), (27,"#26317a"), (55,"#5143ad"), (78,"#ae53aa"), (99,"#ff8290")]
    for y in range(110):
        p.line(ramp(sky, 3*(y//3)), 0,y, WIDTH,y)
    for r, c in [(26,"#323987"), (21,"#3b4799"), (17,"#4657a9"), (14,"#696dc4")]:
        p.oval(c, 246,26,r)
    p.oval("#a3dff1", 246,26,12)
    p.oval(WHITE, 246,25,11)
    p.oval("#e7dfcb", 238,27,2)
    p.oval("#f7eacb", 246,31,3)
    p.dot("#d3d1d5", 251,23)
    rng = Random(23)
    for _ in range(65):
        x, y = rng.randint(-10,415), rng.randint(20,84)
        if 186 < x < 265 and y < 46:
            continue
        c = ramp(sky, y+6)
        p.line(c, x,y, x+rng.randint(5,48),y, w=rng.randint(1,2))
    p.line("#9a99e3", 223,32, 242,32)
    p.line("#70a0d9", 218,34, 251,34)
    p.line("#9a99e3", 252,35, 267,35)
    horizon = [("#352b70", "#403c8d", "#a75da7"), ("#41307a","#58439b","#df65ac")]
    skyline(p, 440, 98, 1, 50, horizon, ["#7f76d9","#fb89c5","#6da6f3","#ffbba5"])
    tower(p.at(211,29))
    skyline(p, 440, 104, 1, 351,
            [("#151345","#292464","#524987"),("#232059","#2d296c","#6542a1")],
            ["#79d0fa","#8563cb","#f9ae86","#ff608c","#7d99fa"])
    for x,y,w in [(11,73,19), (47,62,14), (85,70,16), (169,68,18), (246,61,11),
                  (257,53,13), (279,72,17), (431,58,11)]:
        p.box("#161842", x,y,x+w,99)
        p.line("#7f60b1", x,y,x+w,y)
        p.line("#f15f89", x+1,y-4,x+1,y-1)
        for dy in range(y+4, 95, 4):
            for dx in range(x+2,x+w-2,4):
                p.line(rng.choice(["#5948a6","#8cabf0",ORANGE, "#292564"]), dx,dy,dx+2,dy)
    # Wires recede behind the buildings and the title.
    for v in [0,4,12]:
        for x in range(305):
            y = round(14+v+45*(1-((x-135)/180)**2))
            p.dot("#29215a", x,y)
    for x in [14, 176, 282, 440]:
        p.line(NIGHT, x,76, x,109, w=3)
        p.line(NIGHT, x-6,78, x+7,78, w=2)
        p.line(NIGHT, x-4,79, x,83, x+4,79)
    p.line("#1b184b", 0,80, 446,80)
    p.box(INK, 0,100, WIDTH,110)
    p.line("#6c5994", 0,101, WIDTH,101)
    p.line(VIOLET, 0,106, WIDTH,106)
    for x in range(-8,460,21):
        p.line(BLUE, x,108, x+6,102, x+14,108)
    return view


def outside(p, t):
    rng = Random(8)
    for i in range(90):
        x, y = rng.randrange(440), rng.randrange(67)
        if (x-246)**2+(y-26)**2 < 14**2:
            continue
        brightness = sin(TAU*(2*t+i*.239))
        c = WHITE if brightness > .89 else (ICE if brightness > 0 else "#8a73d4")
        if i%5 == 0 and brightness > .62:
            p.star(c, x,y)
        else:
            p.dot(c, x,y)
    if sin(TAU*t*4) > .18:
        p.star(RED, 211,29)
        p.dot(WHITE, 211,29)
    for i in range(6):
        train_car(p.at((round(756*t)+126)%756-308+i*50, 83), i)


def train_car(p, index):
    p.box(INK, -4,12, 48,15)
    p.box("#5b5686", 0,1, 47,15, edge=INK)
    p.box("#9584ae", 1,2, 46,11)
    p.line(ICE, 2,1, 45,1)
    p.box("#dc3467", 1,10, 46,11)
    p.line(PINK, 1,10, 46,10)
    p.line(BLUE, 1,13, 45,13)
    if not index % 2:
        p.box(BLUE, 16,-1, 30,0)
    for x in [3, 16, 24, 37]:
        p.box(DEEP, x,3, x+6,9)
        p.box("#ffb263", x+1,4, x+5,8)
        p.line("#ffeeb2", x+1,4, x+5,4, w=2)
        if (index+x)%3 == 0:
            p.box(BLUE, x+2,7, x+3,8)
    for x in [10,31]:
        p.box(BLUE, x,3, x+4,13)
        p.box(PEACH, x+1,4, x+3,8)
        p.dot(WHITE, x+1,5)
    if index == 5:
        p.poly(INK, 43,1, 48,3, 51,11, 49,15, 44,15)
        p.line(ICE, 45,3, 47,7)
        p.line(GOLD, 48,10, 56,10)
        p.star(WHITE, 50,10)
    elif index == 0:
        p.line(RED, -6,11, 2,11)


def shelves(p):
    p.box("#39204c", 441,0, 511,116)
    p.box("#231639", 448,0, 510,110)
    rng = Random(38)
    for y in [12, 50, 88]:
        x = 450
        while x < 508:
            w, h = rng.randint(4,8), rng.randint(16,31)
            c = rng.choice(["#3c3d71", "#5f3775", "#87385c", "#445594",
                            "#a94f65", "#a4554f", "#386280"])
            p.box(c, x,y-h, x+w,y-1, edge=INK)
            p.line(mix(c, WARM, .4), x+1,y-h+2, x+1,y-2)
            p.line(mix(c, PEACH, .7), x+1,y-5, x+w-1,y-5)
            if w > 5:
                p.line(mix(c, PEACH, .5), x+3,y-h+4, x+3,y-h+9)
            x += w+1
        p.box("#401b3d", 445,y, 511,y+6, edge=INK)
        p.line(BRICK, 445,y, 511,y)
        p.line(WARM, 446,y+1, 482,y+1)
    p.box("#221238", 438,0, 447,110)
    p.line("#ab4b67", 438,0, 438,112)
    p.line(BRICK, 443,0, 443,110)


def vines(p):
    for x,y,h in [(478,0,25), (456,0,44), (444,0,31), (434,0,21),
                  (423,0,12), (507,0,63), (496,0,41)]:
        for j in range(h):
            dx = round(sin(j*.29 + x)*2)
            p.dot("#1c5961", x+dx,y+j)
            if j%5:
                continue
            s = -1 if j%10 else 1
            q = p.at(x+dx,y+j)
            q.poly("#18516a", 0,0, s*5,-1, s*7,2, s*5,8, s*2,6, edge=INK)
            q.line("#289477", 0,0, s*4,1, s*5,4)
            q.line("#50c48e", s,0, s*4,0)


def lantern(p, t):
    # A little nod to the team name.
    p.line(INK, 0,-25, 0,4, w=2)
    p.line(WARM, 1,-24, 1,1)
    p.oval(INK, 0,18,14,18)
    p.oval("#d83850", 0,18,13,17)
    p.oval(ORANGE, 0,17,10,16)
    p.oval("#ffc35b", -1,16,7,14)
    p.oval("#ffe497", -2,14,4,11)
    for y in [6, 10, 14, 18, 22, 26, 30]:
        n = 12-abs(18-y)//3
        p.line("#f3743e", -n,y, n,y)
        p.line("#ffb649", -n//2,y, n//2,y)
    for y in [-1,32]:
        p.box(INK, -8,y, 8,y+4)
        p.line(WARM, -6,y+2, 5,y+2)
    dx = round(2*sin(t*TAU*2))
    p.line(INK, 0,36, dx,46, w=2)
    p.oval(GOLD, dx,41,2)
    p.poly(RED, dx,45, 2*dx-3,54, 2*dx+2,53, dx+1,45)
    p.line(PEACH, dx,45, 2*dx,53)


def desk(p):
    p.box("#241339", 0,108, WIDTH,143)
    p.line("#6e4383", 0,109, WIDTH,109)
    p.box("#542745", 0,112, WIDTH,139)
    p.box(WOOD, 0,115, WIDTH,137)
    p.line(BRICK, 0,115, WIDTH,115)
    p.line("#b65961", 0,138, WIDTH,138)
    p.line("#ec866c", 0,139, WIDTH,139)
    rng = Random(132)
    for _ in range(68):
        x, y = rng.randint(0,500), rng.randint(116,137)
        p.line(rng.choice(["#56233e","#803b55","#633055"]), x,y, x+rng.randint(10,50),y)
    p.poly("#a04757", 269,115, 417,115, 479,136, 195,136)
    p.poly("#b4535c", 289,116, 409,116, 434,131, 235,131)
    p.line(WARM, 217,136, 391,136)
    for x in [0, 274]:
        p.box("#241536", x,0, x+6,108)
        p.line("#4b3463", x+1,0, x+1,108)
        p.line("#7a4d8f", x+6,0, x+6,108)
    p.line("#4a2c58", 0,0,440,0, w=3)


def books(p):
    p.oval("#361b3a", 4,4,36,3)
    for x,y,w,c in [(-24,-6,58,RED),(-19,-13,54,SEA),(-26,-21,55,ORANGE)]:
        p.box(c, x,y, x+w,y+7, edge=INK)
        p.box("#deb095", x+4,y+2, x+w-2,y+5)
        p.line("#876283", x+6,y+4, x+w-2,y+4)
        p.line(WHITE, x+6,y+2, x+w-3,y+2)
        p.line("#50315c", x+2,y+6, x+w,y+6)
        p.line(GOLD, x+1,y+1, x+6,y+1)
    p.line(RED, 15,-18, 17,-11, w=2)


def mug(p, t):
    p.oval("#351933", 1,1,18,3)
    p.oval(INK, 11,-11,7,8)
    p.oval(PEACH, 11,-11,6,7)
    p.oval(WOOD, 11,-11,4,5)
    p.poly(INK, -12,-20, 12,-20, 10,-2, 7,1, -8,1, -11,-2)
    p.poly("#63a8bd", -10,-19, 10,-19, 9,-3, 6,0, -7,0, -10,-3)
    p.poly("#b2f4ea", -7,-17, 10,-17, 9,-3, 7,-1, -2,-1, -6,-4)
    p.line(WHITE, 8,-16, 7,-5)
    p.oval(WHITE, 0,-19,11,3)
    p.oval("#54243e", 0,-19,9,2)
    p.line(WARM, -8,-19, -3,-20)
    p.poly(RED, -4,-11, -2,-13, 0,-11, 2,-13, 4,-11, 4,-9, 0,-5, -4,-9)
    for i in range(2):
        for z in range(22):
            if (z+round(t*72)+i*6)%12 < 3:
                continue
            dx = round(2.5*sin(z*.35 - TAU*3*t + i))
            c = "#ffe5c5" if z < 9 else ("#dfa6c5" if z < 16 else "#b586be")
            p.dot(c, dx+6*i-3, -23-z)


def diecast(p):
    """A very small version of the coupe from the opening shot."""
    p.oval("#451d3c", 32,1,42,3)
    p.poly(INK, -1,-11, 10,-14, 21,-20, 37,-20, 47,-14, 59,-12, 64,-7,
           65,-2, 0,-2)
    p.poly("#ebf9f1", 1,-11, 12,-13, 22,-19, 36,-19, 46,-13, 58,-11, 63,-7,
           62,-4, 1,-4)
    p.poly("#303562", 15,-13, 23,-18, 35,-18, 43,-13)
    p.line(LILAC, 24,-18, 21,-14)
    p.line(INK, 27,-18, 26,-13)
    p.line(ICE, 36,-18, 42,-14)
    p.line(INK, 0,-15, 9,-15, w=2)
    p.line(WHITE, 0,-16, 9,-16)
    p.line(INK, 5,-15, 5,-11)
    p.line("#4f78ae", 2,-6, 61,-6, w=3)
    p.line(MINT, 16,-10, 24,-7, 37,-7)
    p.line(RED, 0,-10, 6,-10, w=2)
    p.line(RED, 33,-10, 30,-6, w=2)
    p.line(ORANGE, 36,-10, 33,-6, w=2)
    p.box(INK, 54,-14, 58,-11)
    p.box(GOLD, 56,-13, 58,-12)
    p.line(ORANGE, 59,-9, 62,-9)
    p.line(INK, 58,-6, 64,-6)
    p.line(ICE, 15,-4, 48,-4)
    for x in [12,50]:
        p.oval(INK, x,-4,5)
        p.oval("#ae5455", x,-4,3, edge=GOLD)
        p.star(PEACH, x,-4,2)
        p.dot(WHITE, x,-4)


def keyboard(p):
    p.poly("#432037", 5,0, 96,0, 105,11, 102,15, -8,15)
    p.poly("#995265", 4,0, 95,0, 104,10, 103,14, -7,14, -7,10)
    p.poly("#ffc59f", 4,0, 95,0, 103,10, -6,10)
    p.line(WHITE, -5,10, 102,10)
    p.line(WARM, -6,12, 102,12)
    for row in range(3):
        for k in range(15):
            x, y = 6+6*k-row*2, row*3+1
            if row == 2 and 4 <= k <= 9:
                continue
            c = "#724662" if k not in [0,14] else ("#d8475f" if k == 0 else "#217685")
            p.box(c, x,y, x+4,y+1)
    p.box("#785270", 27,7, 59,8)
    p.line(LILAC, 31,7, 58,7)


def monitor(p):
    p.oval("#3d1c36", 60,102,85,5)
    p.box(INK, 33,87, 103,102)
    p.box("#905878", 35,89, 101,101)
    p.line("#e89c87", 41,101, 91,101)
    p.poly(INK, 0,5, 5,0, 126,0, 142,10, 142,88, 130,98, 5,98, 0,93)
    p.poly("#99506a", 4,7, 7,2, 124,2, 140,11, 140,87, 129,96, 6,96, 2,92)
    p.poly("#e09a8c", 5,3, 123,3, 128,7, 128,89, 125,93, 4,93, 2,90, 2,6)
    p.poly("#ffd4ac", 5,3, 123,3, 126,6, 126,88, 123,91, 5,91, 3,88, 3,6)
    p.line(WHITE, 5,6, 123,6)
    p.line(WHITE, 3,8, 3,85)
    p.line("#955072", 5,93, 126,93)
    p.line("#b16b78", 129,9, 129,90)
    for i in range(11):
        p.line("#522344", 132,12+i*3, 138,15+i*3)
    p.poly("#b06371", 8,13, 12,9, 116,9, 121,14, 121,74, 116,79, 12,79, 8,75)
    p.poly(INK, 10,15, 14,11, 115,11, 119,15, 119,73, 115,77, 14,77, 10,73)
    p.poly(LCD, 13,17, 17,14, 112,14, 116,18, 116,70, 112,74, 17,74, 13,70)
    p.line("#4a839b", 14,18, 17,15, 111,15)
    p.line("#315878", 115,20, 115,68, 111,73, 19,73)
    for y in range(19,72,3):
        p.line("#16334b", 15,y, 114,y)
    for i in range(9):
        p.line(WOOD, 12+i*3,83,12+i*3,87)
    p.box("#ad6574", 56,83,74,87)
    p.line(WHITE, 59,85,71,85)
    p.box(INK, 97,84,102,86)
    p.line(MINT, 98,85,101,85)
    p.box(WOOD, 107,82,118,88)
    p.box("#d77c76", 108,82,117,86)
    p.line(WHITE, 109,82,116,82)


def assistant(p, t):
    y = round(1.5*sin(TAU*t*4))
    p = p.at(0,y)
    p.line(ICE, 0,-9, 0,-14, w=2)
    p.oval(GOLD, 0,-15,2)
    p.box(SEA, -15,-4, 15,5, edge=INK)
    p.box(MINT, -14,-2, 14,3)
    p.poly(ICE, -12,-6, -8,-10, 8,-10, 12,-6, 12,6, 8,10, -8,10, -12,6)
    p.poly("#27798d", -9,-5, -7,-7, 7,-7, 9,-5, 9,5, 7,7, -7,7, -9,5)
    p.box(INK, -8,-5,8,5)
    for dx in [-4,4]:
        if .88 < (t*4)%1 < .98:
            p.line(MINT, dx-1,0, dx+1,0)
        else:
            p.box(MINT, dx-1,-2, dx+1,1)
            p.dot(WHITE, dx-1,-2)
    p.line(PINK, -1,3, 1,3)
    p.line(WHITE, -8,-9, 6,-9)
    p.line(MINT, -8,9, 7,9)


def calendar(p, phase):
    p.box(INK, -14,-13,14,14)
    p.box("#e7ebed", -13,-12,13,13)
    p.box(RED, -13,-12,13,-6)
    for x in [-8,8]:
        p.line(INK, x,-15, x,-10, w=3)
        p.line(WHITE, x,-14, x,-11)
    for i in range(3):
        for j in range(4):
            p.box("#8297b1", -10+j*6,-3+i*5, -7+j*6,-1+i*5)
    p.box(RED, -6,0, 0,5)
    if phase > .36:
        p.oval("#13847f", 10,8,9, edge=INK)
        p.line(WHITE, 5,8, 9,12, 15,4, w=3)


def groceries(p, phase):
    for i,x in enumerate([-8, 0, 7]):
        if phase < .12*i:
            continue
        dy = round(-9*max(0, 1-(phase-.12*i)*6))
        q = p.at(x,dy)
        if i == 0:
            q.line(INK, 0,-12, 1,1, w=8)
            q.line("#ef9f4f", 0,-12, 1,1, w=6)
            q.oval(GOLD, 0,-12,3)
            q.line(WHITE, -2,-9, 1,-10)
            q.line(WHITE, -2,-5, 1,-6)
        elif i == 1:
            q.oval(RED, 0,-3,6)
            q.line(INK, 0,-7, 0,-12, w=2)
            q.line("#27c786", 1,-10, 4,-12, w=3)
            q.dot(WHITE, -3,-5)
        else:
            q.poly("#42b779", 1,5, -4,-9, 0,-7, 1,-14, 5,-9, 9,-10)
            q.line("#b6e55e", 2,-8, 2,0, w=2)
    p.poly("#e4904e", -14,-2,14,-2,11,14,-11,14, edge=INK)
    p.box(GOLD, -14,-2,14,1)
    p.line(WHITE, -13,-2,13,-2)
    p.line(INK, -6,0, -5,5, -3,7, 3,7, 5,5, 6,0, w=2)


def health(p, phase):
    large = int(sin(phase*TAU*3) > .42)
    p.oval(RED, -6,-4,8+large)
    p.oval(RED, 6,-4,8+large)
    p.poly(RED, -14-large,-4, 14+large,-4, 13,2, 0,15+large, -13,2)
    p.line(PINK, -11,-6, -8,-9, -5,-9, w=2)
    p.line(WHITE, -10,-7, -8,-9)
    p.line(INK, -18,2, -7,2, -3,-5, 1,8, 5,-1, 7,2, 18,2, w=4)
    p.line(ICE, -18,2, -7,2, -3,-5, 1,8, 5,-1, 7,2, 18,2, w=2)
    p.star(WHITE, round(34*phase)-17,2)


def screen(p, t):
    assistant(p.at(37,43), t)
    phase = (3*t)%1
    p.poly(SEA, 57,32, 61,26, 99,26, 105,32, 105,56, 100,61, 61,61, 57,57,
           57,49, 51,46, 57,42)
    p.poly("#215373", 58,33, 62,27, 98,27, 104,32, 104,55, 99,59, 62,59,
           58,56, 58,48, 53,46, 58,43)
    if phase > .74:
        for i in range(3):
            dy = round(3*sin(phase*TAU*4-i*1.3))
            p.oval(MINT if dy<0 else ICE, 71+10*i,43+dy,3)
    else:
        feature = (calendar, groceries, health)[int(t*3)%3]
        feature(p.at(81,43), phase/.74)
    for i in range(3):
        p.line(GOLD if i == int(t*3)%3 else SEA, 54+9*i,68, 59+9*i,68, w=2)


def cat(p, t):
    # The cat breathes, twitches an ear and idly taps the desk with its tail.
    p.oval("#431a3a", 0,0,45,6)
    dy = round(sin(TAU*t*2))
    p.oval(INK, 7,-15+dy,29,17)
    p.oval("#dc6f45", 7,-15+dy,28,16)
    p.oval("#ffae58", 3,-17+dy,23,13)
    p.arc("#ffda80", 8,-16+dy,15, 241,300)
    p.poly("#cb513e", 0,-29+dy, 8,-31+dy, 6,-20+dy)
    p.poly("#cb513e", 11,-31+dy, 18,-29+dy, 13,-21+dy)
    p.poly("#cb513e", 21,-28+dy, 26,-25+dy, 19,-20+dy)
    p.line(PEACH, -2,-30+dy, 10,-31+dy, 21,-28+dy)
    p.oval(INK, -21,0,12,4)
    p.oval("#ffd38b", -21,0,11,3)
    p.oval("#ffdda1", -11,0,8,3)
    ear = 2*int(.71<t<.75)
    p.poly(INK, -34,-13, -32,-32, -20,-26, -14,-26, -4-ear,-32, -2,-14,
           -6,-6, -16,-2, -28,-5)
    p.poly(ORANGE, -32,-14, -31,-29, -23,-24, -13,-24, -5-ear,-29, -4,-13,
           -9,-7, -17,-4, -28,-7)
    p.poly(PINK, -30,-26, -24,-22, -30,-18)
    p.poly(PINK, -7,-26, -7,-18, -12,-22)
    p.oval("#ffb458", -18,-14,15,10)
    p.poly("#c25245", -24,-23, -20,-24, -21,-17)
    p.poly("#c25245", -18,-24, -14,-24, -17,-18)
    p.oval("#ffde9f", -19,-9,11,5)
    for x in [-25,-12]:
        p.line(INK, x-3,-15, x-1,-13, x+1,-13, x+3,-15, w=1)
    p.line("#812849", -20,-11, -18,-10, -17,-11)
    p.line("#8c374c", -21,-8, -19,-9, -17,-8)
    for s in [-1,1]:
        p.line(WHITE, -18+s*11,-10, -18+s*19,-12)
        p.line(WHITE, -18+s*11,-9, -18+s*18,-8)
    # Draw the tail in bands, from its root out to the tip.
    for i in range(38):
        k = i/37
        x = round(32-35*k)
        y = round(-12+12*sin(k*1.8)+k*k*4*sin(TAU*2*t))
        p.oval(INK, x,y,5)
    for i in range(38):
        k = i/37
        x = round(32-35*k)
        y = round(-12+12*sin(k*1.8)+k*k*4*sin(TAU*2*t))
        c = "#ffd398" if i>31 else ("#ba503f" if i%12<5 else "#f18e46")
        p.oval(c, x,y,4)
        p.dot(PEACH, x,y-4)


def family_nexus(t):
    image = window().copy()
    p = Pen(image)
    outside(p, t)
    desk(p)
    shelves(p)
    vines(p)
    lantern(p.at(278,18), t)
    title(p, "FAMILY", 28,8,26,6)
    title(p, "NEXUS AI", 15,41,27,0)
    books(p.at(18,123))
    diecast(p.at(93,128))
    mug(p.at(248,127), t)
    monitor(p.at(293,14))
    screen(p.at(293,14), (t+1/6)%1)
    keyboard(p.at(299,120))
    cat(p.at(462,126), t)
    return image
