from typing import Annotated

import typer

from .core import download_liked_music, download_playlist
from .tui import main as tui_main


app = typer.Typer(
    name="yt-music-dl",
    help="A YouTube Music Downloader CLI",
    add_completion=False,
)


@app.command()
def liked(
    skip: Annotated[int, typer.Option(help="Number of tracks to skip from the beginning")] = 0,
    auth: Annotated[
        str, typer.Option(help="Path to browser.json authentication file")
    ] = "browser.json",
    workers: Annotated[int, typer.Option(help="Number of parallel download threads")] = 5,
):
    """
    Download your Liked Music playlist.
    Requires 'browser.json' for authentication.
    """
    download_liked_music(auth_file=auth, skip=skip, max_workers=workers)


@app.command()
def list(
    url: Annotated[str, typer.Argument(help="Playlist URL or ID")],
    skip: Annotated[int, typer.Option(help="Number of tracks to skip")] = 0,
    auth: Annotated[
        str, typer.Option(help="Path to browser.json (optional for public playlists)")
    ] = None,
    workers: Annotated[int, typer.Option(help="Number of parallel download threads")] = 5,
):
    """
    Download a specific playlist by URL or ID.
    """
    download_playlist(url, auth_file=auth, skip=skip, max_workers=workers)


@app.command()
def tui():
    """
    Launch the interactive Text User Interface (TUI).
    """

    tui_main()


def main():
    app()


if __name__ == "__main__":
    main()
