#!/usr/bin/env python3
"""Render branded Dr. Opinion post images (PNG) from a JSON spec.

Usage:
  python render_post.py spec.json --out OUT_DIR [--brand brand.json]

spec.json:
{
  "doctor": {"name": "...", "specialty": "...", "credentials": "...",
             "reg_no": "...", "photo": "path/to/photo.jpg"},
  "posts": [
    {"id": "W1-GBP", "template": "tip", "size": "gbp", "lang": "en",
     "kicker": "...", "headline": "...", "bullets": ["...", "..."]},
    ...
  ]
}

Templates: tip, question, myth_fact, awareness, cover, point, cta
Sizes: portrait (1080x1350), square (1080x1080), gbp (1200x900), reel (1080x1920)

Writes one PNG per post plus manifest.json with checks. Exits non-zero if any post fails.
"""
import argparse
import json
import os
import sys

from PIL import Image, ImageDraw, ImageOps

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textlib as T  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIZES = {
    "portrait": (1080, 1350),
    "square": (1080, 1080),
    "gbp": (1200, 900),
    "reel": (1080, 1920),
}
DEFAULT_BRAND = os.path.join(HERE, "..", "assets", "brand.json")


def load_json(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def hex_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i : i + 2], 16) for i in (0, 2, 4))


def label(brand, key, lang):
    labels = brand.get("labels", {})
    return labels.get(lang, {}).get(key) or labels.get("en", {}).get(key) or key


def circle_photo(path, d, fallback_text, bg, fg):
    """Circular doctor photo, or initials if no photo."""
    mask = Image.new("L", (d, d), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, d - 1, d - 1), fill=255)
    if path and os.path.exists(path):
        img = ImageOps.fit(Image.open(path).convert("RGB"), (d, d))
    else:
        img = Image.new("RGB", (d, d), bg)
        initials = "".join(w[0] for w in fallback_text.replace("Dr.", "").split()[:2]).upper()
        f = T.font_for(initials, int(d * 0.38), 700)
        dr = ImageDraw.Draw(img)
        w = f.getlength(initials)
        dr.text(((d - w) / 2, d * 0.26), initials, font=f, fill=fg)
    out = Image.new("RGBA", (d, d))
    out.paste(img, (0, 0), mask)
    return out


class Canvas:
    def __init__(self, size, brand):
        self.W, self.H = SIZES[size]
        self.size = size
        self.b = brand
        self.c = {k: hex_rgb(v) for k, v in brand["colors"].items()}
        self.img = Image.new("RGB", (self.W, self.H), self.c["background"])
        self.d = ImageDraw.Draw(self.img)
        self.pad = int(self.W * 0.075)
        self.s = self.W / 1080  # scale factor
        # Reels: Instagram/YouTube overlay UI at top and bottom, keep branding out of those zones.
        self.safe_top = int(self.H * 0.10) if size == "reel" else 0
        self.safe_bottom = int(self.H * 0.17) if size == "reel" else 0

    def px(self, v):
        return int(v * self.s)

    def brand_bar(self):
        """Top bar: logo or wordmark + website."""
        h = self.px(96)
        t = self.safe_top
        self.d.rectangle((0, 0, self.W, t + h), fill=self.c["primary"])
        logo = self.b.get("logo")
        if logo and os.path.exists(logo):
            lg = Image.open(logo).convert("RGBA")
            lg.thumbnail((self.px(320), h - self.px(28)))
            self.img.paste(lg, (self.pad, t + (h - lg.height) // 2), lg)
        else:
            f = T.font_for(self.b["wordmark"], self.px(40), 700)
            self.d.text((self.pad, t + self.px(24)), self.b["wordmark"], font=f, fill=self.c["on_primary"])
        site = self.b.get("website", "")
        if site:
            f = T.font_for(site, self.px(28), 500)
            self.d.text((self.W - self.pad - f.getlength(site), t + self.px(32)), site, font=f, fill=self.c["on_primary"])
        return t + h

    def doctor_strip(self, doc):
        """Bottom strip: photo, name, specialty, credentials."""
        h = self.px(190)
        y0 = self.H - h - self.safe_bottom
        self.d.rectangle((0, y0, self.W, self.H), fill=self.c["surface"])
        self.d.rectangle((0, y0, self.W, y0 + self.px(6)), fill=self.c["accent"])
        dia = self.px(128)
        ph = circle_photo(doc.get("photo"), dia, doc.get("name", "Dr"), self.c["primary"], self.c["on_primary"])
        self.img.paste(ph, (self.pad, y0 + (h - dia) // 2 + self.px(3)), ph)
        x = self.pad + dia + self.px(28)
        maxw = self.W - x - self.pad
        y = y0 + self.px(34)
        name = T.clean(doc.get("name", ""))
        f, lines, sz = T.fit_text(name, maxw, self.px(52), self.px(40), self.px(26), 700)
        y = T.draw_lines(self.d, (x, y), lines[:1], f, sz, self.c["text"], 1.2)
        spec = T.clean(doc.get("specialty", ""))
        if spec:
            f, lines, sz = T.fit_text(spec, maxw, self.px(40), self.px(28), self.px(20), 500)
            y = T.draw_lines(self.d, (x, y + self.px(4)), lines[:1], f, sz, self.c["primary"], 1.2)
        if self.b.get("show_credentials", True):
            cred = ", ".join(p for p in [doc.get("credentials", ""), doc.get("reg_no", "")] if p)
            cred = T.clean(cred)
            if cred:
                f, lines, sz = T.fit_text(cred, maxw, self.px(34), self.px(22), self.px(16), 400)
                T.draw_lines(self.d, (x, y + self.px(6)), lines[:1], f, sz, self.c["muted"], 1.2)
        return y0

    def text_block(self, text, x, y, w, h, start, weight, color, min_size=None, align="left"):
        text = T.clean(text)
        f, lines, sz = T.fit_text(text, w, h, self.px(start), min_size or self.px(20), weight)
        end = T.draw_lines(self.d, (x, y), lines, f, sz, color, 1.25, align, w)
        return end

    def kicker(self, text, x, y, size=32):
        text = T.clean(text)
        if not text:
            return y
        sz = self.px(size)
        f = T.font_for(text, sz, 700)
        tw = f.getlength(text)
        ph, pv = self.px(24), self.px(12)
        hh = int(sz * 1.35 + 2 * pv)
        self.d.rounded_rectangle((x, y, x + tw + 2 * ph, y + hh), radius=hh // 2, fill=self.c["accent"])
        self.d.text((x + ph, y + pv), text, font=f, fill=self.c["on_accent"])
        return y + hh


def render(post, doctor, brand):
    size = post.get("size", "portrait")
    if size not in SIZES:
        raise T.RenderError(f"Unknown size '{size}'")
    cv = Canvas(size, brand)
    lang = post.get("lang", "en")
    tpl = post.get("template", "tip")
    top = cv.brand_bar() + cv.px(56)
    bottom = cv.doctor_strip(doctor) - cv.px(48)
    base = cv.img
    layer = Image.new("RGBA", base.size, (0, 0, 0, 0))
    cv.img, cv.d = layer, ImageDraw.Draw(layer)
    x, w = cv.pad, cv.W - 2 * cv.pad
    y = top

    if tpl in ("tip", "cover", "point", "awareness"):
        if tpl == "awareness" and post.get("date_label"):
            y = cv.kicker(post["date_label"], x, y) + cv.px(24)
        elif post.get("kicker"):
            y = cv.kicker(post["kicker"], x, y) + cv.px(24)
        if tpl == "point" and post.get("number"):
            f = T.font_for(str(post["number"]), cv.px(150), 800)
            cv.d.text((x, y - cv.px(10)), str(post["number"]), font=f, fill=cv.c["accent"])
            y += cv.px(190)
        avail = bottom - y
        head_share = 0.42 if post.get("bullets") or post.get("body") else 0.9
        big = 96 if tpl in ("cover", "point") else 84
        y = cv.text_block(post.get("headline", ""), x, y, w, int(avail * head_share), big, 800, cv.c["text"], cv.px(34))
        y += cv.px(28)
        if post.get("bullets"):
            remaining = bottom - y
            per = max(cv.px(60), remaining // max(1, len(post["bullets"])))
            for b in post["bullets"]:
                cv.d.ellipse((x, y + cv.px(16), x + cv.px(16), y + cv.px(32)), fill=cv.c["accent"])
                y = cv.text_block(b, x + cv.px(36), y, w - cv.px(36), per - cv.px(14), 54, 500, cv.c["text"], cv.px(22))
                y += cv.px(14)
        elif post.get("body"):
            cv.text_block(post["body"], x, y, w, bottom - y, 54, 400, cv.c["muted"], cv.px(22))

    elif tpl == "question":
        y = cv.kicker(post.get("kicker") or label(brand, "patients_ask", lang), x, y) + cv.px(28)
        avail = bottom - y
        qy = y
        y = cv.text_block(post.get("question", ""), x + cv.px(34), y, w - cv.px(34), int(avail * 0.45), 78, 800, cv.c["text"], cv.px(30))
        cv.d.rectangle((x, qy + cv.px(6), x + cv.px(10), y - cv.px(10)), fill=cv.c["accent"])
        y += cv.px(36)
        cv.text_block(post.get("answer", ""), x, y, w, bottom - y, 52, 400, cv.c["muted"], cv.px(22))

    elif tpl == "myth_fact":
        avail = bottom - y
        half = (avail - cv.px(30)) // 2
        for key, txt, fill, tcol in (
            ("myth", post.get("myth", ""), cv.c["surface"], cv.c["text"]),
            ("fact", post.get("fact", ""), cv.c["primary"], cv.c["on_primary"]),
        ):
            cv.d.rounded_rectangle((x, y, x + w, y + half), radius=cv.px(28), fill=fill)
            ly = cv.kicker(label(brand, key, lang), x + cv.px(30), y + cv.px(28))
            cv.text_block(txt, x + cv.px(30), ly + cv.px(18), w - cv.px(60), half - (ly - y) - cv.px(48), 64, 600, tcol, cv.px(22))
            y += half + cv.px(30)

    elif tpl == "cta":
        y = cv.text_block(post.get("headline", ""), x, y, w, int((bottom - y) * 0.5), 96, 800, cv.c["text"], cv.px(34))
        y += cv.px(30)
        if post.get("body"):
            y = cv.text_block(post["body"], x, y, w, int((bottom - y) * 0.6), 56, 400, cv.c["muted"], cv.px(22))
        if post.get("contact"):
            cv.kicker(post["contact"], x, y + cv.px(36), 40)
    else:
        raise T.RenderError(f"Unknown template '{tpl}'")
    # Centre the content block vertically between the brand bar and the doctor strip.
    bbox = layer.getbbox()
    dy = 0
    if bbox:
        dy = int(((top + bottom) - (bbox[1] + bbox[3])) / 2)
        dy = max(top - bbox[1], min(dy, bottom - bbox[3]))
    base.paste(layer, (0, dy), layer)
    return base


def all_text(post, doctor):
    parts = [post.get(k, "") for k in ("kicker", "headline", "body", "question", "answer", "myth", "fact", "date_label", "contact")]
    parts += post.get("bullets", [])
    parts += [doctor.get(k, "") for k in ("name", "specialty", "credentials", "reg_no")]
    return " ".join(p for p in parts if p)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    ap.add_argument("--brand", default=DEFAULT_BRAND)
    a = ap.parse_args()

    T.require_shaping()
    spec = load_json(a.spec)
    brand = load_json(a.brand)
    doctor = spec.get("doctor", {})
    os.makedirs(a.out, exist_ok=True)
    manifest, failed = [], 0
    for post in spec.get("posts", []):
        pid = post.get("id", f"post{len(manifest)+1}")
        rec = {"id": pid, "template": post.get("template"), "size": post.get("size", "portrait")}
        text = all_text(post, doctor)
        rec["has_odia"] = T.has_odia(text)
        emoji = T.EMOJI_RE.findall(text)
        if emoji:
            rec["warning"] = "Emoji removed (fonts cannot draw them): " + "".join(emoji)
        miss = T.missing_glyphs(T.clean(text))
        if miss:
            rec.update(ok=False, error="Characters the font cannot draw: " + " ".join(miss))
            failed += 1
            manifest.append(rec)
            continue
        try:
            img = render(post, doctor, brand)
            path = os.path.join(a.out, f"{pid}.png")
            img.save(path, optimize=True)
            rec.update(ok=True, file=path)
        except T.RenderError as e:
            rec.update(ok=False, error=str(e))
            failed += 1
        manifest.append(rec)
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, ensure_ascii=False, indent=2)
    for r in manifest:
        print(("OK   " if r.get("ok") else "FAIL ") + r["id"] + ("  " + r.get("error", r.get("warning", "")) if not r.get("ok") or r.get("warning") else ""))
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
