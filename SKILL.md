# Windows Theme Studio Agent Skill

Use this skill when an agent needs to create, inspect, validate, package, or prepare a Windows Theme Studio Theme Pack. The workflow is data-only and does not execute files from a pack.

## Commands

Run from the repository root.

```bash
python -m pip install -e .
theme-studio validate <pack-directory> --json
theme-studio palette <image> --count 8 --json
theme-studio icon <image> --out <file.ico> --sizes 16,24,32,48,64,128,256
theme-studio cursor <image> --out <file.cur> --hotspot 0,0
theme-studio ssf <ssf-source-directory> --out <file.ssf>
theme-studio windows-theme <pack-directory> --out <file.theme>
theme-studio pack <pack-directory> --out <file.wtpack>
```

## Agent procedure

1. Inspect `theme.json` and list referenced assets.
2. Use only original or clearly licensed input files.
3. Run `validate` before every package or generated output.
4. Run the focused tests after changing format code.
5. Treat Windows installation as a manual, reversible operation until a Windows 11 test report exists.
6. Report generated paths, validation output, and unverified platform steps.

Never place executable files in a pack. Never invoke a pack asset as code. Never add a credential, private key, or copyrighted reference artwork to the repository.
