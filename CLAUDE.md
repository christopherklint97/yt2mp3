# CLAUDE.md

This file provides context for AI assistants working with this codebase.

## Project Overview

yt2mp3 is a simple command-line tool that downloads YouTube videos and converts them to MP3 format using yt-dlp and ffmpeg.

## Project Structure

```
yt2mp3/
├── yt2mp3.py      # Main Python script
├── yt2mp3.sh      # Original bash script (deprecated)
├── CLAUDE.md      # This file
├── README.md      # User documentation
└── .gitignore     # Git ignore file
```

## Key Commands

```bash
# Run the script
python3 yt2mp3.py <youtube_url>

# With custom output template
python3 yt2mp3.py <url> -o "%(uploader)s - %(title)s.%(ext)s"

# With custom quality
python3 yt2mp3.py <url> -q 320
```

## Dependencies

- Python 3.10+
- yt-dlp (external CLI tool)
- ffmpeg (external CLI tool)

## Code Architecture

The Python script has three main functions:
- `check_dependencies()` - Verifies yt-dlp and ffmpeg are installed
- `download_mp3()` - Calls yt-dlp with appropriate flags
- `main()` - Parses arguments and orchestrates the download

## Output Template Variables

Common yt-dlp template variables:
- `%(title)s` - Video title
- `%(uploader)s` - Channel name
- `%(ext)s` - File extension
- `%(id)s` - Video ID
