# Windows Theme Studio

Windows Theme Studio is an open, modular toolkit for authoring safe Windows 11 desktop theme packs. It separates an agent-facing skill, a declarative Theme Pack format, and a platform-specific engine.

## Current release

The 0.1 implementation provides a cross-platform Python CLI, JSON Schema validation, deterministic `.wtpack` archives, palette extraction, multi-size ICO/CUR generation, SSF ZIP assembly, and reversible Windows `.theme` generation. Windows installation and restoration are represented by protocol interfaces and dry-run workflows. They are not marked hardware-verified in this release.

Theme packs are data-only. Validation rejects executable file extensions, path traversal, absolute paths, and missing assets. The repository contains no character artwork or executable theme assets.

## Quick start

```bash
python -m pip install -e .
theme-studio validate examples/minimal-pack
theme-studio pack examples/minimal-pack --out dist/minimal.wtpack
theme-studio palette examples/minimal-pack/assets/sample.png --json
```

The `icon`, `cursor`, `ssf`, and `windows-theme` commands operate on ordinary image and configuration files and can be used on macOS or Linux. The generated `.theme` file should be installed manually on a Windows 11 test machine after review.

## Layout

- `schemas/theme-pack.schema.json` is the versioned protocol contract.
- `src/theme_studio/formats` contains archive, ICO/CUR, SSF, and Windows theme writers.
- `src/theme_studio/processing` contains palette extraction and asset checks.
- `docs/` records research, architecture, and roadmap.
- `SKILL.md` describes agent-callable workflows.
- `tests/` covers validation and deterministic format output.

## Safety model

A pack cannot contain executable code. Generated files are written only to the requested output path. Installation is opt-in and does not request administrator privileges. Future Windows engine work must snapshot the relevant user settings before changing them and provide a restore command.
