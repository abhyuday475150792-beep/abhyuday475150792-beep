"""Turn the small pixel animations into self-contained, scalable SVG panels."""

from collections import defaultdict
from functools import cache
from itertools import groupby
from xml.etree import ElementTree
from xml.sax.saxutils import escape

from PIL import Image

import sprites
from banner import AQUA, LINE, MUTED, PANEL, PETROL, RIM, TEXT
from pixels import Pen

SKILLS = [
    ("PYTHON", sprites.python, 2.8), ("JAVA", sprites.java, 1.6),
    ("C", sprites.c_language, 1.2), ("C++", sprites.cpp, 1.8),
    ("HTML", sprites.html, 2.4), ("SQL", sprites.sql, 1.8),
    ("AI SPECIALIST", sprites.robot, 2.6),
]

# Each work link is independently animated, including a resting first frame.
WORK = [
    ("family-nexus", "Family Nexus AI", "Plan the week and ask about chores",
     "in our Code Lanterns hackathon app.", sprites.home, 48, 2.8),
    ("retail-compact", "Retail Compact", "Track stock, suppliers, sales, returns",
     "and profit in a persistent C app.", sprites.retail, 48, 2.8),
    ("quantum-lab", "Quantum Lab", "Sweep three filters and measure Planck’s",
     "constant in a virtual photoelectric lab.", sprites.quantum, 48, 3.2),
]

# Gojo's Limitless techniques. Each tile carries its own plate tint and sprite.
TECHNIQUES = [
    ("INFINITY", "SIX EYES", sprites.infinity, 2.8, "#08152e", "#2f7fc8", "#8fe9ff"),
    ("LAPSE BLUE", "ATTRACT", sprites.blue, 2.4, "#081233", "#2f5fe0", "#8fb4ff"),
    ("REVERSAL RED", "REPEL", sprites.red, 2.4, "#170b22", "#c2386a", "#ff8fa8"),
    ("HOLLOW PURPLE", "IMAGINARY", sprites.purple, 3.2, "#110b2c", "#7b46d8", "#d6b8ff"),
]


def paths(pixels, side):
    """Pack adjacent pixels of one colour into horizontal runs."""
    by_colour = defaultdict(list)
    for y in range(side):
        row = pixels[y*side : (y+1)*side]
        x = 0
        for colour, span in groupby(row):
            length = sum(1 for _ in span)
            if colour and colour[3]:
                by_colour[colour].append(f"M{x} {y}h{length}v1h-{length}z")
            x += length
    return "".join(f'<path fill="#{bytes(c[:3]).hex()}" d="{"".join(commands)}"/>'
                   for c, commands in by_colour.items())


@cache
def film(draw, side, count):
    """Print stationary pixels once and only move the differences."""
    frames = []
    for i in range(count):
        image = Image.new("RGBA", (side,side))
        draw(Pen(image), i/count)
        frames.append(list(image.get_flattened_data()))
    fixed = [s[0] if len(set(s)) == 1 else None for s in zip(*frames)]
    strip = []
    for i, frame in enumerate(frames):
        changes = [colour if common is None else None for colour, common in zip(frame, fixed)]
        strip.append(f'<g transform="translate({i*side} 0)">{paths(changes, side)}</g>')
    assert any(x is None for x in fixed), f"Sprite {draw.__name__} does not move"
    return paths(fixed, side), "\n".join(strip)


def sprite(draw, x, y, size, side, duration, moving, count=16):
    if moving:
        still, strip = film(draw, side, count)
        artwork = f'''{still}
<g class="strip" style="--duration:{duration}s;--count:{count};--travel:-{side*count}px">
{strip}
</g>'''
    else:
        image = Image.new("RGBA", (side,side))
        draw(Pen(image), 0)
        artwork = paths(image.get_flattened_data(), side)
    return f'''<svg x="{x}" y="{y}" width="{size}" height="{size}" viewBox="0 0 {side} {side}"
     overflow="hidden" shape-rendering="crispEdges">
{artwork}
</svg>'''


STYLE = """
  text { font-family:Arial,Helvetica,sans-serif; }
  .mono { font-family:Consolas,'Liberation Mono',monospace; letter-spacing:1px; }
"""

MOTION = """
  .strip { animation:play var(--duration) steps(var(--count),end) infinite; }
  @keyframes play { to { transform:translateX(var(--travel)); } }
  .arrow { animation:nudge 3.2s steps(3,end) infinite; }
  @keyframes nudge {
    0%,62%,100% { transform:translate(0,0); }
    75%,80% { transform:translate(3px,-3px); }
  }
  @media (prefers-reduced-motion:reduce) {
    .strip,.arrow { animation:none; }
  }
"""


def write_svg(path, width, height, name, description, body, moving):
    data = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" role="img" aria-labelledby="title description">
<title id="title">{escape(name)}</title>
<desc id="description">{escape(description)}</desc>
<style>{STYLE}{MOTION if moving else ""}</style>
{body}
</svg>
'''
    ElementTree.fromstring(data)
    path.write_text(data, encoding="utf-8", newline="\n")


def plate(w, h, accent=False, fill=None, stroke=None):
    """Notch the corners by two pixels on each side."""
    fill = fill or (PETROL if accent else PANEL)
    stroke = stroke or (RIM if accent else LINE)
    return f'''<path d="M5 1H{w-5}v2h2v2h2V{h-5}h-2v2h-2v2H5v-2H3v-2H1V5h2V3h2Z"
   stroke="{stroke}" stroke-width="1.5" fill="{fill}"/>'''


def toolkit(path, moving, compact=False):
    width, height = (536,284) if compact else (864,146)
    tiles = []
    for i, (name, draw, duration) in enumerate(SKILLS):
        accent = i == 6
        if compact:
            x, y = 137*(i%4), 148*(i//4)
            w, h = 262 if accent else 125, 136
        else:
            x, y = i*116, 0
            w, h = 168 if accent else 106, 146
        ink = AQUA if accent else TEXT
        number = "#8fd8ff" if accent else "#8f9dc8"
        size = 82 if accent else 70
        font = 18 if compact else 16
        tiles.append(f'''<g transform="translate({x} {y})">
{plate(w,h,accent)}
<text class="mono" x="{w-11}" y="22" font-size="13" text-anchor="end" fill="{number}">{i+1:02}</text>
{sprite(draw,(w-size)//2,(h-size)//2-5,size,32,duration,moving)}
<text class="mono" x="12" y="{h-15}" font-weight="bold" font-size="{font}" fill="{ink}">{name}</text>
</g>''')
    write_svg(path, width, height, "Toolkit", "Python, Java, C, C++, HTML, SQL and AI.",
              "\n".join(tiles), moving)


def limitless(path, moving, compact=False):
    width, height = (536, 284) if compact else (864, 146)
    tiles = []
    for i, (name, tag, draw, duration, fill, stroke, ink) in enumerate(TECHNIQUES):
        if compact:
            x, y = 272*(i%2), 146*(i//2)
            w, h = 264, 138
            size, font = 82, 14
        else:
            x, y = 216*i, 0
            w, h = 216, 146
            size, font = 94, 16
        tiles.append(f'''<g transform="translate({x} {y})">
{plate(w,h,fill=fill,stroke=stroke)}
<text class="mono" x="12" y="21" font-size="11" fill="{ink}">{tag}</text>
<text class="mono" x="{w-11}" y="21" font-size="13" text-anchor="end" fill="{ink}">{i+1:02}</text>
{sprite(draw,(w-size)//2,(h-size)//2-4,size,32,duration,moving)}
<text class="mono" x="12" y="{h-14}" font-weight="bold" font-size="{font}" fill="{ink}">{name}</text>
</g>''')
    write_svg(path, width, height, "Limitless",
              "Infinity with the Six Eyes, Lapse Blue, Reversal Red and Hollow Purple.",
              "\n".join(tiles), moving)


def card(path, name, line1, line2, draw, side, duration, moving):
    content = f'''{plate(720,122)}
{sprite(draw,14,14,94,side,duration,moving)}
<text x="129" y="43" font-weight="bold" font-size="34" letter-spacing="-.7" fill="{TEXT}">{escape(name)}</text>
<g font-size="27" letter-spacing="-.25" fill="{MUTED}">
  <text x="129" y="75">{escape(line1)}</text>
  <text x="129" y="103">{escape(line2)}</text>
</g>
<g transform="translate(662 48)">
  <path class="arrow" fill="{AQUA}" d="M4 0H28V24H24V7H21V11H17V15H13V19H9V23H5V27H1V22H5V18H9V14H13V10H17V6H21V4H4Z"/>
</g>'''
    write_svg(path, 720,122, name, f"{line1} {line2}", content, moving)


def panels(directory):
    # Some browsers don't forward motion preferences to an SVG inside <img>.
    # A separate still source also saves those readers the animation data.
    for out, moving in [(directory, True), (directory/"still", False)]:
        out.mkdir(exist_ok=True, parents=True)
        toolkit(out/"toolkit.svg", moving)
        toolkit(out/"toolkit-compact.svg", moving, compact=True)
        limitless(out/"limitless.svg", moving)
        limitless(out/"limitless-compact.svg", moving, compact=True)
        for slug, *details in WORK:
            card(out/f"{slug}.svg", *details, moving)
        write_svg(out/"helmet.svg", 48,48, "Under the blindfold", "Source of this profile’s animations.",
                  sprite(sprites.signature,0,0,48,48,2.8,moving), moving)
    print("Animated and still SVGs: two toolkit layouts, two Limitless layouts, three illustrated links and a blindfold signature")
