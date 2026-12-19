"""Pixel sprites for the skill tiles, work links and helmet signature."""

from math import cos, sin

from PIL import Image

from banner import AQUA, CORAL, PANEL, TEXT
from bike import helmet
from pixels import (BLUE, DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED,
                    TAU, WHITE, Pen, mix, ramp)
from room import cat, diecast

LILAC = "#b195ff"
WARM_ROOF = "#b66a55"


def python(p, t):
    for side in (0, 1):
        head = Image.new("RGBA", (32,32))
        q = Pen(head)
        primary, shade, edge = (
            ("#58b6ff", "#3463c4", "#a9ebff") if not side
            else ("#ffd45f", "#ed8940", "#fff1a1")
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
    p.line("#6bbcff", 3,26, 7,28, 22,28, 28,26, w=2)
    p.line(ICE, 7,27, 22,27)
    p.oval("#ff8048", 24,18,5,5)
    p.oval(PANEL, 24,18,3,3)
    p.poly("#ff693b", 5,13, 24,13, 23,21, 19,25, 10,25, 6,21)
    p.poly("#bf394c", 5,14, 10,14, 10,21, 14,25, 10,25, 6,21)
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
    p.box("#546aa9", 1,5, 30,26)
    p.box("#6eb2ff", 2,4, 29,25)
    p.box("#233674", 3,9, 28,23)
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
    p.poly("#9966fa", 2,9, 16,1, 29,8, 29,23, 16,31, 2,23)
    p.poly("#5835a4", 2,23, 16,15, 29,22, 16,31)
    p.poly("#7f4fda", 29,8, 16,15, 29,23)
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
        front = mix("#23558b", "#189caa", i/2)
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
    p.line(INK, 0,-8, 0,-13, w=2)
    p.oval(INK, 0,-13,2)
    p.oval(GOLD if t < .5 else CORAL, 0,-13,1)
    p.box(INK, -15,-3, 14,5)
    p.box(CORAL, -14,-2, 13,3)
    p.poly(INK, -13,-5, -9,-9, 8,-9, 12,-5, 12,6, 8,10, -9,10, -13,6)
    p.poly("#abe6ff", -11,-4, -8,-7, 7,-7, 10,-4, 10,5, 7,8, -8,8, -11,5)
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
    p.line("#2faea5", -8,13, 7,13)


def home(p, t):
    p.box("#80f4dc", 0,0, 47,47)
    p.box("#54dfc8", 0,31, 47,47)
    p.line("#3fc6bc", 2,40, 45,40, w=3)
    p.oval("#24748c", 24,41,19,1)
    p.poly(INK, 4,24, 20,10, 37,25, 34,25, 34,40, 7,40, 7,25)
    p.poly("#ffeac8", 9,24, 20,15, 32,24, 32,38, 9,38)
    p.poly("#feb280", 24,22, 32,26, 32,38, 24,38)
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


def savings(p, t):
    p.box("#ffbe64", 0,0,47,47)
    p.box("#ff995c", 0,34,47,47)
    p.oval("#c15550", 23,41,19,2)
    # A coin turns edge-on, then drops through the slot.
    y = 8+round(max(0,(t-.58)*36))
    r = max(1,round(abs(cos(TAU*t))*6))
    p.oval(INK, 24,y,r+1,7)
    p.oval(GOLD, 24,y,r,6)
    if r>2:
        p.oval(ORANGE, 24,y,r-2,4)
        p.line(WHITE, 24,y-2, 24,y+2, w=2)
    p.line(WHITE, 24-r,y-2, 24-r,y+1)
    if y < 10:
        p.star(WHITE, 11,10,2)
    q = p.at(0,int(t>.85))
    for x in [12,29]:
        q.box(INK, x,34, x+6,41)
        q.box("#e76a88", x+2,35, x+4,39)
    q.line(DEEP, 38,28, 43,25, 43,22, 41,22, 41,25, 45,25, w=2)
    q.oval(INK, 23,28,17,12)
    q.oval("#e16589", 23,28,15,10)
    q.oval("#ff99a0", 22,26,14,8)
    q.poly(INK, 9,23, 10,13, 19,18, 16,22)
    q.poly("#f56684", 11,22, 12,16, 17,19)
    q.box(INK, 3,26, 11,34)
    q.box("#ff8ba0", 5,28, 10,32)
    q.line(INK, 7,29, 7,31)
    q.box(INK, 13,24, 15,26)
    q.dot(WHITE, 13,24)
    q.line(RED, 15,30, 17,30, w=2)
    q.line(INK, 19,20, 29,20, w=2)
    q.line(WHITE, 22,22, 28,22)
    q.line("#ffd3b1", 30,24, 33,26, w=2)
    if .37 < t < .8:
        q.star(WHITE, 38,9,2)


def sunset(p, t):
    sky = [(0,"#393289"), (20,"#d451a5"), (35,"#ff9652")]
    for y in range(45):
        p.line(ramp(sky, y//3*3), 0,y,71,y)
    p.oval("#ffbb64", 47,24,18)
    p.oval("#fff2a2", 47,23,16)
    for x,y in [(15,9),(24,16),(6,22),(66,6)]:
        p.star(WHITE if sin(TAU*t+x)>.3 else "#d08acd", x,y)
    p.line("#ffae6b", 25,26, 62,26)
    p.line("#ffae6b", 41,28, 68,28)
    p.poly("#684594", 0,37, 23,20, 45,35, 66,25, 71,29, 71,45, 0,45)
    p.poly("#ffc68b", 9,30, 22,20, 25,20, 36,29, 23,24, 19,27, 20,24)
    for i in range(13):
        x, y = 6*i, 29+(i*17)%10
        p.box(BLUE, x,y, x+4,45)
        p.line(ORANGE, x+1,y+2, x+3,y+2)
        p.dot(ICE, x+2,y+4)
    p.box(INK, 0,43,71,71)
    p.line(PINK, 0,44,71,44)
    p.line("#7b4998", 0,50,71,50)
    for x in range(-round(t*144)%24-24,72,24):
        p.line(CORAL, x,65,x+13,65, w=2)
        p.line(LILAC, x+6,69,x+11,69)
    diecast(p.at(4+round(2*sin(TAU*t)),59))
    p.line(WHITE, 62,46,71,46)
    p.line(RED, 0,49,9,49)


def after_hours(p, t):
    for y in range(68):
        c = ramp([(0,"#181756"), (34,"#7554bc"), (61,"#fb7893")], y//4*4)
        p.line(c, 0,y,83,y)
    p.oval("#989bea", 60,19,12)
    p.oval(WHITE, 60,19,10)
    p.line("#9986dc", 54,22,74,22)
    for i in range(14):
        x, y = 6*i, 37+(i*19)%15
        p.box(DEEP, x,y, x+5,66)
        for j in range(4):
            p.line(GOLD if j%3 else PINK, x+1,y+3+j*4, x+2,y+3+j*4)
    p.box("#713454", 0,64,83,83)
    p.line(CORAL, 0,66,83,66)
    p.line("#ca6765", 0,80,83,80)
    for i in range(18):
        x, y = i*31%83, i*13%29 + 3
        if (x-60)**2+(y-19)**2>192:
            if sin(TAU*t+x)>.4:
                p.star(ICE, x,y)
            else:
                p.dot(LILAC, x,y)
    cat(p.at(42,72), t)
    for i in range(2):
        z = (t+i/2)%1
        x, y = 17+round(11*z), 30-round(z*21)
        p.line(WHITE, x,y, x+4,y, x,y+4, x+4,y+4, w=1)


def signature(p, t):
    helmet(p.at(-94,2))
    if t < .38:
        x = round(28+t*42)
        p.line(WHITE, x,19, x-4,24, w=2)
        p.star(WHITE, x,19,1)
    if .58 < t < .81:
        p.star(GOLD, 6,8,3)
