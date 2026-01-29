.PHONY: install run lint clean tui

install:
	poetry install

run:
	poetry run yt-music-dl --help

tui:
	poetry run yt-music-dl tui

lint:
	poetry run ruff check .

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	rm -rf .pytest_cache
	rm -rf .coverage
