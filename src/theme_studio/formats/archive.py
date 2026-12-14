from __future__ import annotations
from pathlib import Path
import hashlib, zipfile
from ..protocol import validate_theme

def pack_theme(directory: Path, output: Path) -> None:
    result = validate_theme(directory)
    if not result["valid"]:
        raise ValueError("invalid theme: " + "; ".join(result["errors"]))
    files = sorted(p for p in directory.rglob("*") if p.is_file())
    output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            rel = path.relative_to(directory).as_posix()
            info = zipfile.ZipInfo(rel, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())

def manifest_digest(directory: Path) -> str:
    return hashlib.sha256((directory / "theme.json").read_bytes()).hexdigest()
