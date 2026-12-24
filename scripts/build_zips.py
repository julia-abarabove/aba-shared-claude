#!/usr/bin/env python3
"""Build claude-app/<skill>.zip for each skill uploaded to claude.ai.

Each zip holds exactly one entry, "<name>/SKILL.md" (forward slashes).
Refuses a SKILL.md that starts with a byte-order mark, contains an em dash, or has a
top-level frontmatter key other than name, description, license, allowed-tools, metadata
(claude.ai skill upload rejects any other key).
asana-safe-writes is a Claude Code kit skill, not uploaded, so it is not listed.
"""
import sys
import zipfile
from pathlib import Path

SKILLS = ["wrap-up", "asana-task-writing", "draft-article", "triage-hello-inbox"]

ROOT = Path(__file__).resolve().parent.parent
EM_DASH = chr(0x2014)
ALLOWED_KEYS = {"name", "description", "license", "allowed-tools", "metadata"}


def bad_frontmatter_keys(text: str) -> list:
    """Top-level keys in the leading --- block that claude.ai would reject."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return ["(no frontmatter)"]
    bad = []
    for line in lines[1:]:
        if line.strip() == "---":
            return bad
        if line and not line[0].isspace() and ":" in line:
            key = line.split(":", 1)[0].strip()
            if key not in ALLOWED_KEYS:
                bad.append(key)
    return bad + ["(frontmatter not closed)"]


def main() -> int:
    out_dir = ROOT / "claude-app"
    out_dir.mkdir(exist_ok=True)
    problems = []
    todo = []
    for name in SKILLS:
        src = ROOT / ".claude" / "skills" / name / "SKILL.md"
        if not src.is_file():
            problems.append(f"{src}: missing")
            continue
        data = src.read_bytes()
        if data.startswith(b"\xef\xbb\xbf"):
            problems.append(f"{src}: starts with a byte-order mark; save as UTF-8 without BOM")
            continue
        if EM_DASH in data.decode("utf-8"):
            problems.append(f"{src}: contains an em dash; use a comma, colon or period")
            continue
        bad = bad_frontmatter_keys(data.decode("utf-8"))
        if bad:
            problems.append(f"{src}: frontmatter key not allowed by claude.ai upload: {', '.join(bad)}")
            continue
        todo.append((name, data))
    if problems:
        print("Refusing to build:", file=sys.stderr)
        for p in problems:
            print(f"  {p}", file=sys.stderr)
        return 1
    for name, data in todo:
        dest = out_dir / f"{name}.zip"
        with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
            info = zipfile.ZipInfo(f"{name}/SKILL.md", date_time=(2026, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
        print(f"wrote {dest.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
