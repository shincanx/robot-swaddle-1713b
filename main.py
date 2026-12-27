"""Swaddled and Perfect.

A tiny flour-dusted robot has just baked its first loaf, and the
loaf is gloriously imperfect: lopsided, split along one shoulder,
darker on one side than the other, still steaming from the oven.
Instead of apologising for it, the robot has wrapped the loaf in
a red-and-white checkered kitchen towel exactly the way a newborn
is swaddled, tucking the cloth under its crust and cradling the
whole warm bundle against its chest with both small arms.

That single gesture is the joke and the heart of the image. The
robot is not presenting a product; it is introducing a baby. Its
glowing eyes are wet with proud, overwhelmed tears, its smile is
small and wobbly, and flour is smudged across its round cheeks,
its antenna, and the backs of its hands, evidence of a long,
earnest struggle with dough that clearly fought back.

The composition keeps the subject large and close, filling most
of the square frame, so the emotion reads instantly at thumbnail
size: big teary eyes, the golden loaf, the checkered swaddle.
The bakery kitchen behind them stays soft and warm, shelves and
window light blurred into a golden haze, because nothing back
there matters as much as the bundle in the robot's arms.

There is deliberately no text anywhere in the picture. The story
needs no caption: a friendly machine tried to bake, produced
something crooked, and loves it completely anyway. Perfection,
the image argues, was never the point. The point is holding the
warm, lopsided result like it is the most precious thing in the
world, because to the one who made it, it is.

This entry ships the finished picture as scene.png beside this
file. Running the program simply copies that image, byte for
byte, to entry.png inside the output directory named by the
MAKEFUN_OUTPUT_DIR environment variable, falling back to
/output when the variable is not set.
"""

import os
import shutil
import struct
from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def validate_png(path: Path) -> None:
    """Fail loudly unless the file is a 1024x1024 PNG under 1 MiB."""
    data = path.read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if len(data) > 1024 * 1024:
        raise ValueError(f"{path} exceeds the 1 MiB limit")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (1024, 1024):
        raise ValueError(f"{path} is {width}x{height}, expected 1024x1024")


def main() -> None:
    source = Path(__file__).resolve().parent / "scene.png"
    validate_png(source)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, output_dir / "entry.png")


if __name__ == "__main__":
    main()
