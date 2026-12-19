# Profile artwork

A small Python pixel-art studio. It draws the split racing banner, the numbered toolkit tiles and the three Selected work cards, with looping pixel sprites and reduced-motion stills.

## Selected work

Each [project card](panels.py) carries its own looping sprite from [sprites.py](sprites.py):

- **Family Nexus AI** — the little rooftop house and red heart from the Code Lanterns hackathon app.
- **Retail Compact** — a barcode scanner, paper bag, till with a live sales chart, receipt feed and opening cash drawer for the [C retail system](https://github.com/abhyuday475150792-beep/retail-compact).
- **Quantum Lab** — a mercury lamp, colour filter stepping through blue, yellow and orange, evacuated photocell, photoelectrons and microammeter for the [photoelectric-effect simulation](https://github.com/abhyuday475150792-beep/quantum-lab).

## How it works

- The [title screen](banner.py) fits a coupe and a sportbike into the race window. Its marker travels from left to right in exactly one loop; [harbour.py](harbour.py), [coupe.py](coupe.py) and [bike.py](bike.py) draw the sky, coast road and vehicles.
- The [letters](pixels.py) start as polygons on a 32-pixel grid. Shifting each row gives them that forward slant.
- The [toolkit and project cards](panels.py) use [pixel sprites](sprites.py). Each SVG draws the stationary pixels once and steps through a strip of changing pixels. All of the drawings live in this repository.
- The SVG strips stop under `prefers-reduced-motion: reduce`, and the profile serves separate still SVGs for those readers.

## Render locally

From the repository root, in a Python virtual environment:

```sh
python -m pip install -r studio/requirements.txt
python studio/render.py
```

[The renderer](render.py) writes the racing banner to `art/profile/` and the cards and toolkit SVGs to `art/profile/` and `art/profile/still/`. It checks that the closing pose matches the opening pose, then decodes each GIF frame to verify the pixels, timing and loop setting. The stills and SVG motion settings respect reduced-motion preferences.
