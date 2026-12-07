"""Shared text helpers: correct Odia shaping, font choice, wrapping, glyph checks.

Odia needs complex text shaping (conjuncts, vowel signs). Pillow only does this with
the Raqm layout engine. Without it Odia renders broken, so we stop instead of guessing.
"""
import os
import re
import unicodedata

from PIL import ImageFont, features

HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = os.path.join(HERE, "..", "assets", "fonts")
ODIA_FONT = os.path.join(FONT_DIR, "NotoSansOriya.ttf")
LATIN_FONT = os.path.join(FONT_DIR, "NotoSans.ttf")

ODIA_RE = re.compile(r"[଀-୿]")
# Emoji and pictographs are not in our fonts; they would show as empty boxes.
EMOJI_RE = re.compile(
    "[\U0001F000-\U0001FAFF☀-➿️‍\U0001F1E6-\U0001F1FF]"
)


class RenderError(RuntimeError):
    pass


def require_shaping():
    """Fail loudly if Raqm (HarfBuzz + FriBiDi) is not active."""
    if not features.check("raqm"):
        raise RenderError(
            "Odia text shaping is not available (Pillow Raqm is off, usually because "
            "libfribidi is missing). Do NOT render Odia without it. Run scripts/check_env.py "
            "for fixes."
        )


def has_odia(text):
    return bool(ODIA_RE.search(text or ""))


def clean(text):
    """Remove emoji (unsupported by our fonts) and normalise to NFC."""
    text = unicodedata.normalize("NFC", text or "")
    return EMOJI_RE.sub("", text).strip()


_cache = {}


def font_for(text, size, weight=400):
    """Pick the Odia font if the text contains Odia, else the Latin font."""
    path = ODIA_FONT if has_odia(text) else LATIN_FONT
    key = (path, size, weight)
    if key in _cache:
        return _cache[key]
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    try:
        axes = f.get_variation_axes()
        vals = []
        for ax in axes:
            name = ax["name"].decode() if isinstance(ax["name"], bytes) else ax["name"]
            if name.lower().startswith("weight"):
                vals.append(max(ax["minimum"], min(ax["maximum"], weight)))
            else:
                vals.append(ax["default"])
        f.set_variation_by_axes(vals)
    except Exception:
        pass
    _cache[key] = f
    return f


_cmap_cache = {}


def missing_glyphs(text):
    """Return characters in text that the chosen font cannot draw."""
    from fontTools.ttLib import TTFont

    path = ODIA_FONT if has_odia(text) else LATIN_FONT
    if path not in _cmap_cache:
        _cmap_cache[path] = set(TTFont(path).getBestCmap().keys())
    cmap = _cmap_cache[path]
    bad = set()
    for ch in text:
        if ch.isspace() or ord(ch) in (0x200C, 0x200D):  # spaces, ZWNJ, ZWJ
            continue
        if ord(ch) not in cmap:
            bad.add(ch)
    return sorted(bad)


def wrap(text, font, max_width):
    """Greedy word wrap using shaped widths. Works for Odia (space separated)."""
    lines = []
    for para in text.split("\n"):
        words = para.split(" ")
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if font.getlength(trial) <= max_width or not cur:
                cur = trial
            else:
                lines.append(cur)
                cur = w
        lines.append(cur)
    return lines


def fit_text(text, max_width, max_height, start_size, min_size=22, weight=400, line_gap=1.25):
    """Largest font size (<= start_size) where wrapped text fits the box."""
    size = start_size
    while size >= min_size:
        f = font_for(text, size, weight)
        lines = wrap(text, f, max_width)
        h = int(len(lines) * size * line_gap)
        if h <= max_height and all(f.getlength(l) <= max_width for l in lines):
            return f, lines, size
        size -= 2
    f = font_for(text, min_size, weight)
    lines = wrap(text, f, max_width)
    if int(len(lines) * min_size * line_gap) > max_height:
        raise RenderError(f"Text too long for its box even at {min_size}px: {text[:60]}...")
    return f, lines, min_size


def draw_lines(draw, xy, lines, font, size, fill, line_gap=1.25, align="left", box_width=None):
    x, y = xy
    for ln in lines:
        dx = 0
        if align == "center" and box_width:
            dx = (box_width - font.getlength(ln)) / 2
        draw.text((x + dx, y), ln, font=font, fill=fill)
        y += int(size * line_gap)
    return y
