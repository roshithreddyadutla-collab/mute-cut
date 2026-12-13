"""Remove audio and subtitles while copying the first video stream without re-encoding."""
import argparse
from pathlib import Path
import shutil
import subprocess


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if not shutil.which("ffmpeg"):
        parser.error("Install FFmpeg and add it to PATH.")
    if not args.source.is_file():
        parser.error("Source file does not exist.")
    if args.output.suffix.lower() != ".mp4":
        parser.error("Expected a .mp4 output file.")
    options = "-map 0:v:0 -c:v copy".split()
    return subprocess.call([
        "ffmpeg", "-hide_banner", "-loglevel", "error", "-n",
        "-i", str(args.source.resolve()), *options, str(args.output.resolve())
    ])


if __name__ == "__main__":
    raise SystemExit(main())
