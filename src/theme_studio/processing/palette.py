from __future__ import annotations
from pathlib import Path
from PIL import Image

def extract_palette(image: Path, count: int = 8) -> list[str]:
    if count < 1 or count > 32:
        raise ValueError("count must be between 1 and 32")
    with Image.open(image) as source:
        quantized = source.convert("RGB").quantize(colors=count, method=Image.Quantize.MEDIANCUT)
        colors = quantized.getpalette()
        result = []
        for index, frequency in sorted(enumerate(quantized.getcolors()), key=lambda x: (-x[1][0], x[0])):
            if len(result) >= count:
                break
            color_index = frequency[1]
            red, green, blue = colors[color_index * 3:color_index * 3 + 3]
            value = f"#{red:02x}{green:02x}{blue:02x}"
            if value not in result:
                result.append(value)
        return result
