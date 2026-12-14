from pathlib import Path
from PIL import Image
from theme_studio.formats.archive import pack_theme
from theme_studio.formats.ico_cur import build_cursor, build_icon
from theme_studio.formats.ssf import build_ssf
from theme_studio.formats.windows_theme import build_windows_theme
ROOT = Path(__file__).parents[1]
def test_outputs(tmp_path):
    source = tmp_path / "source.png"
    Image.new("RGBA", (4, 4), (255, 0, 0, 255)).save(source)
    icon = tmp_path / "a.ico"; cursor = tmp_path / "a.cur"
    build_icon(source, icon, (16, 32)); build_cursor(source, cursor, (1, 1))
    assert icon.read_bytes()[:4] == b"\x00\x00\x01\x00"
    assert cursor.read_bytes()[:4] == b"\x00\x00\x02\x00"
    pack = tmp_path / "pack.wtpack"; pack_theme(ROOT / "examples/minimal-pack", pack); assert pack.exists()
    ssf = tmp_path / "skin.ssf"; build_ssf(ROOT / "examples/minimal-pack" / "ssf", ssf); assert ssf.exists()
    theme = tmp_path / "sample.theme"; build_windows_theme(ROOT / "examples/minimal-pack", theme)
    assert "[Theme]" in theme.read_text(encoding="utf-16")
