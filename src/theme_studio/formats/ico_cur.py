from __future__ import annotations
import io, struct
from pathlib import Path
from PIL import Image

def build_icon(source: Path, output: Path, sizes: tuple[int, ...]) -> None:
    if not sizes or any(size < 1 or size > 256 for size in sizes):
        raise ValueError("ICO sizes must be between 1 and 256")
    with Image.open(source) as image:
        rgba = image.convert("RGBA")
        frames = [rgba.resize((size, size), Image.Resampling.LANCZOS) for size in sizes]
        frames[0].save(output, format="ICO", sizes=[frame.size for frame in frames], append_images=frames[1:])

def _dib(image: Image.Image) -> bytes:
    rgba = image.convert("RGBA")
    width, height = rgba.size
    pixels = rgba.load()
    xor_rows = []
    and_rows = []
    for y in range(height - 1, -1, -1):
        xor = bytearray()
        mask = bytearray()
        for x in range(width):
            red, green, blue, alpha = pixels[x, y]
            xor.extend((blue, green, red, alpha))
            if x % 8 == 0:
                mask.append(0)
            if alpha < 128:
                mask[-1] |= 1 << (7 - (x % 8))
        xor_rows.append(bytes(xor))
        and_rows.append(bytes(mask) + b"\0" * ((4 - len(mask) % 4) % 4))
    header = struct.pack("<IIIHHIIIIII", 40, width, height * 2, 1, 32, 0, width * height * 4, 0, 0, 0, 0)
    return header + b"".join(xor_rows) + b"".join(and_rows)

def build_cursor(source: Path, output: Path, hotspot: tuple[int, int]) -> None:
    with Image.open(source) as image:
        rgba = image.convert("RGBA")
        width, height = rgba.size
        if not (0 <= hotspot[0] < width and 0 <= hotspot[1] < height):
            raise ValueError("hotspot must be inside the image")
        payload = _dib(rgba)
    width_byte = 0 if width >= 256 else width
    height_byte = 0 if height >= 256 else height
    entry = struct.pack("<BBBBHHII", width_byte, height_byte, 0, 0, hotspot[0], hotspot[1], len(payload), 22)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_bytes(struct.pack("<HHH", 0, 2, 1) + entry + payload)
