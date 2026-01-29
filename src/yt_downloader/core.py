from typing import Optional

from click import Path

from .clients.yt_music import YouTubeMusicClient
from .downloaders.youtube_dlp import AudioDownloader
from .models import Track
from .utils.filesystem import cleanup_residues


def download_liked_music(
    auth_file: str = "browser.json",
    skip: int = 0,
    max_workers: int = 5,
    output_dir: str = "DownloadedMusic/LikedMusic",
):
    print("🔍 Fetching liked songs...")
    client = YouTubeMusicClient(auth_file)
    tracks = client.fetch_liked_tracks()

    if not tracks:
        print("⚠️ No tracks found or error fetching tracks.")
        return

    print(f"🎵 Total Liked Songs found: {len(tracks)}")

    downloader = AudioDownloader(max_workers=max_workers)
    downloader.download_list(tracks, output_dir, skip)

    cleanup_residues(output_dir)


def download_playlist(
    url: str,
    auth_file: Optional[str] = None,
    skip: int = 0,
    max_workers: int = 5,
    base_output_dir: str = "DownloadedMusic",
):
    print(f"🔍 Fetching playlist: {url}...")
    # Auth is optional for public playlists, but might be needed for private ones
    client = YouTubeMusicClient(auth_file)
    tracks, title = client.fetch_playlist_tracks(url)

    if not tracks:
        print("⚠️ No tracks found or playlist is empty.")
        return

    print(f"🎵 Playlist '{title}' found: {len(tracks)} tracks.")

    output_path = Path.join(base_output_dir, title)
    downloader = AudioDownloader(max_workers=max_workers)
    downloader.download_list(tracks, output_path, skip)

    cleanup_residues(output_path)
