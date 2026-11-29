#!/usr/bin/env python
"""Build the self-contained zip bundle for training machine deployment.

Usage:
    python ml/make_bundle.py [output_dir]

Example:
    python ml/make_bundle.py            # -> dist/pathfinder-ml-bundle-<date>.zip

Copies the current data/ catalogue into ml/data, stamps BUNDLE_INFO.json
with the git sha, and zips ml/ without venvs, caches or previous outputs.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ML_ROOT = Path(__file__).resolve().parent
REPO = ML_ROOT.parent
EXCLUDE_DIRS = {".venv", "venv", "output", "__pycache__", ".pytest_cache", "models_cache", "trained"}
# Never re-bundle archives (a downloaded bundle or a returned run left in ml/
# would otherwise be swept into the next one).
EXCLUDE_SUFFIXES = {".zip", ".tar", ".gz", ".7z", ".npy", ".safetensors"}
DATA_FILES = ["skill_graph.json", "courses.json", "course_skill_mapping.json", "free_resources_mapping.json"]


def git_sha() -> str | None:
    """Retrieve the current short git SHA for the repository.

    Returns:
        str | None: Short commit hash if git repository is present, else None.
    """
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=REPO, text=True).strip()
    except Exception:  # noqa: BLE001
        return None


def create_bundle_info(stamp: datetime) -> dict[str, Any]:
    """Generate metadata dictionary for BUNDLE_INFO.json.

    Args:
        stamp: Creation timestamp in UTC.

    Returns:
        dict[str, Any]: Dictionary containing creation timestamp, git SHA, and bundled data file list.
    """
    return {
        "created_at": stamp.isoformat(timespec="seconds"),
        "git_sha": git_sha(),
        "data_files": DATA_FILES,
    }


def should_exclude(rel: Path, p: Path) -> bool:
    """Determine whether a file path should be excluded from the zip bundle.

    Args:
        rel: Relative path of the target file from ML_ROOT.
        p: Absolute path of the target file.

    Returns:
        bool: True if path matches exclusion directories, suffixes, or hidden files.
    """
    if any(part in EXCLUDE_DIRS for part in rel.parts):
        return True
    if p.suffix.lower() in EXCLUDE_SUFFIXES:
        return True
    if p.name.startswith("."):
        return True
    return False


def copy_catalogue_files(dest_dir: Path) -> None:
    """Copy raw data catalogue files into destination directory.

    Args:
        dest_dir: Path to output directory where data files should be copied.
    """
    dest_dir.mkdir(parents=True, exist_ok=True)
    for fname in DATA_FILES:
        src = REPO / "data" / fname
        if src.exists():
            shutil.copy2(src, dest_dir / fname)


def make_bundle(out_dir: Path | None = None) -> Path:
    """Build zip bundle containing ml code and data.

    Args:
        out_dir: Directory where generated bundle zip will be saved.

    Returns:
        Path: Absolute path to created zip bundle file.
    """
    stamp = datetime.now(timezone.utc)
    out_dir = out_dir or (REPO / "dist")
    out_dir.mkdir(parents=True, exist_ok=True)

    # Sync catalogue data into ml/data
    copy_catalogue_files(ML_ROOT / "data")

    # Write BUNDLE_INFO.json
    info_path = ML_ROOT / "BUNDLE_INFO.json"
    info_path.write_text(json.dumps(create_bundle_info(stamp), indent=2), encoding="utf-8")

    bundle_name = f"pathfinder-ml-bundle-{stamp.strftime('%Y%m%d-%H%M%S')}.zip"
    zip_path = out_dir / bundle_name

    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in ML_ROOT.rglob("*"):
            if p.is_file():
                rel = p.relative_to(ML_ROOT)
                if not should_exclude(rel, p):
                    zf.write(p, arcname=Path("ml") / rel)

    return zip_path


def main() -> int:
    """CLI entrypoint for bundle creation.

    Returns:
        int: Exit status code (0 for success).
    """
    out_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    zip_path = make_bundle(out_dir)
    print(f"Created bundle: {zip_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
