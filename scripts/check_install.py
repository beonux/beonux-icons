"""Install the themes beside a file of somebody else, compare every file and link, and take them out again.

python scripts/check_install.py
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def tree(folder: Path) -> dict[str, bytes]:
    """Every file with its content, and every link with where it leads."""
    return {
        str(path.relative_to(folder)): str(path.readlink()).encode() if path.is_symlink() else path.read_bytes()
        for path in folder.rglob("*")
        if path.is_symlink() or path.is_file()
    }


def main() -> int:
    """Run `make install` and `make uninstall` as whoever builds an image does, and say what differs."""
    with tempfile.TemporaryDirectory() as stage:
        theirs = Path(stage, "usr/share/icons/beonux/theirs.svg")
        theirs.parent.mkdir(parents=True)
        theirs.write_text("<svg/>", encoding="utf-8")
        before = tree(Path(stage))
        call = ["make", "-s", "install", f"DESTDIR={stage}", "PREFIX=/usr/share/icons"]
        subprocess.run(call, cwd=ROOT, check=True)  # noqa: S603 - our own make, with fixed words
        wanted, found = tree(ROOT / "themes") | {"beonux/theirs.svg": b"<svg/>"}, tree(Path(stage))
        call[2] = "uninstall"
        subprocess.run(call, cwd=ROOT, check=True)  # noqa: S603 - our own make, with fixed words
        after = tree(Path(stage))
    found = {name.removeprefix("usr/share/icons/"): content for name, content in found.items()}
    wrong = sorted(name for name in wanted | found if wanted.get(name) != found.get(name))
    wrong += sorted(f"after uninstall: {name}" for name in before | after if before.get(name) != after.get(name))
    print("\n".join([*wrong[:20], f"install: {len(wanted)} files and links, {len(wrong)} of them different"]))
    return 1 if wrong else 0


if __name__ == "__main__":
    sys.exit(main())
