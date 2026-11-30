#!/usr/bin/env python3
"""Collect a reference short for style analysis.

Writes references/<upload_date>_<id>/ with:
  meta.json        title, channel, duration, views, likes, engagement, tags, description
  thumbnail.*      cover image
  transcript.txt   timed subtitles (ko/en, auto or manual), if any
  cuts.json        shot boundaries + average shot length (needs a video file)
  sheet_*.jpg      contact sheets, 2 frames per second (needs a video file)
  analysis.md      analysis skeleton copied from references/TEMPLATE.md

Usage:
  python tools/fetch_ref.py URL                 # metadata + subtitles + thumbnail, tries video download
  python tools/fetch_ref.py URL --video my.mp4  # also cut detection + frames from a local file
  python tools/fetch_ref.py --video my.mp4 --name tiktok_xxx   # local file only (TikTok/Reels)

YouTube blocks video download from cloud IPs (HTTP 403). There, the script
keeps metadata/subtitles and skips frames. Upload the mp4 or use the
Higgsfield video_analysis_create tool for visuals.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REF_DIR = ROOT / "references"
SCENE_THRESHOLD = 0.3


def fetch_youtube(url: str, out: Path | None, try_video: bool) -> tuple[Path, Path | None]:
    import yt_dlp

    base = {
        "quiet": True,
        "no_warnings": True,
        "noprogress": True,
        "ignore_no_formats_error": True,
        "js_runtimes": {"node": {}},
    }
    with yt_dlp.YoutubeDL({**base, "skip_download": True}) as ydl:
        info = ydl.extract_info(url, download=False)

    folder = out or REF_DIR / f"{info.get('upload_date', 'nodate')}_{info['id']}"
    folder.mkdir(parents=True, exist_ok=True)

    opts = {
        **base,
        "skip_download": True,
        "writethumbnail": True,
        "writesubtitles": True,
        "writeautomaticsub": True,
        "subtitleslangs": ["ko", "en"],
        "subtitlesformat": "vtt",
        "outtmpl": str(folder / "src.%(ext)s"),
    }
    with yt_dlp.YoutubeDL(opts) as ydl:
        try:
            ydl.process_ie_result(info, download=True)
        except Exception as e:  # subtitles/thumbnail are optional
            print(f"note: subtitle/thumbnail step failed: {e}", file=sys.stderr)

    for thumb in folder.glob("src.*"):
        if thumb.suffix in {".webp", ".jpg", ".png"}:
            thumb.rename(folder / f"thumbnail{thumb.suffix}")

    write_meta(info, folder)
    write_transcript(folder)

    video = None
    if try_video:
        vopts = {
            **base,
            "format": "bv*[height<=720]+ba/b[height<=720]/b",
            "outtmpl": str(folder / "video.%(ext)s"),
            "merge_output_format": "mp4",
        }
        try:
            with yt_dlp.YoutubeDL(vopts) as ydl:
                ydl.download([url])
            video = next(folder.glob("video.*"), None)
        except Exception as e:
            print(f"note: video download failed ({str(e)[:120]}). "
                  "Upload the file or use video_analysis_create.", file=sys.stderr)
    return folder, video


def write_meta(info: dict, folder: Path) -> None:
    views = info.get("view_count") or 0
    likes = info.get("like_count") or 0
    comments = info.get("comment_count") or 0
    w, h = info.get("width"), info.get("height")
    meta = {
        "url": info.get("webpage_url"),
        "title": info.get("title"),
        "channel": info.get("channel") or info.get("uploader"),
        "channel_followers": info.get("channel_follower_count"),
        "upload_date": info.get("upload_date"),
        "duration_sec": info.get("duration"),
        "aspect": f"{w}x{h}" if w and h else None,
        "vertical": bool(w and h and h > w),
        "views": views,
        "likes": likes,
        "comments": comments,
        "like_rate_pct": round(likes / views * 100, 2) if views else None,
        "comment_rate_pct": round(comments / views * 100, 3) if views else None,
        "tags": info.get("tags"),
        "hashtags": re.findall(r"#\w+", info.get("description") or ""),
        "description": info.get("description"),
        "music": {k: info.get(k) for k in ("track", "artist") if info.get(k)},
    }
    (folder / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))


def write_transcript(folder: Path) -> None:
    vtts = sorted(folder.glob("src.*.vtt"), key=lambda p: (".ko." not in p.name, p.name))
    if not vtts:
        return
    lines, last = [], None
    ts_re = re.compile(r"^(\d\d):(\d\d):(\d\d)\.\d+ -->")
    stamp = "00:00"
    for raw in vtts[0].read_text(errors="ignore").splitlines():
        m = ts_re.match(raw)
        if m:
            h, mi, s = map(int, m.groups())
            stamp = f"{h * 60 + mi:02d}:{s:02d}"
            continue
        text = re.sub(r"<[^>]+>", "", raw).strip()
        if not text or text == last or text.startswith(("WEBVTT", "Kind:", "Language:")):
            continue
        lines.append(f"[{stamp}] {text}")
        last = text
    (folder / "transcript.txt").write_text(f"# source: {vtts[0].name}\n" + "\n".join(lines) + "\n")


def probe_duration(video: Path) -> float:
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(video)],
        capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def analyze_video(video: Path, folder: Path) -> None:
    duration = probe_duration(video)
    log = subprocess.run(
        ["ffmpeg", "-hide_banner", "-i", str(video), "-vf",
         f"select='gt(scene,{SCENE_THRESHOLD})',showinfo", "-f", "null", "-"],
        capture_output=True, text=True).stderr
    cuts = [round(float(t), 2) for t in re.findall(r"pts_time:([\d.]+)", log)]
    bounds = [0.0] + cuts + [duration]
    shots = [round(b - a, 2) for a, b in zip(bounds, bounds[1:]) if b - a > 0.05]
    (folder / "cuts.json").write_text(json.dumps({
        "duration_sec": round(duration, 2),
        "cut_times_sec": cuts,
        "shot_count": len(shots),
        "avg_shot_sec": round(sum(shots) / len(shots), 2) if shots else None,
        "shot_lengths_sec": shots,
        "first_cut_sec": cuts[0] if cuts else None,
        "scene_threshold": SCENE_THRESHOLD,
    }, indent=2))

    for old in folder.glob("sheet_*.jpg"):
        old.unlink()
    # 2 fps, 6x4 tiles = 12 s per sheet, each tile stamped with its time
    subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", str(video), "-vf",
         "fps=2,scale=240:-2,drawtext=text='%{pts\\:hms}':x=4:y=4:fontsize=14:"
         "fontcolor=white:box=1:boxcolor=black@0.6,tile=6x4",
         str(folder / "sheet_%02d.jpg")], check=True)


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("url", nargs="?", help="YouTube / Shorts URL")
    p.add_argument("--video", type=Path, help="local video file for cuts + frames")
    p.add_argument("--name", help="folder name under references/ (default: <date>_<id>)")
    p.add_argument("--no-download", action="store_true", help="skip the video download attempt")
    a = p.parse_args()
    if not a.url and not a.video:
        p.error("give a URL, --video, or both")

    out = REF_DIR / a.name if a.name else None
    video = None
    if a.url:
        folder, video = fetch_youtube(a.url, out, try_video=not a.no_download and not a.video)
    else:
        folder = out or REF_DIR / a.video.stem
        folder.mkdir(parents=True, exist_ok=True)

    if a.video:
        video = a.video
    if video:
        analyze_video(video, folder)

    analysis = folder / "analysis.md"
    if not analysis.exists():
        shutil.copy(REF_DIR / "TEMPLATE.md", analysis)
    print(folder.relative_to(ROOT))
    for f in sorted(folder.iterdir()):
        print("  ", f.name)


if __name__ == "__main__":
    main()
