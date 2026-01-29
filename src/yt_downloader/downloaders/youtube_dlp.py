import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import List
from tqdm import tqdm
import yt_dlp

from ..models import Track
from ..utils.filesystem import sanitize_filename

class AudioDownloader:
    def __init__(self, max_workers: int = 5):
        self.max_workers = max_workers

    def _download_track(
        self, track: Track, idx: int, total: int, save_path: str
    ) -> str:
        safe_title = sanitize_filename(track.title)
        
        # We can construct the final filename to check existence.
        # yt-dlp default template with mp3 conversion usually results in .mp3
        # We will force a specific filename format.
        file_path = os.path.join(save_path, f"{safe_title}.mp3")

        if os.path.exists(file_path):
            return f"[{idx:4d}/{total}] ⏭️ Skip: {safe_title}"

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
            'outtmpl': os.path.join(save_path, f"{safe_title}.%(ext)s"),
            'quiet': True,
            'no_warnings': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([f"https://www.youtube.com/watch?v={track.video_id}"])
            return f"[{idx:4d}/{total}] ✅ Done: {safe_title}"
        except Exception as e:
            return f"[{idx:4d}/{total}] ❌ Fail: {safe_title} ({str(e)})"

    def download_list(self, tracks: List[Track], save_path: str, skip: int = 0):
        os.makedirs(save_path, exist_ok=True)
        to_process = tracks[skip:]
        total = len(tracks)

        print(f"🚀 Starting download of {len(to_process)} tracks to '{save_path}'...")
        
        if self.max_workers > 1:
            with ThreadPoolExecutor(max_workers=self.max_workers) as executor:
                futures = {
                    executor.submit(self._download_track, t, i, total, save_path): t
                    for i, t in enumerate(to_process, start=skip + 1)
                }

                for f in tqdm(
                    as_completed(futures),
                    total=len(to_process),
                    desc="Downloading",
                    unit="track",
                ):
                    res = f.result()
                    if res:
                        tqdm.write(res)
        else:
            # Sequential execution
            for i, t in enumerate(to_process, start=skip + 1):
                res = self._download_track(t, i, total, save_path)
                if res:
                    tqdm.write(res)
