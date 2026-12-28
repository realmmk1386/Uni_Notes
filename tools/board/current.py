"""Print only the path of a single recently refreshed, local live frame."""
import re
import time
from pathlib import Path


def current(folder):
    if folder.resolve() != folder or not folder.is_dir():
        return []
    frames = []
    for path in folder.glob("*.png"):
        if not re.fullmatch(r"[a-f0-9]{32}\.png", path.name) or path.resolve() != path:
            continue
        try:
            if path.is_file() and 0 <= time.time() - path.stat().st_mtime < 100:
                frames.append(path)
        except FileNotFoundError:
            continue
    return frames


if __name__ == "__main__":
    frames = current(Path(__file__).resolve().parents[2] / "Boards" / ".live")
    if len(frames) != 1:
        raise SystemExit("Multiple live boards" if frames else "No active live board")
    print(frames[0])
