#!/usr/bin/env python3
"""Download a YouTube video as an MP3 file."""

import argparse
import shutil
import subprocess
import sys


def check_dependencies() -> list[str]:
    """Check for required external dependencies."""
    missing: list[str] = []
    if not shutil.which("yt-dlp"):
        missing.append("yt-dlp")
    if not shutil.which("ffmpeg"):
        missing.append("ffmpeg")
    return missing


def print_install_suggestions(missing: list[str]) -> None:
    """Print installation suggestions for missing dependencies."""
    print(f"Missing dependencies: {', '.join(missing)}", file=sys.stderr)
    print()
    print("Install suggestions:")
    print("  macOS (Homebrew):  brew install yt-dlp ffmpeg")
    print("  Debian/Ubuntu:     sudo apt-get update && sudo apt-get install -y yt-dlp ffmpeg")
    print("  Arch Linux:        sudo pacman -S yt-dlp ffmpeg")
    print("  Fedora:            sudo dnf install yt-dlp ffmpeg")
    print("  Via pipx (yt-dlp): pipx install yt-dlp   (still install ffmpeg via your package manager)")


def download_mp3(url: str, output_template: str, quality_kbps: int) -> int:
    """Download and convert a YouTube video to MP3."""
    cmd = [
        "yt-dlp",
        "--no-playlist",
        "--ignore-errors",
        "--extract-audio",
        "--audio-format", "mp3",
        "--audio-quality", f"{quality_kbps}K",
        "--add-metadata",
        "--embed-thumbnail",
        "--output", output_template,
        url,
    ]
    return subprocess.run(cmd).returncode


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Download a YouTube video as an MP3 file.",
        epilog="Examples:\n"
               "  %(prog)s 'https://www.youtube.com/watch?v=dQw4w9WgXcQ'\n"
               "  %(prog)s 'https://youtu.be/abc123' -q 192\n"
               "  %(prog)s 'https://youtu.be/abc123' -o '%%(uploader)s - %%(title)s.%%(ext)s'",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("url", help="YouTube video URL")
    parser.add_argument(
        "-o", "--output",
        default="%(title)s.%(ext)s",
        help="Output filename template (default: %%(title)s.%%(ext)s)",
    )
    parser.add_argument(
        "-q", "--quality",
        type=int,
        default=192,
        help="Audio quality in kbps (default: 192)",
    )
    args = parser.parse_args()

    missing = check_dependencies()
    if missing:
        print_install_suggestions(missing)
        return 2

    result = download_mp3(args.url, args.output, args.quality)
    if result == 0:
        print("Done.")
    return result


if __name__ == "__main__":
    sys.exit(main())
