# Profile artwork

A small Python pixel-art studio. It draws the split racing banner, the numbered toolkit tiles, the Gojo-inspired Limitless technique strip and the three Selected work cards, with looping pixel sprites and reduced-motion stills.

## Theme

The race takes place on a coastal road after dark. A spiral galaxy hangs above the mountain and a ringed moon lights the bay. The cyan visor, dashboard infinity mark and four coloured indicators nod to Gojo’s Limitless techniques.

## Limitless techniques

The [Limitless strip](panels.py) adds four looping Gojo techniques drawn in [sprites.py](sprites.py):

- **Infinity** — six points of light circle the dashboard’s infinity mark.
- **Lapse Blue** — a pulsing Limitless orb pulling pixels inward.
- **Reversal Red** — a crimson orb throwing pixels outward.
- **Hollow Purple** — Lapse Blue and Reversal Red collide and collapse into an expanding violet orb.

## Selected work

Each [project card](panels.py) carries its own looping sprite from [sprites.py](sprites.py):

- **Family Nexus AI** — the little rooftop house and red heart from the Code Lanterns hackathon app.
- **Retail Compact** — a barcode scanner, paper bag, till with a live sales chart, receipt feed and opening cash drawer for the [C retail system](https://github.com/abhyuday475150792-beep/retail-compact).
- **Quantum Lab** — a mercury lamp, colour filter stepping through blue, yellow and orange, evacuated photocell, photoelectrons and microammeter for the [photoelectric-effect simulation](https://github.com/abhyuday475150792-beep/quantum-lab).

## How it works

- The [banner](banner.py) places the [coupe](coupe.py) and [sportbike](bike.py) beside the wordmark on desktop. On phones the full [bay](harbour.py) fits below it. The timer crosses the dashboard once every six seconds.
- The [letters](pixels.py) start as polygons on a 32-pixel grid. Shifting each row gives them their forward slant.
- The [toolkit, Limitless strip and project cards](panels.py) use [pixel sprites](sprites.py). Each SVG draws the stationary pixels once and steps through a strip of changing pixels. The footer reuses the rider’s helmet.
- The SVG strips stop under `prefers-reduced-motion: reduce`, and the profile serves separate still SVGs for those readers.

## Render locally

From the repository root, in a Python virtual environment:

```sh
python -m pip install -r studio/requirements.txt
python studio/render.py
```

[The renderer](render.py) writes the racing banner to `art/profile/` and the cards, toolkit and Limitless SVGs to `art/profile/` and `art/profile/still/`. It checks that the closing pose matches the opening pose, then decodes each GIF frame to verify the pixels, timing and loop setting. The stills and SVG motion settings respect reduced-motion preferences.
