"""The near lane. The rider, suspension, wheels and scarf move independently."""

from math import sin

from pixels import (BLUE, DEEP, GOLD, ICE, INK, MINT, ORANGE, PINK, RED, SKY,
                    TAU, WHITE)

RUBBER = "#070812"
STEEL = "#7f8bc4"
LILAC = "#c9d0f5"
HOT = "#8fe9ff"
FLAME = "#3f7cff"
WINE = "#3a2a9e"
OXIDE = "#241b6b"
LEATHER = "#161b3d"
TEAL = "#1aa7d9"


def wheel(p, t, front):
    p.oval(RUBBER, 0,0,26)
    p.arc("#1b1a48", 0,0,25, 20,160, w=2)
    p.arc("#6f74c8", 0,0,25, 12,54)
    p.arc("#4a4fae", 0,0,25, 112,186)
    p.arc("#343a8a", 0,0,25, 193,345)
    p.arc("#8fe9ff", 0,0,26, 310,357)
    p.oval("#1a2a66", 0,0,19, edge=FLAME)
    p.oval(RUBBER, 0,0,17, edge=WINE)
    for i in range(5):
        a = TAU*(i/5 + 2*t)
        p.spoke("#2e3178", 0,0,a, 4,17, w=4, sweep=.29)
        p.spoke("#7f8fe0", 0,0,a, 5,17, w=1, sweep=.39)
        p.spoke(RUBBER, 0,0,a-.09, 6,18, w=2, sweep=.18)
        p.spoke(ORANGE, 0,0,a+.29, 18,19)
    p.arc(ORANGE, 0,0,19, 330,411)
    p.arc(HOT, 0,0,19, 104,183)
    p.arc(PINK, 0,0,19, 209,283)
    radius = 12 if front else 9
    p.oval("#7c88c4", 0,0,radius, edge=LILAC)
    p.oval(INK, 0,0,radius-3)
    for i in range(8):
        a = TAU*(i/8 + 1*t)
        p.spoke(DEEP, 0,0,a, radius-2,radius-1)
        p.spoke("#a9b6ea", 0,0,a, 3,radius-3, w=1, sweep=.25)
    p.oval(ORANGE, 0,0,5, edge=INK)
    p.oval(BLUE, 0,0,3, edge=GOLD)
    p.dot(WHITE, 0,0)
    if front:
        p.poly(WINE, -15,-5, -9,-8, -7,-4, -7,3, -13,4, -15,1, edge=INK)
        p.line(RED, -13,-4, -11,-4, -11,1, w=2)
        p.line(GOLD, -12,-4, -12,-1)


def chassis(p):
    # Linkage, rear shock, swingarm and frame.
    p.poly(RUBBER, 38,103, 57,99, 76,77, 93,87, 98,109, 81,112, 38,113)
    p.line(WINE, 42,111, 86,111, w=3)
    p.line(STEEL, 39,108, 76,101, 83,90, w=3)
    p.line(BLUE, 39,110, 77,104, w=2)
    p.line(LILAC, 46,107, 68,103)
    p.line(INK, 60,90, 74,68, w=6)
    for i in range(6):
        x, y = 57+2*i, 90-3*i
        p.line(RED, x,y, x+6,y+3, w=2)
        p.line(GOLD, x+2,y, x+5,y+1)
    p.poly(INK, 26,59, 39,62, 76,77, 87,83, 67,84, 39,72)
    p.line(BLUE, 35,65, 62,75, 79,78, w=3)
    p.line(STEEL, 32,63, 52,73)
    p.line(OXIDE, 43,69, 62,81, w=3)
    # Front fork and mudguard.
    p.poly(INK, 134,67, 142,58, 166,106, 163,112, 157,112)
    p.line(LILAC, 140,64, 159,103, w=4)
    p.line(STEEL, 140,68, 157,103, w=2)
    p.line(GOLD, 140,68, 150,90, w=5)
    p.line(WHITE, 142,68, 152,89)
    p.poly(INK, 134,92, 144,82, 157,78, 171,79, 181,84, 186,91, 176,87,
           164,85, 152,89, 149,94, 140,98)
    p.poly(WINE, 136,92, 146,83, 161,79, 170,80, 180,85, 164,84, 153,87, 142,94)
    p.poly(HOT, 145,84, 155,81, 165,80, 176,83, 161,83)
    p.line(GOLD, 159,80, 169,80, 178,84)
    p.line(RED, 145,88, 156,84)
    p.line(INK, 153,88, 161,108, w=6)
    p.line(STEEL, 154,88, 162,108, w=3)
    p.line(WHITE, 156,89, 162,104)
    for x,y in [(38,108), (162,108)]:
        p.oval(BLUE, x,y,4,edge=INK)
        p.oval(LILAC, x,y,2)
        p.dot(INK, x,y)


def exhaust(p):
    p.line(RUBBER, 105,113, 87,118, 70,116, 42,106, w=8)
    p.line(STEEL, 105,113, 87,118, 70,116, 42,106, w=4)
    p.line(GOLD, 97,116, 85,117, 71,115, 42,105)
    p.poly(INK, 10,88, 18,87, 59,100, 70,109, 64,116, 52,115, 13,102)
    p.poly("#3a3f8a", 14,90, 20,90, 58,102, 67,109, 62,114, 50,112, 15,100)
    p.poly("#1a1c4a", 17,95, 56,106, 61,113, 52,112, 17,100)
    p.line(LILAC, 14,90, 57,103, 64,108, w=2)
    p.line(ICE, 22,92, 48,100)
    p.line("#7f8cff", 21,101, 59,113)
    p.line(INK, 22,90, 20,102, w=3)
    p.line(STEEL, 24,90, 22,102)
    p.line(INK, 54,101, 51,112, w=3)
    p.line(LILAC, 56,102, 54,113)
    p.poly(INK, 11,89, 17,91, 15,100, 11,97, edge=STEEL)
    p.line(WINE, 13,92, 13,97)
    p.line(FLAME, 29,97, 39,100, w=2)
    p.line(WHITE, 31,98, 36,99)


def fairing(p):
    # The slim tail rises well above the rear wheel.
    p.poly(INK, 5,47, 32,51, 54,58, 68,66, 60,74, 18,63, 10,57)
    p.poly(WINE, 10,50, 31,53, 54,60, 63,66, 57,70, 19,61)
    p.poly(HOT, 9,49, 35,54, 57,62, 44,62, 19,56)
    p.line(GOLD, 9,49, 31,53, 44,57)
    p.poly("#d9f4ff", 20,55, 32,58, 47,64, 28,60)
    p.line(INK, 14,56, 22,61, 17,65, 11,65, w=3)
    p.line(RED, 13,57, 22,60, w=3)
    p.line("#ffffff", 12,56, 20,59)
    p.line(FLAME, -18,56, 13,56)
    p.line(PINK, -34,58, 10,58)
    p.line("#8fe9ff", -8,57, 15,57)
    p.poly(RUBBER, 30,51, 46,53, 68,59, 84,58, 83,70, 56,67, 39,58)
    p.line(STEEL, 39,54, 63,60)
    # Tank and engine.
    p.poly(INK, 68,70, 83,54, 98,45, 114,44, 129,54, 138,63, 122,99,
           118,116, 88,118, 76,110, 72,89)
    p.poly(WINE, 76,64, 96,49, 113,46, 127,55, 129,65, 99,78, 81,75)
    p.poly(FLAME, 83,59, 97,48, 111,46, 125,54, 114,64, 105,65, 92,61)
    p.poly(HOT, 92,54, 102,48, 114,48, 123,54, 103,51)
    p.line(GOLD, 98,49, 111,47, 119,50)
    p.poly(WHITE, 101,60, 120,56, 111,61, 103,62)
    p.line(ORANGE, 105,64, 114,62)
    p.oval("#2c2f6e", 94,97,16, edge=RUBBER)
    p.oval(LEATHER, 94,97,13, edge=STEEL)
    p.oval(INK, 94,97,9, edge=BLUE)
    p.oval("#3a3f8a", 94,97,6, edge="#8f9fe8")
    p.line("#a9b8ff", 91,94, 96,94)
    for x,y in [(94,85),(82,96),(93,109),(101,104)]:
        p.dot(LILAC, x,y)
    # Tinted windshield and the far mirror.
    p.poly(INK, 131,54, 132,36, 141,38, 151,44, 173,58, 148,65)
    p.poly("#16347a", 134,39, 142,41, 163,54, 140,50)
    p.poly("#3f6fd8", 139,40, 150,45, 162,54, 155,52)
    p.line(ICE, 134,37, 143,40, 165,54)
    p.line(WHITE, 139,39, 147,42)
    p.line(INK, 152,54, 157,44, 164,42, w=3)
    p.poly(INK, 159,41, 169,40, 167,45, 160,46)
    p.line(HOT, 161,42, 167,41)
    # Front cowl, headlamp and belly pan.
    p.poly(RUBBER, 85,112, 108,104, 118,82, 119,68, 134,50, 144,49, 170,56,
           179,64, 172,73, 156,74, 141,82, 131,110, 125,121, 81,120, 71,115)
    p.poly(WINE, 84,114, 105,106, 118,85, 121,68, 136,52, 149,52, 170,58,
           176,64, 170,71, 154,72, 139,82, 128,111, 120,119, 88,118)
    p.poly(FLAME, 93,115, 117,101, 126,81, 121,70, 132,58, 156,54, 171,59,
           175,64, 158,68, 133,82, 119,113)
    p.poly(HOT, 122,72, 136,53, 148,53, 171,59, 151,59)
    p.line(GOLD, 137,52, 148,52, 169,58)
    p.poly(ORANGE, 122,72, 147,59, 166,58, 142,63)
    p.poly(INK, 151,60, 175,61, 177,65, 170,70, 159,68)
    p.poly(GOLD, 155,61, 174,62, 175,65, 169,68, 160,66)
    p.poly(WHITE, 158,62, 174,62, 175,64, 169,66, 163,65)
    p.line("#ffffff", 164,63, 178,63)
    p.line(ORANGE, 145,69, 151,68)
    p.poly(OXIDE, 111,102, 118,74, 142,68, 127,83, 119,100)
    p.poly(INK, 113,99, 120,76, 136,72, 126,81)
    p.line(ORANGE, 125,81, 134,79)
    p.line(HOT, 124,84, 131,83)
    p.line(HOT, 123,87, 129,86)
    p.poly(WHITE, 94,113, 119,98, 116,104, 137,84, 125,107, 110,114)
    p.poly(GOLD, 109,114, 125,106, 122,111)
    p.poly(INK, 80,116, 105,116, 127,109, 123,118, 88,119)
    p.line(STEEL, 93,117, 115,116)
    p.line(RED, 79,119, 124,120)
    p.line(GOLD, 124,117, 129,107)
    p.line("#9fe9ff", 137,90, 141,79)


def scarf(p, t):
    # A travelling wave makes the ribbon follow the rider, even at the seam.
    for length, base, amp, phase, colours in [
        (120, 29, 6, 1.8, (OXIDE, WINE, FLAME)),
        (144, 24, 5, .1, (WINE, FLAME, "#8fe9ff")),
    ]:
        for i in range(length):
            q = i / length
            dy = sin(phase + q*10 - TAU*t*5)*amp + 2*sin(phase+q*18-TAU*3*t)
            y = round(base - 6*q + q*dy + 2*sin(phase+9*q-TAU*3*t))
            x = 103-i
            w = round((1-q)**.62 * 7)
            p.line(colours[0], x,y, x,y+w)
            p.line(colours[1], x,y, x,y+max(0,w-2))
            if dy < 2 and w > 0:
                p.dot(colours[2], x,y)


def leg(p):
    p.poly(RUBBER, 54,42, 73,45, 77,55, 92,61, 106,68, 108,77, 103,84, 85,95,
           82,100, 92,105, 89,110, 68,108, 63,103, 70,90, 80,79, 64,74,
           49,68, 44,59, 48,49)
    p.poly(LEATHER, 52,47, 69,49, 74,57, 101,68, 105,74, 98,82, 83,79, 62,71,
           48,63, 47,55)
    p.poly(BLUE, 51,56, 57,53, 80,61, 94,67, 88,71, 72,65, 59,65)
    p.poly("#5f6fc8", 48,57, 55,50, 66,53, 64,58, 56,56, 52,61)
    p.line(ICE, 49,55, 53,50, 59,50)
    p.poly(INK, 60,63, 75,65, 91,73, 83,77, 69,70)
    p.line(STEEL, 73,59, 93,68)
    p.line(HOT, 74,62, 88,68, w=2)
    p.line(ORANGE, 80,69, 91,74)
    p.poly(BLUE, 72,92, 92,76, 100,80, 81,94)
    p.poly(LEATHER, 79,91, 96,77, 99,81, 83,94)
    p.poly(RUBBER, 90,76, 97,68, 103,69, 106,73, 104,80, 96,84, 89,82)
    p.poly("#5a4ab8", 94,74, 99,70, 103,72, 102,78, 96,80)
    p.poly(GOLD, 95,74, 99,70, 103,72, 99,73, 95,78)
    p.line(WHITE, 100,70, 103,71)
    p.poly(INK, 62,101, 72,84, 85,89, 79,98, 83,102, 91,105, 90,109, 66,107)
    p.poly("#2c3478", 65,101, 73,87, 81,90, 75,97, 78,103, 84,106, 68,104)
    p.poly("#e6eeff", 67,100, 72,91, 77,93, 74,99, 78,103, 70,102)
    p.line(RED, 70,94, 77,95, w=2)
    p.line(GOLD, 71,90, 80,93)
    p.line(ORANGE, 72,106, 89,107)
    p.line(STEEL, 65,107, 79,109, w=2)
    p.dot(WHITE, 69,107)


def jacket(p):
    p.poly(RUBBER, 42,53, 52,40, 65,31, 82,23, 95,21, 110,27, 111,38,
           102,45, 81,52, 74,62, 56,57)
    p.poly(LEATHER, 47,51, 60,37, 85,26, 99,27, 106,38, 85,48, 76,52, 67,57)
    p.poly("#3f4a9e", 47,51, 57,37, 74,29, 89,25, 84,37, 68,42, 58,51)
    p.poly("#5fe7ff", 46,48, 54,37, 76,26, 90,24, 86,31, 67,39, 59,39)
    p.poly(GOLD, 49,45, 54,37, 75,26, 91,24, 76,30, 67,35, 56,39)
    p.line(WHITE, 52,39, 59,34, 78,25, 88,24)
    p.poly(INK, 54,51, 76,40, 68,49, 75,48, 68,55)
    p.line(SKY, 54,49, 63,45)
    p.line(STEEL, 55,52, 66,55)
    p.line(GOLD, 75,47, 83,43, w=2)
    p.line(INK, 51,53, 67,58, w=3)
    p.line(STEEL, 56,54, 61,55)
    # Near arm, elbow armour, glove and handlebar.
    p.poly(RUBBER, 83,32, 94,28, 104,32, 108,43, 104,51, 124,50, 132,46,
           142,49, 143,55, 137,59, 126,58, 99,65, 88,63, 84,57, 86,47, 81,39)
    p.poly(LEATHER, 87,36, 97,32, 104,36, 101,51, 94,61, 87,57, 90,47)
    p.poly(GOLD, 84,35, 93,30, 101,33, 104,40, 102,45, 95,42, 88,45)
    p.poly(ORANGE, 87,42, 96,38, 104,39, 102,44, 95,42, 88,45)
    p.line(WHITE, 84,37, 89,32, 94,31)
    p.line(INK, 91,40, 96,35, 99,36, w=2)
    p.line(STEEL, 87,49, 97,44)
    p.poly("#4a58b0", 88,57, 91,48, 98,46, 94,54, 97,59, 93,62)
    p.line(WHITE, 88,52, 91,48)
    p.poly("#1c2466", 97,56, 122,51, 127,56, 101,62, 94,61)
    p.poly(ORANGE, 95,56, 116,51, 120,53, 113,55, 104,55, 101,59, 94,60)
    p.line(GOLD, 97,55, 115,51)
    p.line(WHITE, 96,56, 102,54)
    p.line(INK, 115,52, 118,58, w=2)
    p.line(LILAC, 118,51, 121,57, w=2)
    p.poly(LEATHER, 123,51, 130,48, 137,48, 141,52, 138,56, 132,53, 126,56)
    p.line(RED, 124,50, 131,48, 137,49, w=2)
    p.line(GOLD, 131,48, 135,48)
    p.line(STEEL, 125,56, 134,54, 142,56)
    p.oval(INK, 135,55,3)
    p.oval(LILAC, 135,55,1)


def helmet(p):
    p.poly(WINE, 90,20, 101,17, 113,24, 113,38, 97,32, 90,30)
    p.poly(FLAME, 91,23, 100,20, 109,24, 107,34, 95,29)
    p.line(HOT, 93,26, 105,30)
    p.line(GOLD, 91,22, 100,22)
    p.poly(RUBBER, 98,17, 100,10, 107,3, 115,0, 127,1, 135,6, 140,13,
           142,22, 139,29, 141,35, 136,41, 126,42, 118,37, 110,34, 103,30)
    p.poly("#e9f1ff", 100,17, 103,10, 108,5, 116,2, 126,3, 134,8, 138,14,
           135,22, 120,34, 108,31, 103,26)
    p.poly(WHITE, 102,16, 105,10, 111,5, 116,2, 126,3, 135,9, 136,13, 124,11,
           117,13, 111,18, 106,18)
    p.poly("#7f9be0", 101,17, 105,18, 113,20, 119,32, 111,30, 104,26)
    p.poly(FLAME, 102,15, 105,10, 110,7, 120,5, 111,12, 117,10, 110,16)
    p.line(HOT, 106,11, 113,7, 121,5)
    p.poly(INK, 111,16, 119,10, 129,9, 138,13, 141,21, 139,28, 136,36,
           127,37, 117,30)
    p.poly("#141c52", 116,17, 123,13, 133,13, 139,16, 140,22, 137,29, 128,28)
    p.poly("#1b4bd0", 118,16, 127,13, 137,15, 139,19, 138,25, 127,26, 124,23)
    p.poly(MINT, 119,16, 127,13, 138,16, 133,17, 127,24, 124,21)
    p.poly(ICE, 124,16, 130,14, 133,15, 126,20)
    p.line(WHITE, 130,13, 137,15)
    p.line(ICE, 137,18, 132,24)
    p.line(TEAL, 126,27, 136,29)
    p.line(ICE, 114,18, 122,26)
    p.poly("#c9d9ff", 113,28, 123,31, 138,30, 139,34, 135,39, 127,40, 121,36)
    p.poly(WHITE, 117,30, 127,32, 138,31, 138,34, 126,35)
    p.line(INK, 132,36, 137,34, w=2)
    p.line(RED, 121,35, 128,38, 134,37)
    p.oval(INK, 111,23,5)
    p.oval(STEEL, 111,23,3)
    p.oval(DEEP, 111,23,2)
    p.dot(WHITE, 110,22)
    p.line(ICE, 102,21, 104,25)
    p.line(WHITE, 105,9, 111,4, 116,2, 124,2)


def bike(p, t):
    p = p.at(287+round(6*sin(TAU*t+.6)), 54)
    p.oval(RUBBER, 93,133,107,5)
    p.oval("#1a1450", 99,130,63,4)
    p.line("#3f4fb8", 80,132, 124,132)
    p.line("#2a2f7a", 12,135, 76,135)
    p.line(WINE, 124,136, 180,136)
    p.line("#5a5fd0", 182,132, 246,132, w=2)
    p.line("#8fe9ff", 208,131, 276,131)
    wheel(p.at(38,108), t, False)
    wheel(p.at(162,108), t, True)
    body = p.at(0, -int(sin(TAU*t*8) > .71))
    chassis(body)
    exhaust(body)
    body.poly("#3a3a9a", 173,65, 230,71, 286,103, 194,76)
    body.poly("#3f7cff", 173,64, 228,70, 265,82, 213,73)
    body.line("#8fe9ff", 173,64, 235,73, w=2)
    body.line(ORANGE, 174,63, 228,63)
    fairing(body)
    scarf(body, t)
    leg(body)
    jacket(body)
    helmet(body.at(0, round(sin(TAU*t*2))))
    body.line(WHITE, 173,63, 212,63)
    body.line("#b9f4ff", 186,64, 220,64)
    body.star("#ffffff", 175,63, 1+int(sin(TAU*t*2)>.5))
