# CLAUDE.md

Context for AI assistants working with this codebase.

## Project Overview

yt2mp3 is a single-file CLI tool that downloads YouTube videos as MP3 files using yt-dlp and ffmpeg.

## Project Structure

```
yt2mp3/
├── yt2mp3.py      # Main script (single file, no external Python deps)
├── LICENSE         # MIT license
├── CLAUDE.md      # AI assistant context
├── README.md      # User documentation
└── .gitignore
```

## Running

```bash
python3 yt2mp3.py <youtube_url>
python3 yt2mp3.py <url> -o "%(uploader)s - %(title)s.%(ext)s"
python3 yt2mp3.py <url> -q 320
```

## External Dependencies

- Python 3.10+ (stdlib only — no pip packages)
- yt-dlp (CLI)
- ffmpeg (CLI)

## Code Architecture

Single module with four functions:
- `check_dependencies()` — verifies yt-dlp and ffmpeg are on PATH
- `print_install_suggestions()` — prints platform-specific install instructions for missing deps
- `download_mp3()` — builds and runs the yt-dlp command
- `main()` — argparse setup, dependency check, orchestration
