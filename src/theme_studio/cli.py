from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from .formats.archive import pack_theme
from .formats.ico_cur import build_cursor, build_icon
from .formats.ssf import build_ssf
from .formats.windows_theme import build_windows_theme
from .processing.palette import extract_palette
from .protocol import validate_theme

def parser():
    p = argparse.ArgumentParser(prog="theme-studio")
    sub = p.add_subparsers(dest="command", required=True)
    v = sub.add_parser("validate"); v.add_argument("directory", type=Path); v.add_argument("--json", action="store_true", dest="as_json")
    q = sub.add_parser("pack"); q.add_argument("directory", type=Path); q.add_argument("--out", required=True, type=Path)
    q = sub.add_parser("palette"); q.add_argument("image", type=Path); q.add_argument("--count", type=int, default=8); q.add_argument("--json", action="store_true", dest="as_json")
    q = sub.add_parser("icon"); q.add_argument("image", type=Path); q.add_argument("--out", required=True, type=Path); q.add_argument("--sizes", default="16,24,32,48,64,128,256")
    q = sub.add_parser("cursor"); q.add_argument("image", type=Path); q.add_argument("--out", required=True, type=Path); q.add_argument("--hotspot", default="0,0")
    q = sub.add_parser("ssf"); q.add_argument("directory", type=Path); q.add_argument("--out", required=True, type=Path)
    q = sub.add_parser("windows-theme"); q.add_argument("directory", type=Path); q.add_argument("--out", required=True, type=Path)
    return p

def main(argv=None):
    args = parser().parse_args(argv)
    if args.command == "validate":
        result = validate_theme(args.directory)
        print(json.dumps(result, ensure_ascii=False, indent=2) if args.as_json else ("valid" if result["valid"] else "invalid"))
        for error in result["errors"]: print(f"error: {error}")
        return 0 if result["valid"] else 1
    if args.command == "pack": pack_theme(args.directory, args.out); print(args.out); return 0
    if args.command == "palette":
        values = extract_palette(args.image, args.count); print(json.dumps(values, indent=2) if args.as_json else "\n".join(values)); return 0
    if args.command == "icon": build_icon(args.image, args.out, tuple(int(v) for v in args.sizes.split(","))); return 0
    if args.command == "cursor": build_cursor(args.image, args.out, tuple(int(v) for v in args.hotspot.split(",", 1))); return 0
    if args.command == "ssf": build_ssf(args.directory, args.out); return 0
    if args.command == "windows-theme": build_windows_theme(args.directory, args.out); return 0
    return 2

if __name__ == "__main__": sys.exit(main())
