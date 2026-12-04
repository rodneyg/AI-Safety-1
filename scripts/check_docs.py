#!/usr/bin/env python3
"""Validate patch syntax and the local links in deployment-fixes/README.md."""

from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "deployment-fixes" / "README.md"
PATCH_DIR = ROOT / "deployment-fixes"
LINK_RE = re.compile(r"\]\(([^)#:\s]+)\)")


def check_patch_files(root: Path = ROOT) -> None:
    patches = sorted((root / "deployment-fixes").glob("*.patch"))
    if not patches:
        raise ValueError("no deployment patches found")
    for patch in patches:
        subprocess.run(
            ["git", "apply", "--stat", str(patch)],
            cwd=root,
            check=True,
            stdout=subprocess.DEVNULL,
        )


def check_readme_links(readme: Path = README, patch_dir: Path = PATCH_DIR) -> list[Path]:
    links = LINK_RE.findall(readme.read_text(encoding="utf-8"))
    if not links:
        raise ValueError(f"no relative file links found in {readme}")
    missing = [patch_dir / link for link in links if not (patch_dir / link).is_file()]
    if missing:
        raise ValueError("missing link target(s): " + ", ".join(str(path) for path in missing))
    return [patch_dir / link for link in links]


def main() -> int:
    try:
        check_patch_files()
        links = check_readme_links()
    except (OSError, ValueError, subprocess.CalledProcessError) as exc:
        print(f"docs check failed: {exc}", file=sys.stderr)
        return 1
    print(f"docs check passed: patches valid, {len(links)} README links resolve")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
