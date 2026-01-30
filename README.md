# yt-downloader-py

**[English](#english) | [Українська](#українська)**

---

## English

**yt-downloader-py** is a Python-based utility for downloading music from YouTube Music. It offers both a Command Line Interface (CLI) and a Terminal User Interface (TUI) for an enhanced user experience.

### Features

- **Download Playlists**: Easily download entire playlists from YouTube Music.
- **Download Liked Songs**: specialized command to download your liked songs.
- **Terminal User Interface (TUI)**: An interactive TUI powered by `textual` for easier navigation and control.
- **Progress Tracking**: Visual progress bars using `tqdm` (CLI) and native widgets (TUI).
- **Metadata**: Automatically tags downloaded files with metadata.

### Prerequisites

- Python 3.11 or higher
- [Poetry](https://python-poetry.org/docs/#installation) for dependency management

### Installation

1. Clone the repository:

    ```bash
    git clone https://github.com/your-username/yt-downloader-py.git
    cd yt-downloader-py
    ```

2. Install dependencies using Poetry:

    ```bash
    poetry install
    ```

    Or use the provided Makefile:

    ```bash
    make install
    ```

### Usage

#### CLI Mode

You can run the downloader directly from the command line:

- **Run the main CLI:**

  ```bash
  poetry run yt-music-dl --help
  ```

  or

  ```bash
  make run
  ```

- **Download a Playlist:**

  ```bash
  poetry run yt-music-dl "<playlist-url>"
  ```

  *(Note: Ensure you wrap the URL in quotes)*

- **Download Liked Songs:**

  ```bash
  # Assuming 'liked' is a command or you have a specific flow for it
  poetry run liked_song_downloader liked
  ```

#### TUI Mode

For a more interactive experience, launch the Terminal User Interface:

```bash
poetry run yt-music-dl tui
```

or

```bash
make tui
```

### Development

To check code quality and linting:

```bash
make lint
```

### License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## Українська

**yt-downloader-py** — це утиліта на Python для завантаження музики з YouTube Music. Вона пропонує як інтерфейс командного рядка (CLI), так і термінальний інтерфейс користувача (TUI) для зручнішої роботи.

### Особливості

- **Завантаження плейлистів**: Легко завантажуйте цілі плейлисти з YouTube Music.
- **Завантаження вподобаних пісень**: Спеціальна команда для завантаження ваших улюблених треків.
- **Термінальний інтерфейс (TUI)**: Інтерактивний інтерфейс на базі `textual` для зручної навігації.
- **Відстеження прогресу**: Візуальні шкали прогресу за допомогою `tqdm` (CLI) та віджетів (TUI).
- **Метадані**: Автоматичне додавання тегів до завантажених файлів.

### Вимоги

- Python 3.11 або новіше
- [Poetry](https://python-poetry.org/docs/#installation) для керування залежностями

### Встановлення

1. Клонуйте репозиторій:

    ```bash
    git clone https://github.com/your-username/yt-downloader-py.git
    cd yt-downloader-py
    ```

2. Встановіть залежності за допомогою Poetry:

    ```bash
    poetry install
    ```

    Або скористайтеся Makefile:

    ```bash
    make install
    ```

### Використання

#### Режим командного рядка (CLI)

Ви можете запускати завантажувач безпосередньо з терміналу:

- **Запуск головного CLI:**

  ```bash
  poetry run yt-music-dl --help
  ```

  або

  ```bash
  make run
  ```

- **Завантаження плейлиста:**

  ```bash
  poetry run yt-music-dl "<посилання-на-плейлист>"
  ```

  *(Примітка: Переконайтеся, що посилання взято в лапки)*

- **Завантаження вподобаних пісень:**

  ```bash
  poetry run liked_song_downloader liked
  ```

#### Режим TUI

Для інтерактивної роботи запустіть термінальний інтерфейс:

```bash
poetry run yt-music-dl tui
```

або

```bash
make tui
```

### Розробка

Для перевірки якості коду та лінтингу:

```bash
make lint
```

### Ліцензія

Цей проєкт поширюється під ліцензією MIT. Деталі дивіться у файлі [LICENSE](LICENSE).
