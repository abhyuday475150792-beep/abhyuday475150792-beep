"""Small, integer-only drawing tools shared by the two scenes."""

from functools import cache
from math import cos, pi, sin

from PIL import Image, ImageDraw, ImageFilter

TAU = 2 * pi
# Gojo-inspired palette: uniform navy, white hair, Six Eyes cyan,
# Limitless blue, Hollow Purple and Reversal Red.
INK = "#070912"
DEEP = "#101433"
BLUE = "#222a63"
SKY = "#4f8de8"
ICE = "#b9f4ff"
WHITE = "#f4f7ff"
GOLD = "#cbb4ff"
ORANGE = "#8b6bff"
RED = "#ff456e"
PINK = "#d07cff"
MINT = "#5ff2e6"
AQUA = "#5fe7ff"

INFINITY = (
    ".###.....###.",
    "#...#...#...#",
    "#....###....#",
    "#...#...#...#",
    ".###.....###.",
)


def infinity(p, x, y, colour, unit=1):
    """Draw a small pixel infinity sigil."""
    for row, line in enumerate(INFINITY):
        for col, mark in enumerate(line):
            if mark == "#":
                p.box(colour, x + col*unit, y + row*unit,
                      x + (col + 1)*unit - 1, y + (row + 1)*unit - 1)


def mix(first, last, fraction):
    a = bytes.fromhex(first[1:])
    b = bytes.fromhex(last[1:])
    return "#" + bytes(round(x + (y - x) * fraction) for x, y in zip(a, b)).hex()


def ramp(stops, value):
    for (y1, c1), (y2, c2) in zip(stops, stops[1:]):
        if value <= y2:
            return mix(c1, c2, max(0, (value - y1) / (y2 - y1)))
    return stops[-1][1]


class Pen:
    def __init__(self, image, x=0, y=0):
        self.image = image
        self.draw = ImageDraw.Draw(image)
        self.x, self.y = x, y

    def at(self, x, y):
        return Pen(self.image, self.x + x, self.y + y)

    def _pts(self, pts):
        return [(self.x + x, self.y + y) for x, y in zip(pts[::2], pts[1::2])]

    def dot(self, colour, x, y):
        self.draw.point((self.x + x, self.y + y), fill=colour)

    def line(self, colour, *points, w=1):
        self.draw.line(self._pts(points), fill=colour, width=w)

    def poly(self, colour, *points, edge=None):
        self.draw.polygon(self._pts(points), fill=colour, outline=edge)

    def box(self, colour, x1, y1, x2, y2, edge=None):
        self.draw.rectangle((self.x+x1, self.y+y1, self.x+x2, self.y+y2), fill=colour, outline=edge)

    def oval(self, colour, x, y, rx, ry=None, edge=None):
        if ry is None:
            ry = rx
        x, y = x+self.x, y+self.y
        self.draw.ellipse((x-rx, y-ry, x+rx, y+ry), fill=colour, outline=edge)

    def arc(self, colour, x, y, radius, start, end, w=1):
        x, y = x+self.x, y+self.y
        self.draw.arc((x-radius, y-radius, x+radius, y+radius), start, end, fill=colour, width=w)

    def arch(self, colour, x, y, radius):
        x, y = x+self.x, y+self.y
        self.draw.pieslice((x-radius, y-radius, x+radius, y+radius), 180, 360, fill=colour)

    def star(self, colour, x, y, size=1):
        self.line(colour, x-size, y, x+size, y)
        self.line(colour, x, y-size, x, y+size)

    def spoke(self, colour, x, y, a, start, end, w=1, sweep=0):
        self.line(colour, x+round(start*cos(a)), y+round(start*sin(a)),
                  x+round(end*cos(a+sweep)), y+round(end*sin(a+sweep)), w=w)


# Cut the letters from a 32-pixel master. The counters are transparent,
# so the type still works over both the sky and the apartment window.
GLYPHS = {
    "D": (27, (0,0, 20,0, 26,6, 26,25, 20,31, 0,31),
          (9,8, 15,8, 17,10, 17,21, 15,23, 9,23)),
    "A": (28, (0,31, 0,8, 8,0, 27,0, 27,31, 18,31, 18,23, 9,23, 9,31),
          (9,15, 9,10, 11,8, 18,8, 18,15)),
    "B": (27, (0,0, 21,0, 26,5, 26,12, 23,15, 26,18, 26,26, 21,31, 0,31),
          (9,7, 16,7, 17,8, 17,11, 16,12, 9,12),
          (9,19, 16,19, 17,20, 17,23, 16,24, 9,24)),
    "I": (10, (0,0, 9,0, 9,31, 0,31)),
    "-": (18, (0,12, 17,12, 17,19, 0,19)),
    "V": (30, (0,0, 9,0, 14,21, 20,0, 29,0, 20,31, 9,31)),
    "O": (28, (0,6, 6,0, 21,0, 27,6, 27,25, 21,31, 6,31, 0,25),
          (9,10, 11,8, 16,8, 18,10, 18,21, 16,23, 11,23, 9,21)),
    "F": (24, (0,0, 23,0, 23,7, 9,7, 9,13, 20,13, 20,20, 9,20, 9,31, 0,31)),
    "M": (34, (0,31, 0,0, 10,0, 16,12, 23,0, 33,0, 33,31, 24,31, 24,14,
              18,25, 15,25, 9,14, 9,31)),
    "L": (23, (0,0, 9,0, 9,23, 22,23, 22,31, 0,31)),
    "Y": (28, (0,0, 9,0, 14,12, 19,0, 28,0, 18,21, 18,31, 9,31, 9,21)),
    "N": (29, (0,31, 0,0, 9,0, 19,16, 19,0, 28,0, 28,31, 19,31, 9,15, 9,31)),
    "E": (24, (0,0, 23,0, 23,7, 9,7, 9,12, 21,12, 21,19, 9,19, 9,24, 23,24, 23,31, 0,31)),
    "X": (30, (0,0, 10,0, 15,9, 20,0, 29,0, 20,15, 29,31, 19,31,
              14,22, 9,31, 0,31, 9,15)),
    "U": (28, (0,0, 9,0, 9,21, 11,23, 16,23, 18,21, 18,0, 27,0, 27,25,
              21,31, 6,31, 0,25)),
    "S": (26, (0,6, 6,0, 25,0, 25,7, 10,7, 9,8, 9,11, 10,12, 20,12,
              25,17, 25,26, 20,31, 0,31, 0,24, 15,24, 16,23, 16,20, 15,19,
              5,19, 0,14)),
    " ": (9, ()),
}


@cache
def lettering(text, height, accent_at):
    margin = 5
    width = sum(GLYPHS[ch][0]+3 for ch in text) + 11
    masks = [Image.new("L", (width+2*margin, 32+2*margin)) for _ in range(3)]
    x = 0
    for i, character in enumerate(text):
        advance, *paths = GLYPHS[character]
        pen = Pen(masks[2 if character == "-" else int(i >= accent_at)], margin+x, margin)
        for n, path in enumerate(paths):
            if path:
                pen.poly(255 if n == 0 else 0, *path)
        x += advance + 3
    for n, mask in enumerate(masks):
        slant = Image.new("L", mask.size)
        for row in range(32):
            y = row + margin
            strip = mask.crop((0, y, mask.width, y+1))
            slant.paste(strip, ((31-row)//3, y))
        size = tuple(round(d*height/32) for d in mask.size)
        masks[n] = slant.resize(size, Image.Resampling.NEAREST)
    all_letters = Image.new("L", size)
    for m in masks:
        all_letters.paste(255, mask=m)
    return masks, all_letters.filter(ImageFilter.MaxFilter(5))


def title(pen, text, x, y, height, accent_at, shine=None, *, outline_ink=True):
    """Three inks, an offset extrusion and a narrow travelling reflection."""
    masks, outline = lettering(text, height, accent_at)
    pos = x + pen.x, y + pen.y
    if outline_ink:
        for offset, colour in [(5, INK), (4, INK), (3, "#4a2aa6"), (2, "#6b3fd4"), (1, INK), (0, INK)]:
            pen.image.paste(colour, (pos[0]-offset//3, pos[1]+offset), outline)
    else:
        for mask in masks:
            pen.image.paste("#5a35c2", (pos[0]-2, pos[1]+6), mask)
            pen.image.paste(INK, (pos[0]-1, pos[1]+3), mask)
    inks = [
        ("#ffffff", "#e9efff", "#b9c9f4", "#8597d8"),
        ("#d9fbff", "#5fe7ff", "#2f8dff", "#3446c8"),
        ("#ffd3de", "#ff5c7a", "#df2f5f", "#9c1f55"),
    ]
    for mask, palette in zip(masks, inks):
        layer = Image.new("RGB", mask.size, palette[0])
        brush = Pen(layer)
        for start, end, colour in [(7, 24, palette[1]), (25, 34, palette[2]), (35, 40, palette[3])]:
            brush.box(colour, 0, round(start*height/32), mask.width, round(end*height/32))
        if shine is not None:
            brush.poly("#ffffff", shine,0, shine+7,0, shine-23,mask.height, shine-30,mask.height)
            brush.line("#ffffff", shine+11,0, shine-19,mask.height, w=2)
        pen.image.paste(layer, pos, mask)
