from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

import yt_dlp
from tqdm import tqdm

from ..models import Track
from ..utils.filesystem import sanitize_filename


class AudioDownloader:
    def __init__(self, max_workers: int = 5):
        self.max_workers = max_workers

    def _get_ydl_opts(self, save_path: Path, safe_title: str, cookie_header: str | None) -> dict:
        ydl_opts = {
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }, {
                'key': 'FFmpegMetadata',
            }, {
                'key': 'EmbedThumbnail',
            }],
            'outtmpl': str(save_path / f"{safe_title}.%(ext)s"),
            'quiet': True,
            'no_warnings': True,
        }

        if cookie_header:
            ydl_opts['http_headers'] = {'Cookie': cookie_header}
        return ydl_opts

    def _download_track(
        self, track: Track, idx: int, total: int, save_path: Path, cookie_header: str | None = None
    ) -> str:
        safe_title = sanitize_filename(track.title)
        file_path = save_path / f"{safe_title}.mp3"

        if file_path.exists():
            return f"[{idx:4d}/{total}] ⏭️ Skip: {safe_title}"

        ydl_opts = self._get_ydl_opts(save_path, safe_title, cookie_header)

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={track.video_id}"])
            return f"[{idx:4d}/{total}] ✅ Done: {safe_title}"
        except Exception as e:
            return f"[{idx:4d}/{total}] ❌ Fail: {safe_title} ({str(e)})"

    def _report_progress(self, res: str, use_tqdm: bool, progress_callback):
        if use_tqdm:
            tqdm.write(res)
        elif progress_callback:
            progress_callback(res)

    def _execute_parallel(self, to_process, total, save_path, cookie_header, use_tqdm, progress_callback, skip):
        """Execute downloads in parallel using ThreadPoolExecutor."""
        with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
            futures = {
                executor.submit(self._download_track, t, i, total, save_path, cookie_header): t
                for i, t in enumerate(to_process, start=skip + 1)
            }

            if use_tqdm:
                for f in tqdm(as_completed(futures), total=len(to_process), desc="Downloading", unit="track"):
                    if res := f.result():
                        tqdm.write(res)
            else:
                for f in as_completed(futures):
                    if (res := f.result()) and progress_callback:
                        progress_callback(res)

    def _execute_sequential(self, to_process, total, save_path, cookie_header, use_tqdm, progress_callback, skip):
        """Execute downloads sequentially."""
        iterable = tqdm(to_process, desc="Downloading", unit="track") if use_tqdm else to_process
        for i, t in enumerate(iterable, start=skip + 1):
            if res := self._download_track(t, i, total, save_path, cookie_header):
                self._report_progress(res, use_tqdm, progress_callback)

    def download_list(
        self,
        tracks: list[Track],
        save_path: str | Path,
        skip: int = 0,
        use_tqdm: bool = True,
        progress_callback=None,
        cookie_header: str | None = None,
    ):
        path = Path(save_path)
        path.mkdir(parents=True, exist_ok=True)

        to_process = tracks[skip:]
        total = len(tracks)

        msg = f"🚀 Starting download of {len(to_process)} tracks to '{path}'..."

        if use_tqdm:
            print(msg)
        elif progress_callback:
            progress_callback(msg)

        if self.max_workers > 1:
            self._execute_parallel(to_process, total, path, cookie_header, use_tqdm, progress_callback, skip)
        else:
            self._execute_sequential(to_process, total, path, cookie_header, use_tqdm, progress_callback, skip)
