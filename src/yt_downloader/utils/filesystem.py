import re
from pathlib import Path

from tqdm import tqdm


def sanitize_filename(name: str) -> str:
    """Sanitizes a string to be safe for use as a filename."""
    return re.sub(r'[<>:"/\\|?*]', "_", name)

def cleanup_residues(folder_path: str | Path) -> None:
    """Removes non-mp3 files from the specified folder."""
    path = Path(folder_path)
    tqdm.write(f"🧹 Cleaning residues in: {path}")

    if not path.exists():
        return

    count = 0
    for file in path.iterdir():
        if file.is_file() and file.suffix.lower() != ".mp3":
            try:
                file.unlink()
                count += 1
            except Exception as e:
                tqdm.write(f"⚠️ Failed to delete {file.name}: {e}")

    tqdm.write(f"✨ Cleanup finished. Removed {count} files.")
