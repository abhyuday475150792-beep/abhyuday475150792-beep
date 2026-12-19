# Two views of the same bay

## Night Run

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="../art/night-run.png">
    <img src="../art/night-run.gif" width="100%" alt="A red sportbike and a pearl-white coupe take the coast road at sunset.">
  </picture>
</p>

If my life had an anime opening, these would be the first six seconds.

The [road markings and guardrails](harbour.py) move at different speeds. Each layer travels a whole number of repeats before the loop ends. The [coupe](coupe.py) and [bike](bike.py) have their own suspension, wheels and reflections.

## After Hours

<p>
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="../art/family-nexus.png">
    <img src="../art/family-nexus.gif" width="100%" alt="The Family Nexus assistant checks a calendar, groceries and health reminders. A train crosses the window behind a sleeping cat.">
  </picture>
</p>

The car on the desk is a miniature of the one in *Night Run*. Look through the window and you’ll find the same broadcast tower, a few hours later.

The [desk scene](room.py) lasts nine seconds. The little assistant on the monitor cycles through three features of [Family Nexus AI](https://github.com/HarshitSingh1008/Code-Lanterns/tree/a3bf7d7a9b7f5f01b8df313ef62d2060642dc5fc/src), the web app I worked on with Code Lanterns for DSC’s Summer Hackin’.

## How it works

- The [title screen](banner.py) fits the same two vehicles into a smaller race window. The marker underneath travels from left to right in exactly one loop.
- The [letters](pixels.py) start as polygons on a 32-pixel grid. Shifting each row gives them that forward slant.
- The [toolkit and project cards](panels.py) use [pixel sprites](sprites.py). Each SVG draws the stationary pixels once and steps through a strip of changing pixels. All of the drawings live in this repository.

## Render locally

From the repository root, in a Python virtual environment:

```sh
python -m pip install -r studio/requirements.txt
python studio/render.py
```

[The renderer](render.py) writes the scenes to `art/` and the profile to `art/profile/`. It checks that the closing pose matches the opening pose, then decodes each GIF frame to verify the pixels, timing and loop setting. The stills and SVG motion settings respect reduced-motion preferences.
