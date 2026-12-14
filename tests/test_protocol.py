from pathlib import Path
from theme_studio.protocol import validate_theme
ROOT = Path(__file__).parents[1]
def test_minimal_pack_valid():
    result = validate_theme(ROOT / "examples/minimal-pack")
    assert result["valid"], result["errors"]
def test_executable_asset_rejected(tmp_path):
    (tmp_path / "theme.json").write_text('{"schema_version":"1","id":"bad-pack","name":"Bad","assets":[{"path":"run.exe","kind":"other"}]}')
    (tmp_path / "run.exe").write_bytes(b"blocked")
    result = validate_theme(tmp_path)
    assert not result["valid"]
    assert any("executable" in error for error in result["errors"])
