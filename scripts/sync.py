#!/usr/bin/env python3
"""TappoyGK/suzrin の共通正本ファイルを Suz / Rin 各リポジトリへ同期・検査する。

使い方:
  python3 scripts/sync.py --repo rin /path/to/rin
  python3 scripts/sync.py --repo suz --check /path/to/suz
"""

import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent

SYNC_FILES = [
    "CONTRIBUTING.md",
    ".github/ISSUE_TEMPLATE.md",
    ".github/PULL_REQUEST_TEMPLATE.md",
    "docs/pr.md",
]

REPO_VARS = {
    "ken": {
        "WIKI_URL": "https://github.com/TappoyGK/ken/wiki",
    },
    "rin": {
        "WIKI_URL": "https://github.com/TappoyGK/rin/wiki",
    },
    "suz": {
        "WIKI_URL": "https://github.com/TappoyGK/suz/wiki",
    },
}


def render(rel_path: str, repo: str) -> str:
    text = (ROOT / rel_path).read_text(encoding="utf-8")
    for key, val in REPO_VARS[repo].items():
        text = text.replace("{{" + key + "}}", val)
    return text


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync shared suzrin docs to target repo.")
    parser.add_argument("--repo", required=True, choices=sorted(REPO_VARS.keys()))
    parser.add_argument("--check", action="store_true", help="Check diff without modifying files.")
    parser.add_argument("target", type=Path, help="Path to target repository root.")
    args = parser.parse_args()

    target_root: Path = args.target
    if not target_root.is_dir():
        print(f"error: target directory not found: {target_root}", file=sys.stderr)
        return 2

    mismatches = []
    for rel in SYNC_FILES:
        expected = render(rel, args.repo)
        dst = target_root / rel
        current = dst.read_text(encoding="utf-8") if dst.exists() else None
        if current == expected:
            continue
        if args.check:
            mismatches.append(rel)
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(expected, encoding="utf-8")
            print(f"synced: {dst}")

    if args.check:
        if mismatches:
            for rel in mismatches:
                print(f"out of sync: {rel}", file=sys.stderr)
            return 1
        print(f"ok: {args.repo} matches suzrin shared files.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
