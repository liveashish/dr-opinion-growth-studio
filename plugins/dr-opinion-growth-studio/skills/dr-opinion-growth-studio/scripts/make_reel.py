#!/usr/bin/env python3
"""Turn reel slide PNGs (1080x1920, from render_post.py size "reel") into an MP4 reel.

Usage:
  python make_reel.py --slides s1.png s2.png s3.png --out reel.mp4
                      [--seconds 3.5] [--durations 3 4 4] [--music track.mp3]

- Gentle zoom on each slide, cross-fade between slides.
- Text is already inside the slides (rendered with correct Odia shaping), so ffmpeg
  never draws text itself (its text filter cannot be trusted with Odia).
- If no music is given, a silent audio track is added: Instagram treats video with
  no audio track badly. Licensed trending audio is best added inside the Instagram app.
"""
import argparse
import os
import shutil
import subprocess
import sys

FPS = 30
W, H = 1080, 1920
XF = 0.5  # cross-fade seconds


def ffmpeg_bin():
    exe = shutil.which("ffmpeg")
    if exe:
        return exe
    try:
        import imageio_ffmpeg
    except ImportError:
        subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", "imageio-ffmpeg"], check=True)
        import imageio_ffmpeg
    return imageio_ffmpeg.get_ffmpeg_exe()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--slides", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=float, default=3.5)
    ap.add_argument("--durations", nargs="*", type=float)
    ap.add_argument("--music")
    a = ap.parse_args()

    n = len(a.slides)
    durs = a.durations if a.durations else [a.seconds] * n
    if len(durs) != n:
        sys.exit("durations count must match slides count")
    for s in a.slides:
        if not os.path.exists(s):
            sys.exit(f"missing slide: {s}")

    cmd = [ffmpeg_bin(), "-y", "-hide_banner", "-loglevel", "error"]
    for s, d in zip(a.slides, durs):
        cmd += ["-loop", "1", "-t", f"{d + XF:.2f}", "-i", s]
    total = sum(durs) + XF  # each slide shows d seconds; fades overlap the extra XF
    if a.music:
        cmd += ["-i", a.music]
    else:
        cmd += ["-f", "lavfi", "-t", f"{total:.2f}", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"]

    parts = []
    for i, d in enumerate(durs):
        frames = int((d + XF) * FPS)
        parts.append(
            f"[{i}:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},"
            f"zoompan=z='min(zoom+0.0004,1.05)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
            f":d={frames}:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p[v{i}]"
        )
    last, offset = "v0", 0.0
    for i in range(1, n):
        offset += durs[i - 1]
        out = f"x{i}"
        parts.append(f"[{last}][v{i}]xfade=transition=fade:duration={XF}:offset={offset:.2f}[{out}]")
        last = out
    ai = n
    if a.music:
        parts.append(f"[{ai}:a]atrim=0:{total:.2f},afade=t=in:d=0.8,afade=t=out:st={max(0, total - 1.5):.2f}:d=1.5[aout]")
    else:
        parts.append(f"[{ai}:a]anull[aout]")
    cmd += [
        "-filter_complex", ";".join(parts),
        "-map", f"[{last}]", "-map", "[aout]",
        "-t", f"{total:.2f}",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-r", str(FPS),
        "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", a.out,
    ]
    subprocess.run(cmd, check=True)
    print(f"OK {a.out} ({total:.1f}s, {n} slides)")


if __name__ == "__main__":
    main()
