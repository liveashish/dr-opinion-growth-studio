#!/usr/bin/env python3
"""Build the monthly doctor approval pack (PDF) for WhatsApp.

Usage:
  python build_approval_pack.py pack.json --out "Dr X - January approval.pdf"

pack.json:
{
  "doctor": "Dr. ...", "month": "January 2027", "reply_to": "Amar, +91 ...",
  "items": [ {"id": "P01", "date": "5 Jan", "channel": "Instagram", "asset": "out/P01.png",
              "caption_en": "...", "caption_or": "...", "flags": "optional note for reviewer"} ]
}
Odia is drawn with correct shaping (same engine as the post images).
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textlib as T  # noqa: E402

PW, PH = 1240, 1754  # A4 at 150 dpi
M = 80
TEAL, ORANGE, INK, GREY, YEL = (15, 76, 92), (227, 100, 20), (27, 27, 27), (90, 100, 105), (255, 243, 205)


def page():
    im = Image.new("RGB", (PW, PH), "white")
    return im, ImageDraw.Draw(im)


def block(d, text, x, y, w, size, weight=400, color=INK, max_h=None):
    text = T.clean(text)
    if not text:
        return y
    f, lines, sz = T.fit_text(text, w, max_h or 2000, size, 18, weight)
    return T.draw_lines(d, (x, y), lines, f, sz, color, 1.35)


def cover(meta, n):
    im, d = page()
    d.rectangle((0, 0, PW, 260), fill=TEAL)
    d.text((M, 80), "Dr. Opinion", font=T.font_for("Dr. Opinion", 64, 800), fill="white")
    d.text((M, 170), "Monthly content for your approval", font=T.font_for("a", 34, 500), fill="white")
    y = 340
    y = block(d, meta.get("doctor", ""), M, y, PW - 2 * M, 56, 800)
    y = block(d, f"{meta.get('month', '')}  ·  {n} posts", M, y + 10, PW - 2 * M, 36, 500, GREY)
    y += 60
    steps = [
        "How to approve (about 5 minutes):",
        "1. Look through each numbered post.",
        "2. Reply on WhatsApp \"OK\" to approve all.",
        "3. Or reply with the post number and the change, for example: \"P04: change the second line\".",
        "ଅନୁମୋଦନ: ସବୁ ଠିକ୍ ଥିଲେ WhatsApp ରେ \"OK\" ଲେଖନ୍ତୁ। ପରିବର୍ତ୍ତନ ଦରକାର ହେଲେ ପୋଷ୍ଟ ନମ୍ବର ସହ ଲେଖନ୍ତୁ।",
    ]
    for i, s in enumerate(steps):
        y = block(d, s, M, y + 18, PW - 2 * M, 36 if i == 0 else 32, 700 if i == 0 else 400)
    if meta.get("reply_to"):
        y = block(d, "Reply to: " + meta["reply_to"], M, y + 40, PW - 2 * M, 32, 700, ORANGE)
    return im


def post_page(it):
    im, d = page()
    d.rectangle((0, 0, PW, 120), fill=TEAL)
    d.text((M, 30), it.get("id", ""), font=T.font_for("P", 56, 800), fill="white")
    sub = "  ·  ".join(p for p in (it.get("date", ""), it.get("channel", "")) if p)
    f = T.font_for(sub, 32, 500)
    d.text((PW - M - f.getlength(sub), 44), sub, font=f, fill="white")
    y = 160
    asset = it.get("asset")
    if asset and os.path.exists(asset) and asset.lower().endswith((".png", ".jpg", ".jpeg")):
        a = Image.open(asset).convert("RGB")
        a.thumbnail((PW - 2 * M, 820))
        im.paste(a, ((PW - a.width) // 2, y))
        d.rectangle(((PW - a.width) // 2, y, (PW + a.width) // 2 - 1, y + a.height - 1), outline=(220, 220, 220))
        y += a.height + 30
    elif asset:
        y = block(d, f"Video / file: {os.path.basename(asset)} (sent separately)", M, y, PW - 2 * M, 30, 500, GREY) + 20
    if it.get("flags"):
        fh = 110
        d.rounded_rectangle((M, y, PW - M, y + fh), radius=16, fill=YEL)
        block(d, "Please check: " + it["flags"], M + 24, y + 18, PW - 2 * M - 48, 28, 500, INK, fh - 30)
        y += fh + 20
    room = PH - y - 60
    if it.get("caption_en"):
        y = block(d, "Caption (English)", M, y, PW - 2 * M, 26, 700, ORANGE)
        y = block(d, it["caption_en"], M, y + 4, PW - 2 * M, 28, 400, INK, room // 2 - 40) + 16
    if it.get("caption_or"):
        y = block(d, "Caption (Odia)", M, y, PW - 2 * M, 26, 700, ORANGE)
        block(d, it["caption_or"], M, y + 4, PW - 2 * M, 28, 400, INK, PH - y - 80)
    return im


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    T.require_shaping()
    spec = json.load(open(a.spec, encoding="utf-8"))
    items = spec.get("items", [])
    pages = [cover(spec, len(items))] + [post_page(it) for it in items]
    pages[0].save(a.out, save_all=True, append_images=pages[1:], resolution=150)
    print(f"OK {a.out} ({len(pages)} pages)")


if __name__ == "__main__":
    main()
