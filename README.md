# yt2mp3

A simple command-line tool to download YouTube videos as MP3 files.

## Requirements

- Python 3.10+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/)

### Installing Dependencies

**macOS (Homebrew):**
```bash
brew install yt-dlp ffmpeg
```

**Debian/Ubuntu:**
```bash
sudo apt-get update && sudo apt-get install -y yt-dlp ffmpeg
```

**Arch Linux:**
```bash
sudo pacman -S yt-dlp ffmpeg
```

**Fedora:**
```bash
sudo dnf install yt-dlp ffmpeg
```

**Via pipx (yt-dlp only):**
```bash
pipx install yt-dlp
# Still install ffmpeg via your package manager
```

## Usage

```bash
python3 yt2mp3.py <youtube_url> [-o <output_template>] [-q <quality>]
```

### Options

| Option | Description | Default |
|--------|-------------|---------|
| `-o, --output` | Output filename template | `%(title)s.%(ext)s` |
| `-q, --quality` | Audio quality in kbps | `192` |

### Examples

Download a video with default settings:
```bash
python3 yt2mp3.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

Download with custom quality (320 kbps):
```bash
python3 yt2mp3.py "https://youtu.be/abc123" -q 320
```

Download with custom filename template:
```bash
python3 yt2mp3.py "https://youtu.be/abc123" -o "%(uploader)s - %(title)s.%(ext)s"
```

### Output Template Variables

Common template variables (from yt-dlp):
- `%(title)s` - Video title
- `%(uploader)s` - Channel name
- `%(ext)s` - File extension (always `mp3`)
- `%(id)s` - Video ID
- `%(upload_date)s` - Upload date (YYYYMMDD)

See [yt-dlp output template documentation](https://github.com/yt-dlp/yt-dlp#output-template) for more options.

## Features

- Extracts audio and converts to MP3
- Embeds thumbnail as cover art
- Adds metadata tags
- Single video mode (ignores playlists)

## License

MIT
