"""Write the grandpa-nap birthday illustration to /output/entry.png.

The picture itself is entry.jpg beside this file: a grandpa fast
asleep in his armchair, party hat crooked, while his family freezes
mid-surprise-birthday around him -- grandma shushing, a candle-lit
cake, hands over mouths, kids mid-jump -- and a corgi in a tiny
party hat asleep on its back beside the chair, mirroring him.
No words appear anywhere in the image.
Standard library only, no network.
"""

import shutil
from pathlib import Path


def find_entry() -> Path:
    """Locate entry.jpg next to this file, falling back to the cwd."""
    here = Path(__file__).resolve().parent
    for candidate in (here / "entry.jpg", Path.cwd() / "entry.jpg"):
        if candidate.is_file():
            return candidate
    raise FileNotFoundError("entry.jpg not found beside main.py or in cwd")


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from the JPEG start-of-frame segment."""
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            raise ValueError("entry.jpg is not a well-formed JPEG")
        marker = data[pos + 1]
        if marker in (0xC0, 0xC1, 0xC2):  # SOF0/SOF1/SOF2 carry the size
            height = int.from_bytes(data[pos + 5 : pos + 7], "big")
            width = int.from_bytes(data[pos + 7 : pos + 9], "big")
            return width, height
        if marker in (0xD8, 0x01) or 0xD0 <= marker <= 0xD7:
            pos += 2  # standalone markers have no length field
            continue
        pos += 2 + int.from_bytes(data[pos + 2 : pos + 4], "big")
    raise ValueError("entry.jpg has no start-of-frame segment")


def check_jpeg(path: Path) -> int:
    """Fail loudly unless path is a whole 1024x1024 JPEG within 1 MiB."""
    data = path.read_bytes()
    if len(data) > 1_048_576:
        raise ValueError(f"entry is {len(data)} bytes, over the 1 MiB gate")
    if not (data.startswith(b"\xff\xd8") and data.endswith(b"\xff\xd9")):
        raise ValueError("entry.jpg is not a whole JPEG (bad SOI/EOI markers)")
    if jpeg_dimensions(data) != (1024, 1024):
        raise ValueError(f"entry.jpg is {jpeg_dimensions(data)}, gate is 1024x1024")
    return len(data)


def main() -> None:
    source = find_entry()
    size = check_jpeg(source)
    target = Path("/output/entry.png")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(source, target)
    if target.stat().st_size != size:
        raise IOError("copied entry size does not match the source")
    print(f"wrote {target} ({size} bytes, JPEG 1024x1024)")


if __name__ == "__main__":
    main()
