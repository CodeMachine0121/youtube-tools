import argparse
import os
import sys
import yt_dlp


SUPPORTED_FORMATS = {"mp3", "mp4", "wav", "aac", "m4a", "webm"}
AUDIO_FORMATS = {"mp3", "wav", "aac", "m4a"}
BAR_WIDTH = 40


def parse_args():
    parser = argparse.ArgumentParser(description="Download YouTube video/audio")
    parser.add_argument("-u", "--url", required=True, help="YouTube video URL")
    parser.add_argument("-t", "--type", required=True, choices=sorted(SUPPORTED_FORMATS), help="Output format")
    return parser.parse_args()


def make_progress_hook():
    def hook(d):
        if d["status"] == "downloading":
            total = d.get("total_bytes") or d.get("total_bytes_estimate", 0)
            downloaded = d.get("downloaded_bytes", 0)
            if total:
                pct = downloaded / total
                filled = int(BAR_WIDTH * pct)
                bar = "█" * filled + "░" * (BAR_WIDTH - filled)
                sys.stdout.write(f"\r[{bar}] {pct:.0%}")
                sys.stdout.flush()
        elif d["status"] == "finished":
            sys.stdout.write(f"\r[{'█' * BAR_WIDTH}] 100%\n")
            sys.stdout.flush()
    return hook


def download(url: str, fmt: str) -> tuple[bytes, str]:
    is_audio = fmt in AUDIO_FORMATS

    postprocessors = []
    if is_audio:
        postprocessors.append({
            "key": "FFmpegExtractAudio",
            "preferredcodec": fmt,
            "preferredquality": "192",
        })

    ydl_opts = {
        "format": "bestaudio/best" if is_audio else "bestvideo+bestaudio/best",
        "postprocessors": postprocessors,
        "outtmpl": "downloads/%(title)s.%(ext)s",
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "progress_hooks": [make_progress_hook()],
    }

    os.makedirs("downloads", exist_ok=True)

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        filename = ydl.prepare_filename(info)
        if is_audio:
            base = os.path.splitext(filename)[0]
            filename = f"{base}.{fmt}"

    with open(filename, "rb") as f:
        stream = f.read()

    return stream, filename


def main():
    args = parse_args()

    stream, filename = download(args.url, args.type)

    print(f"Saved: {filename}")
    return stream


if __name__ == "__main__":
    main()
