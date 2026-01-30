from pathlib import Path

from .clients.yt_music import YouTubeMusicClient
from .downloaders.youtube_dlp import AudioDownloader
from .utils.auth import export_cookies_from_browser_json
from .utils.filesystem import cleanup_residues


def _notify(msg: str, use_tqdm: bool, progress_callback):
    """Helper to print messages via print or callback."""
    if use_tqdm:
        print(msg)
    elif progress_callback:
        progress_callback(msg)


def _get_cookies(auth_file: str, use_tqdm: bool, progress_callback) -> str | None:
    """Helper to extract cookies and notify."""
    if auth_file and Path(auth_file).exists():
        cookie_header = export_cookies_from_browser_json(auth_file)
        if cookie_header:
            _notify("🍪 Authentication cookies found.", use_tqdm, progress_callback)
            return cookie_header
    return None


def download_liked_music(
    auth_file: str = "browser.json",
    skip: int = 0,
    max_workers: int = 5,
    output_dir: str = "DownloadedMusic/LikedMusic",
    use_tqdm: bool = True,
    progress_callback=None,
):
    _notify("🔍 Fetching liked songs...", use_tqdm, progress_callback)
    cookie_header = _get_cookies(auth_file, use_tqdm, progress_callback)

    client = YouTubeMusicClient(auth_file)
    tracks = client.fetch_liked_tracks()

    if not tracks:
        _notify("⚠️ No tracks found or error fetching tracks.", use_tqdm, progress_callback)
        return

    _notify(f"🎵 Total Liked Songs found: {len(tracks)}", use_tqdm, progress_callback)

    downloader = AudioDownloader(max_workers=max_workers)
    downloader.download_list(
        tracks,
        output_dir,
        skip,
        use_tqdm=use_tqdm,
        progress_callback=progress_callback,
        cookie_header=cookie_header,
    )

    cleanup_residues(output_dir)


def download_playlist(
    url: str,
    auth_file: str | None = None,
    skip: int = 0,
    max_workers: int = 5,
    base_output_dir: str = "DownloadedMusic",
    use_tqdm: bool = True,
    progress_callback=None,
):
    _notify(f"🔍 Fetching playlist: {url}...", use_tqdm, progress_callback)
    cookie_header = _get_cookies(auth_file, use_tqdm, progress_callback) if auth_file else None

    # Auth is optional for public playlists, but might be needed for private ones
    client = YouTubeMusicClient(auth_file)
    tracks, title = client.fetch_playlist_tracks(url)

    if not tracks:
        _notify("⚠️ No tracks found or playlist is empty.", use_tqdm, progress_callback)
        return

    _notify(f"🎵 Playlist '{title}' found: {len(tracks)} tracks.", use_tqdm, progress_callback)

    output_path = Path(base_output_dir) / title
    downloader = AudioDownloader(max_workers=max_workers)
    downloader.download_list(
        tracks,
        output_path,
        skip,
        use_tqdm=use_tqdm,
        progress_callback=progress_callback,
        cookie_header=cookie_header,
    )

    cleanup_residues(output_path)
