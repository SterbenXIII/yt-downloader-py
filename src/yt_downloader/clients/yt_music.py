from typing import List, Tuple, Optional
from ytmusicapi import YTMusic
from ..models import Track

class YouTubeMusicClient:
    def __init__(self, auth_path: Optional[str] = None):
        """
        Initialize the YouTube Music client.
        
        Args:
            auth_path: Path to the browser.json file for authentication.
                       If None, runs in unauthenticated mode.
        """
        self.client = YTMusic(auth_path) if auth_path else YTMusic()

    def fetch_liked_tracks(self, limit: int = 10000) -> List[Track]:
        """Fetches liked songs from the user's library."""
        try:
            data = self.client.get_liked_songs(limit=limit)
            return [
                Track(title=t["title"], video_id=t["videoId"], artist=self._get_artists(t))
                for t in data.get("tracks", [])
                if t.get("videoId")
            ]
        except Exception as e:
            # Handle cases where get_liked_songs might fail or return unexpected structure
            print(f"Error fetching liked songs: {e}")
            return []

    def fetch_playlist_tracks(self, playlist_source: str) -> Tuple[List[Track], str]:
        """
        Fetches tracks from a specific playlist.
        
        Args:
            playlist_source: The URL or ID of the playlist.
            
        Returns:
            A tuple containing a list of Tracks and the playlist title.
        """
        # Extract ID if a full URL is provided
        if "list=" in playlist_source:
             playlist_id = playlist_source.split("list=")[-1].split("&")[0]
        else:
             playlist_id = playlist_source

        data = self.client.get_playlist(playlist_id, limit=None)

        tracks = [
            Track(title=t["title"], video_id=t["videoId"], artist=self._get_artists(t))
            for t in data.get("tracks", [])
            if t.get("videoId")
        ]
        title = data.get("title", "Unknown_Playlist")

        return tracks, title

    def _get_artists(self, track_data: dict) -> str:
        artists = track_data.get("artists", [])
        if artists:
            return ", ".join([a.get("name", "") for a in artists])
        return "Unknown Artist"
