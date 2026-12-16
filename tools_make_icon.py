"""Build the pkedit icons from the artwork in assets/pkedit_source.png.

The artwork is Windows 95 style pixel art (a little window with coloured timeline clips and a
red playhead), matching the pk tool family and pkrig.com. It is cropped to the opaque pixels and
centred on a square.

Writes:
- assets/pkedit.ico  multi-size Windows icon (16-256 px)
- assets/pkedit.png  512 px square, for the README / website
"""

from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "assets" / "pkedit_source.png"
PAD = 0.03  # margin around the artwork, as a fraction of the square side


def square_art() -> Image.Image:
    """Crop the artwork (ignoring faint edge pixels) and centre it on a square."""
    im = Image.open(SOURCE).convert("RGBA")
    bbox = im.getchannel("A").point(lambda v: 255 if v > 8 else 0).getbbox()
    art = im.crop(bbox)
    side = int(max(art.size) * (1 + 2 * PAD))
    sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
    sq.paste(art, ((side - art.width) // 2, (side - art.height) // 2))
    return sq


def main() -> None:
    art = square_art()
    art.resize((512, 512), Image.LANCZOS).save(ROOT / "assets" / "pkedit.png")
    sizes = (16, 20, 24, 32, 40, 48, 64, 128, 256)
    images = [art.resize((s, s), Image.LANCZOS) for s in sizes]
    images[-1].save(
        ROOT / "assets" / "pkedit.ico",
        sizes=[im.size for im in images],
        append_images=images[:-1],
    )
    print("wrote", ROOT / "assets" / "pkedit.ico")


if __name__ == "__main__":
    main()
