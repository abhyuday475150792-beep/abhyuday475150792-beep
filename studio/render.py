"""Render the profile artwork. All timing is in integer GIF centiseconds."""

from pathlib import Path

from PIL import Image, ImageSequence

from banner import banner
from harbour import night_run
from panels import panels
from room import family_nexus

ART = Path(__file__).resolve().parents[1] / "art"


def render(name, draw, count, seconds, scale=2):
    frames = [draw(i/count) for i in range(count)]
    if frames[0].tobytes() != draw(1).tobytes():
        raise ValueError(f"{name}: animation must return to the same pose at t=1")
    width, height = frames[0].size
    # A single colour table for the whole scene avoids shimmer in the sky.
    sample = Image.new("RGB", (width*4, height*3))
    for i in range(12):
        sample.paste(frames[i*count//12], (i%4*width, i//4*height))
    palette = sample.quantize(255, dither=Image.Dither.NONE)
    size = (width*scale, height*scale)
    for i, frame in enumerate(frames):
        indexed = frame.quantize(palette=palette, dither=Image.Dither.NONE)
        frames[i] = indexed.resize(size, Image.Resampling.NEAREST)
    ticks = [round(i*seconds*100/count) for i in range(count+1)]
    delays = [(b-a)*10 for a, b in zip(ticks, ticks[1:])]
    target = ART / f"{name}.gif"
    target.parent.mkdir(exist_ok=True)
    frames[0].save(target, save_all=True, append_images=frames[1:], loop=0,
                   duration=delays, disposal=1, optimize=True)
    frames[0].save(target.with_suffix(".png"), optimize=True)

    with Image.open(target) as animation:
        assert animation.info["loop"] == 0
        assert animation.size == size
        assert animation.n_frames == count
        elapsed = 0
        for i, frame in enumerate(ImageSequence.Iterator(animation)):
            assert frame.convert("RGB").tobytes() == frames[i].convert("RGB").tobytes(), i
            elapsed += frame.info["duration"]
        assert elapsed == seconds*1000
    print(f"{name}: {size[0]} x {size[1]}, {count} frames, {seconds}s, "
          f"{target.stat().st_size/1024:.0f} KiB, infinite loop verified")


if __name__ == "__main__":
    render("night-run", night_run, 96, 6)
    render("family-nexus", family_nexus, 108, 9)
    render("profile/banner", banner, 96, 6, scale=1)
    render("profile/banner-compact", lambda t: banner(t, small=True), 96, 6, scale=1)
    panels(ART / "profile")
