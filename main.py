"""Write a deadpan commit message about a variable renamed across 214 files."""

import os
from pathlib import Path
import tempfile


ENTRY_LINE = "chore: rename one variable (214 files, no behaviour change, allegedly)"


def write_entry() -> Path:
    if not ENTRY_LINE.strip() or len(ENTRY_LINE) > 140:
        raise ValueError("The entry must contain 1 to 140 non-blank characters.")
    if any(character in ENTRY_LINE for character in "\r\n") or len(ENTRY_LINE.splitlines()) != 1:
        raise ValueError("The entry must occupy a single line.")

    payload = ENTRY_LINE.encode("utf-8")
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured is not None:
        directory = Path(configured)
        directory.mkdir(parents=True, exist_ok=True)
        destination = directory / "entry.txt"
        destination.write_bytes(payload)
        return destination

    for directory in (Path("/output"), Path("./out")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            destination = directory / "entry.txt"
            destination.write_bytes(payload)
            return destination
        except OSError:
            continue

    destination = Path(tempfile.mkdtemp(prefix="makefun-")) / "entry.txt"
    destination.write_bytes(payload)
    return destination


if __name__ == "__main__":
    write_entry()
