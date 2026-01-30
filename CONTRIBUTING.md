# Contributing to yt-downloader-py

Thank you for your interest in contributing to yt-downloader-py! We welcome contributions from everyone. This document outlines the process for contributing to the project.

## Getting Started

1. **Fork the repository**: Click the "Fork" button on the GitHub page to create your own copy of the repository.
2. **Clone the repository**: Clone your forked repository to your local machine.

    ```bash
    git clone https://github.com/YOUR_USERNAME/yt-downloader-py.git
    cd yt-downloader-py
    ```

3. **Set up the environment**: Make sure you have Python 3.11+ and Poetry installed.

    ```bash
    poetry install
    ```

## Development Workflow

1. **Create a branch**: specific to the feature or bug fix you are working on.

    ```bash
    git checkout -b feature/your-feature-name
    ```

2. **Make changes**: Implement your changes.
3. **Run linting**: Ensure your code follows the project's coding standards.

    ```bash
    make lint
    ```

4. **Test your changes**: Verify that your changes work as expected. You can run the application using:

    ```bash
    make run
    # or
    make tui
    ```

## Submitting Changes

1. **Commit your changes**: Write clear and concise commit messages.

    ```bash
    git add .
    git commit -m "Add feature: description of your changes"
    ```

2. **Push to your fork**:

    ```bash
    git push origin feature/your-feature-name
    ```

3. **Create a Pull Request**: Go to the original repository on GitHub and create a Pull Request from your forked repository. Provide a detailed description of your changes.

## Code Style

- We use `ruff` for linting and formatting.
- Ensure your code is clean and follows standard Python practices.

## Reporting Issues

If you find a bug or have a suggestion, please open an issue on the GitHub repository. Provide as much detail as possible to help us understand and resolve the issue.

Thank you for contributing!
