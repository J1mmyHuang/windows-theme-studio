# Architecture

## Boundaries

The agent skill calls a Python CLI. The CLI reads a Theme Pack directory and delegates to format modules. The protocol module validates `theme.json` against the versioned JSON Schema and checks every asset path. Format writers produce ordinary data files.

```text
Agent Skill -> CLI -> Protocol validation -> format writers
                              |-> palette and image processing
                              |-> deterministic .wtpack archive
                              |-> Windows .theme text
                              |-> SSF ZIP skin
```

The first release avoids a resident process and avoids administrator privileges. A future Windows engine can consume a validated pack and apply user-scoped settings through an explicit snapshot and restore transaction.

## Theme Pack contract

A pack contains `theme.json` plus referenced data files. Paths are relative, normalized, and checked against a denylist of executable extensions. `assets` entries declare intent such as `wallpaper`, `icon`, `cursor`, or `input_method`. Windows and input-method metadata remain declarative.

## Platform notes

ICO is produced through Pillow. CUR is emitted with a standard ICONDIR type 2 header, a 32-bit BGRA DIB, an AND mask, and an explicit hotspot. SSF is a ZIP container containing `skin.ini` and image assets according to the public Sogou skin documentation. The generated `.theme` uses a UTF-16 Windows theme text file. Installation, registry changes, cursor replacement, and restoration need Windows 11 hardware validation before they can be called complete.
