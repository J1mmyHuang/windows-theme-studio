from __future__ import annotations
from pathlib import Path
from ..protocol import load_manifest, validate_theme

def build_windows_theme(directory: Path, output: Path) -> None:
    result = validate_theme(directory)
    if not result["valid"]:
        raise ValueError("invalid theme: " + "; ".join(result["errors"]))
    manifest = load_manifest(directory)
    windows = manifest.get("windows", {})
    wallpaper = windows.get("wallpaper", "")
    lines = ["[Theme]", f"DisplayName={manifest['name']}", "", "[Control Panel\\Desktop]"]
    lines.append(f"Wallpaper={wallpaper}")
    lines.append(f"TileWallpaper={'0' if windows.get('slideshow') else '1'}")
    lines.append(f"WallpaperStyle={'10' if windows.get('slideshow') else '6'}")
    if windows.get("desktop_color"):
        color = windows["desktop_color"].lstrip("#")
        lines.extend(["", "[VisualStyles]", "Path=%SystemRoot%\\resources\\themes\\Aero\\Aero.msstyles", "ColorStyle=NormalColor", "Size=NormalSize", "", "[Control Panel\\Colors]", f"Background={int(color[4:6],16)} {int(color[2:4],16)} {int(color[0:2],16)}"])
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines) + "\n", encoding="utf-16")
