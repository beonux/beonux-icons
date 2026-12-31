"""Take the themes out of a folder again: our own files, each by its name.

python scripts/uninstall.py FOLDER

A file of somebody else stays, also inside one of our themes, and so does its folder.
"""

from __future__ import annotations

import sys
from pathlib import Path

THEMES = Path(__file__).resolve().parent.parent / "themes"


def take_out(folder: Path, themes: Path = THEMES) -> int:
    """Remove each file and link that `make install` puts there, then the folders left empty. Say how many went."""
    ours = [path.relative_to(themes) for path in themes.rglob("*")]
    folders = [name for name in ours if (themes / name).is_dir() and not (themes / name).is_symlink()]
    taken = 0
    for name in set(ours) - set(folders):
        path = folder / name
        if path.is_symlink() or path.is_file():
            path.unlink()
            taken += 1
    for name in sorted(folders, key=lambda name: len(name.parts), reverse=True):
        path = folder / name
        if path.is_dir() and not path.is_symlink() and not any(path.iterdir()):
            path.rmdir()
    return taken


def main(words: list[str]) -> int:
    """The folder has to be named: there is none to guess."""
    if len(words) != 1 or not words[0]:
        print("usage: uninstall.py FOLDER", file=sys.stderr)
        return 2
    print(f"uninstall: {take_out(Path(words[0]))} files and links taken out of {words[0]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
