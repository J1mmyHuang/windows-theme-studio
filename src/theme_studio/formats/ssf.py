from __future__ import annotations
from pathlib import Path
import zipfile

def build_ssf(directory: Path, output: Path) -> None:
    input_config = directory / "skin.ini"
    if not input_config.is_file():
        raise ValueError("SSF input requires skin.ini in the source directory")
    files = [p for p in directory.rglob("*") if p.is_file()]
    forbidden = {".exe", ".dll", ".bat", ".cmd", ".ps1", ".scr", ".msi", ".com"}
    if any(path.suffix.lower() in forbidden for path in files):
        raise ValueError("SSF assets may not contain executable files")
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(files):
            archive.write(path, path.relative_to(directory).as_posix())
