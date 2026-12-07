#!/usr/bin/env python3
"""Check (and where possible fix) everything the skill's scripts need.

Run once at the start of a session:  python check_env.py
Prints READY or a clear list of problems.
"""
import importlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "..", "assets", "fonts")
problems = []


def pip(pkg):
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", pkg], check=False)


for mod, pkg in (("PIL", "pillow"), ("fontTools", "fonttools"), ("openpyxl", "openpyxl")):
    try:
        importlib.import_module(mod)
    except ImportError:
        pip(pkg)
        try:
            importlib.import_module(mod)
        except ImportError:
            problems.append(f"Python package {pkg} could not be installed")

try:
    from PIL import features

    if not features.check("raqm"):
        # Pillow wheels need the system FriBiDi library to switch Raqm on.
        if shutil.which("apt-get"):
            subprocess.run("apt-get install -y -q libfribidi0 >/dev/null 2>&1 || sudo apt-get install -y -q libfribidi0 >/dev/null 2>&1", shell=True)
        importlib.reload(features)
        if not features.check("raqm"):
            problems.append(
                "Odia text shaping is OFF (Pillow Raqm unavailable, libfribidi missing). "
                "Images with Odia must NOT be made here. Make English images only, and put Odia "
                "text in Canva instead, then tell the team."
            )
except Exception as e:  # noqa: BLE001
    problems.append(f"Pillow check failed: {e}")

for f in ("NotoSansOriya.ttf", "NotoSans.ttf"):
    if not os.path.exists(os.path.join(FONTS, f)):
        problems.append(f"Font missing: assets/fonts/{f}")

if not shutil.which("ffmpeg"):
    try:
        import imageio_ffmpeg  # noqa: F401
    except ImportError:
        pip("imageio-ffmpeg")
    try:
        import imageio_ffmpeg

        imageio_ffmpeg.get_ffmpeg_exe()
    except Exception:
        problems.append("ffmpeg not available: reels cannot be made here (images still work)")

if problems:
    print("NOT READY")
    for p in problems:
        print(" -", p)
    sys.exit(1)
print("READY: Odia shaping on, fonts present, ffmpeg available, Excel writer available")
