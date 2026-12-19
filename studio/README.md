# Two views of the same bay

The car on the desk is a miniature of the one in the opening shot. Look through the window and you’ll find the same broadcast tower, a few hours later.

## How it moves

- [Night Run](harbour.py) lasts six seconds. The road markings and guardrails move at different speeds. Each layer travels a whole number of repeats before the loop ends. The [coupe](coupe.py) and [bike](bike.py) have their own suspension, wheel and reflection cycles.
- [Family Nexus AI](room.py) lasts nine seconds. The assistant cycles through the calendar, grocery list and health reminders. A train passes behind the desk while the cat breathes and flicks its tail.
- [The lettering](pixels.py) is cut from polygons on a 32-pixel grid. A row-by-row offset gives it the forward slant.

## Render locally

From the repository root, in a Python virtual environment:

```sh
python -m pip install -r studio/requirements.txt
python studio/render.py
```

[The renderer](render.py) writes both GIFs and their still frames to `art/`. It checks that the closing pose matches the opening pose, then decodes every GIF frame to verify the pixels, timing and loop setting. The profile serves the stills to readers who prefer reduced motion.
