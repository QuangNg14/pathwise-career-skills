#!/usr/bin/env python3
"""Zip each public skill for upload to Claude (claude.ai or the desktop app).

The skill folder sits at the root of each zip, which is what the upload expects.
"""

from __future__ import annotations

import argparse
import logging
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "plugin" / "skills"
log = logging.getLogger("build_zips")


def build(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    for skill in sorted(p for p in SKILLS_DIR.iterdir() if p.is_dir()):
        target = out_dir / f"{skill.name}.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(p for p in skill.rglob("*") if p.suffix in {".md", ".py"}):
                archive.write(path, f"{skill.name}/{path.relative_to(skill).as_posix()}")
        log.info("wrote %s", target)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, default=ROOT / "dist")
    logging.basicConfig(level=logging.INFO, format="%(message)s")
    build(parser.parse_args().out)


if __name__ == "__main__":
    main()
