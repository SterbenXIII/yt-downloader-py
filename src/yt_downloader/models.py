from typing import NamedTuple


class Track(NamedTuple):
    title: str
    video_id: str
    artist: str | None = None
