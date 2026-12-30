"""File organiser by Siddharth Singh Sengar.

Moves files in a folder into category subfolders based on their extension.
Use --dry-run first to preview every move without changing anything.
"""
from __future__ import annotations

import argparse
import shutil
from collections import Counter
from pathlib import Path

CATEGORIES = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf", ".xls", ".xlsx", ".csv", ".ppt", ".pptx"},
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Audio": {".mp3", ".wav", ".flac", ".ogg", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".ipynb"},
}
EXTENSION_TO_CATEGORY = {ext: name for name, exts in CATEGORIES.items() for ext in exts}


def category_for(path: Path) -> str:
    return EXTENSION_TO_CATEGORY.get(path.suffix.lower(), "Others")


def unique_destination(folder: Path, filename: str) -> Path:
    destination = folder / filename
    counter = 1
    while destination.exists():
        destination = folder / f"{Path(filename).stem} ({counter}){Path(filename).suffix}"
        counter += 1
    return destination


def plan_moves(source: Path) -> list[tuple[Path, Path]]:
    moves = []
    for item in sorted(source.iterdir()):
        if item.is_file() and not item.name.startswith("."):
            moves.append((item, source / category_for(item) / item.name))
    return moves


def organise(source: Path, dry_run: bool = False) -> Counter:
    if not source.is_dir():
        raise NotADirectoryError(f"Not a folder: {source}")
    summary: Counter = Counter()
    for item, planned in plan_moves(source):
        destination = planned if dry_run else unique_destination(planned.parent, planned.name) if planned.parent.exists() else planned
        print(f"{'Would move' if dry_run else 'Moving'}: {item.name} -> {destination.parent.name}/{destination.name}")
        summary[destination.parent.name] += 1
        if not dry_run:
            destination.parent.mkdir(exist_ok=True)
            if destination.exists():
                destination = unique_destination(destination.parent, destination.name)
            shutil.move(str(item), str(destination))
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description="Organise files in a folder by type.")
    parser.add_argument("folder", nargs="?", default=".", help="Folder to organise (default: current folder)")
    parser.add_argument("--dry-run", action="store_true", help="Preview moves without changing anything")
    args = parser.parse_args()
    summary = organise(Path(args.folder).expanduser(), dry_run=args.dry_run)
    print("\nSummary:")
    for category, count in sorted(summary.items()):
        print(f"  {category}: {count} file(s)")
    if not summary:
        print("  Nothing to organise.")


if __name__ == "__main__":
    main()
