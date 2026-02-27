# yt2mp3

A minimal command-line tool to download YouTube videos as high-quality MP3 files. Wraps [yt-dlp](https://github.com/yt-dlp/yt-dlp) with sensible defaults: audio extraction, thumbnail embedding, and metadata tagging in a single command.

## Quick Start

```bash
# Install dependencies (macOS)
brew install yt-dlp ffmpeg

# Download a video as MP3
python3 yt2mp3.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"
```

## Requirements

- Python 3.10+
- [yt-dlp](https://github.com/yt-dlp/yt-dlp)
- [ffmpeg](https://ffmpeg.org/)

### Installing Dependencies

<details>
<summary><strong>macOS (Homebrew)</strong></summary>

```bash
brew install yt-dlp ffmpeg
```
</details>

<details>
<summary><strong>Debian / Ubuntu</strong></summary>

```bash
sudo apt-get update && sudo apt-get install -y yt-dlp ffmpeg
```
</details>

<details>
<summary><strong>Arch Linux</strong></summary>

```bash
sudo pacman -S yt-dlp ffmpeg
```
</details>

<details>
<summary><strong>Fedora</strong></summary>

```bash
sudo dnf install yt-dlp ffmpeg
```
</details>

<details>
<summary><strong>pip / pipx (yt-dlp only)</strong></summary>

```bash
pipx install yt-dlp
# Still install ffmpeg via your system package manager
```
</details>

## Usage

```
python3 yt2mp3.py <url> [-o TEMPLATE] [-q QUALITY]
```

| Option | Description | Default |
|---|---|---|
| `-o, --output` | Output filename template | `%(title)s.%(ext)s` |
| `-q, --quality` | Audio bitrate in kbps | `192` |

### Examples

```bash
# Default settings — saves as "Video Title.mp3"
python3 yt2mp3.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

# Higher quality (320 kbps)
python3 yt2mp3.py "https://youtu.be/abc123" -q 320

# Custom filename: "Channel Name - Video Title.mp3"
python3 yt2mp3.py "https://youtu.be/abc123" -o "%(uploader)s - %(title)s.%(ext)s"
```

### Output Template Variables

These are passed directly to yt-dlp. Common ones:

| Variable | Description |
|---|---|
| `%(title)s` | Video title |
| `%(uploader)s` | Channel name |
| `%(ext)s` | File extension (always `mp3`) |
| `%(id)s` | Video ID |
| `%(upload_date)s` | Upload date (`YYYYMMDD`) |

See the full list in the [yt-dlp output template docs](https://github.com/yt-dlp/yt-dlp#output-template).

## What It Does

Under the hood, `yt2mp3` runs `yt-dlp` with these flags:

- `--extract-audio --audio-format mp3` — extract and convert to MP3
- `--embed-thumbnail` — embed the video thumbnail as cover art
- `--add-metadata` — tag the file with title, artist, etc.
- `--no-playlist` — download only the single video, not the full playlist

## License

[MIT](LICENSE)
