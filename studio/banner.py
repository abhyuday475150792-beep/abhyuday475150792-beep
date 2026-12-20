"""Title screen for the profile. The race window runs at 16 frames a second."""

from math import sin

from PIL import Image

from bike import bike
from coupe import coupe
from harbour import background, coast_road, sky_motion
from pixels import GOLD, ICE, TAU, Pen, infinity, title

PANEL = "#080b1a"
LINE = "#2e3a63"
PETROL = "#0b1c3a"
RIM = "#2c66ad"
AQUA = "#5fe7ff"
CORAL = "#ff4d73"
TEXT = "#eef4ff"
MUTED = "#a9b8de"

# Five-bit rows for the small lettering on the instrument panel.
FONT = {
    "A": [14,17,17,31,17,17,17], "B": [30,17,17,30,17,17,30],
    "C": [15,16,16,16,16,16,15], "D": [30,17,17,17,17,17,30],
    "E": [31,16,16,30,16,16,31], "F": [31,16,16,30,16,16,16],
    "G": [15,16,16,23,17,17,15], "H": [17,17,17,31,17,17,17],
    "I": [31,4,4,4,4,4,31],      "J": [31,2,2,2,2,18,12],
    "K": [17,18,20,24,20,18,17], "L": [16,16,16,16,16,16,31],
    "M": [17,27,21,21,17,17,17], "N": [17,25,25,21,19,19,17],
    "O": [14,17,17,17,17,17,14], "P": [30,17,17,30,16,16,16],
    "Q": [14,17,17,17,21,18,13], "R": [30,17,17,30,20,18,17],
    "S": [15,16,16,14,1,1,30],   "T": [31,4,4,4,4,4,4],
    "U": [17,17,17,17,17,17,14], "V": [17,17,17,17,17,10,4],
    "W": [17,17,17,21,21,21,10], "X": [17,17,10,4,10,17,17],
    "Y": [17,17,10,4,4,4,4],     "Z": [31,1,2,4,8,16,31],
    "0": [14,17,19,21,25,17,14], "1": [4,12,4,4,4,4,14],
    "2": [30,1,1,14,16,16,31],   "3": [30,1,1,14,1,1,30],
    "4": [2,6,10,18,31,2,2],     "5": [31,16,16,30,1,1,30],
    "6": [14,16,16,30,17,17,14], "7": [31,1,2,4,8,8,8],
    "8": [14,17,17,14,17,17,14], "9": [14,17,17,15,1,1,14],
    "+": [0,4,4,31,4,4,0],       "·": [0,0,0,4,0,0,0],
    " ": [0]*7,
}


def label(p, text, x, y, colour, size=2, gap=3):
    for ch in text:
        for row, value in enumerate(FONT[ch]):
            for col in range(5):
                if value & (16 >> col):
                    u, v = x + col*size, y + row*size
                    p.box(colour, u,v, u+size-1,v+size-1)
        x += (3 if ch in " ·" else 5)*size + gap


def race_window(t):
    """Re-stage the two vehicles in depth for a more compact race window."""
    layer = background().copy()
    p = Pen(layer)
    sky_motion(p, t)
    coast_road(p, t)
    scene = layer.crop((159, 0, 507, 208)).resize((310, 186), Image.Resampling.NEAREST)

    car = Image.new("RGBA", (350,94))
    coupe(Pen(car, 0,-83), t)
    car = car.resize((230,62), Image.Resampling.NEAREST)
    scene.paste(car, (-11,92), car)

    rider = Image.new("RGBA", (300,146))
    bike(Pen(rider, -232,-48), t)
    rider = rider.resize((233,113), Image.Resampling.NEAREST)
    scene.paste(rider, (106,66), rider)
    return scene


def dashboard(p, t, small):
    x0, y0, w, h = (331,7,196,116) if small else (534,16,310,186)
    frame = p.at(x0,y0)
    p.box(PETROL, 322 if small else 518,0, p.image.width-1,p.image.height-1)
    frame.box(None, 0,0, w+3,h+59, edge=RIM)
    frame.box(PANEL, 0,28, w+3,h+31)
    window = race_window(t)
    if small:
        window = window.resize((w,h), Image.Resampling.NEAREST)
    p.image.paste(window, (x0+2,y0+30))
    label(frame, "LIMITLESS", 10 if small else 14,8, AQUA, gap=2)
    for x in range(12):
        for y in range(3):
            if (x+y) % 2 == 0:
                i, j = w-69+x*5, 7+y*5
                frame.box(AQUA if (x//2+y) % 2 else GOLD, i,j, i+4,j+4)
    if not small:
        infinity(frame, 176, 9, AQUA if .25 < (t*2) % 1 < .75 else ICE, 2)
    # A six-second lap. Each second corresponds to one large tick.
    timer = frame.at(0, h+46)
    start, step = (36,4) if small else (51,8)
    label(timer, "00", 7 if small else 14,-7, MUTED, gap=2)
    label(timer, "06 S", w-45 if small else w-53,-7, MUTED, gap=2)
    timer.line(RIM, start,0, start+24*step,0)
    for n in range(25):
        tick = 4 if n%4 == 0 else 1
        x = start+n*step
        timer.line("#5f9fd8", x,-tick, x,tick)
    head = start + round(24*step*(t%1))
    timer.box(AQUA, start,-1, head,1)
    timer.poly(AQUA, head,-7, head+7,0, head,7, head-7,0)
    timer.box(PANEL, head-2,-2, head+2,2)


def wordmark(p, t, small):
    margin, y, gap, led = (14,14,2,303) if small else (35,32,4,473)
    label(p, "AI SPECIALIST", margin,y, TEXT, gap=gap)
    label(p, "VIBE CODER", 176 if small else 319,y, AQUA, gap=gap)
    beat = round(.5+.5*sin(TAU*t*4), 6)
    p.oval("#2a1b4d", led,y+7,(6 if small else 9)+round(3*beat))
    p.oval(CORAL, led,y+7,(3 if small else 4)+round(beat))
    top, bottom = (41,137) if small else (63,202)
    p.line(LINE, margin,top, led+8,top)
    p.line(LINE, margin,bottom, led+8,bottom)
    logo = Image.new("RGB", (466,90), PANEL)
    shine = round((t-.61)*2050) if .60 <= t < .87 else None
    title(Pen(logo), "DABI-VOID", 2,3,58,5,shine,outline_ink=False)
    size = (304,73) if small else (457,99)
    logo = logo.crop((0,5,455,82)).resize(size, Image.Resampling.NEAREST)
    p.image.paste(logo, (9,51) if small else (31,83))

    # A single moving line: the letters stay still for most of each beat.
    captions = ["BIKES · CARS · GOJO", "PYTHON · JAVA · C++", "C · HTML · SQL"]
    row = Image.new("RGB", (229,24) if small else (353,30), PANEL)
    index = int(3*t) % len(captions)
    phase = (3*t)%1
    offset = round(32*max(0, (phase-.875)*8))
    scale = 2 if small else 3
    label(Pen(row), captions[index], 0,4-offset, MUTED, scale, gap=scale)
    if offset:
        label(Pen(row), captions[(index+1)%3], 0,36-offset, MUTED, scale, gap=scale)
    p.image.paste(row, (34,151) if small else (61,223))
    if small:
        p.line(CORAL, 15,156, 20,161, 15,166, w=3)
    else:
        p.line(CORAL, 37,230, 44,237, 37,244, w=4)
    for i in range(7):
        h = 2 + round(2*sin(i*.83+TAU*5*t) + sin(i*1.4+TAU*3*t))
        h = max(0, min(h, 4))
        x = 264+i*7 if small else 423+i*9
        c = AQUA if i < 4 else (GOLD if i < 6 else CORAL)
        for j in range(5):
            y = 168-j*4 if small else 244-j*5
            p.box(c if j <= h else "#1b2450", x,y, x+2*scale-1,y+scale)


def banner(t, small=False):
    screen = Image.new("RGB", (536,190) if small else (864,278), PANEL)
    p = Pen(screen)
    wordmark(p, t, small)
    dashboard(p, t, small)
    return screen
