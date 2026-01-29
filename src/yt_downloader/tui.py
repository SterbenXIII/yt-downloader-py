from textual.app import App, ComposeResult
from textual.containers import Container, Horizontal
from textual.widgets import Button, Footer, Header, Input, Label, Log

from .core import download_liked_music, download_playlist


class YouTubeMusicDownloaderApp(App):
    CSS = """
    Screen {
        layout: vertical;
    }
    .box {
        height: auto;
        border: solid green;
        margin: 1;
        padding: 1;
    }
    #status {
        background: $primary;
        color: auto;
        padding: 1;
        text-align: center;
    }
    Log {
        height: 1fr;
        border: solid blue;
        background: $surface;
    }
    """

    BINDINGS = [("q", "quit", "Quit"), ("l", "download_liked", "Download Liked")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Container(
            Label("YouTube Music Downloader", id="status"),
            Input(placeholder="Enter Playlist URL (leave empty for Liked Songs)", id="url_input"),
            Horizontal(
                Button("Download Liked Songs", variant="success", id="btn_liked"),
                Button("Download From URL", variant="primary", id="btn_url"),
                classes="box",
            ),
            Log(id="log"),
        )
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn_liked":
            self.action_download_liked()
        elif event.button.id == "btn_url":
            self.download_from_url()

    def action_download_liked(self) -> None:
        log = self.query_one(Log)
        log.write_line("🚀 Starting Download for Liked Songs...")
        self.run_worker(self.download_liked_worker, exclusive=True, thread=True)

    def download_from_url(self) -> None:
        url_input = self.query_one("#url_input", Input)
        url = url_input.value.strip()
        log = self.query_one(Log)

        if not url:
            log.write_line("❌ Error: Please enter a valid URL.")
            return

        log.write_line(f"🚀 Starting Download for Playlist: {url}...")
        self.run_worker(lambda: self.download_playlist_worker(url), exclusive=True, thread=True)

    def download_liked_worker(self):
        # Redirect stdout/print to the log widget?
        # For simplicity, we will just run the function.
        # Ideally, we should capture the output or modify core functions to yield progress.
        # But core functions print to stdout. Textual captures stdout by default? No.
        # We might not see the tqdm progress bar here easily without more work.
        try:
            download_liked_music(max_workers=1)
            self.query_one(Log).write_line("✅ Download Completed!")
        except Exception as e:
            self.query_one(Log).write_line(f"❌ Error: {e}")

    def download_playlist_worker(self, url: str):
        try:
            download_playlist(url=url, max_workers=1)
            self.query_one(Log).write_line("✅ Download Completed!")
        except Exception as e:
            self.query_one(Log).write_line(f"❌ Error: {e}")


def main():
    app = YouTubeMusicDownloaderApp()
    app.run()
