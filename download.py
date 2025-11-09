#!/usr/bin/env python3
import sys
import subprocess
import os
from pathlib import Path


def install_ytdlp():
    """Install yt-dlp if not already installed"""
    try:
        import yt_dlp

        return True
    except ImportError:
        print("yt-dlp not found. Installing...")
        try:
            subprocess.check_call([sys.executable, "-m", "pip", "install", "yt-dlp"])
            import yt_dlp

            return True
        except Exception as e:
            print(f"Failed to install yt-dlp: {e}")
            return False


def download_video(url, output_path=None):
    """Download video from YouTube URL"""
    if not install_ytdlp():
        return False

    import yt_dlp

    # Set default output path to Downloads folder
    if output_path is None:
        output_path = str(Path.home() / "Downloads" / "%(title)s.%(ext)s")

    ydl_opts = {
        "outtmpl": output_path,
        "format": "best[height<=1440]/best",  # Download best quality up to 1440p
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"Downloading: {url}")
            ydl.download([url])
            print("Download completed successfully!")
            return True
    except Exception as e:
        print(f"Error downloading video: {e}")
        return False


def main():
    if len(sys.argv) < 2:
        print(
            "Usage: download <YouTube_URL> <output_directory(default Downloads folder)>"
        )
        print("Example: download https://www.youtube.com/watch?v=t2v_5Z_tEuQ")
        sys.exit(1)

    url = sys.argv[1]
    output_path = sys.argv[2] if len(sys.argv) > 2 else None

    if not url.startswith(("http://", "https://")):
        print("Error: Please provide a valid YouTube URL")
        sys.exit(1)

    success = download_video(url, output_path)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
