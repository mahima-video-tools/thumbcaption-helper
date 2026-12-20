"""Core helpers: caption timing, thumbnail text checks, image size checks.

Standard library only, so creators can run this anywhere Python 3.9+ runs.
"""
from __future__ import annotations

import struct
from pathlib import Path


def split_words(text: str, words_per_caption: int = 7) -> list[str]:
    """Split a script into caption-sized chunks of words."""
    if words_per_caption < 1:
        raise ValueError("words_per_caption must be at least 1")
    words = text.split()
    return [
        " ".join(words[i : i + words_per_caption])
        for i in range(0, len(words), words_per_caption)
    ]


def _timestamp(seconds: float) -> str:
    ms = int(round(seconds * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def make_srt(text: str, duration_seconds: float, words_per_caption: int = 7) -> str:
    """Build an SRT subtitle file, spreading captions evenly over the audio.

    Even spreading is a starting point for creators to refine in an editor;
    it keeps every caption on screen for the same share of the voiceover.
    """
    if duration_seconds <= 0:
        raise ValueError("duration_seconds must be positive")
    chunks = split_words(text, words_per_caption)
    if not chunks:
        return ""
    step = duration_seconds / len(chunks)
    blocks = []
    for i, chunk in enumerate(chunks):
        start = _timestamp(i * step)
        end = _timestamp((i + 1) * step)
        blocks.append(f"{i + 1}\n{start} --> {end}\n{chunk}\n")
    return "\n".join(blocks)


def check_thumbnail_text(text: str, max_words: int = 6, max_chars: int = 42) -> list[str]:
    """Return readability warnings for thumbnail headline text (empty = good)."""
    warnings = []
    words = text.split()
    if not words:
        return ["Thumbnail text is empty."]
    if len(words) > max_words:
        warnings.append(
            f"{len(words)} words is a lot for a thumbnail; {max_words} or fewer reads faster on mobile."
        )
    if len(text) > max_chars:
        warnings.append(
            f"{len(text)} characters may shrink too small on mobile; aim for {max_chars} or fewer."
        )
    long_words = [w for w in words if len(w) > 14]
    if long_words:
        warnings.append(f"Very long word(s) may overflow: {', '.join(long_words)}")
    return warnings


def image_size(path: str | Path) -> tuple[int, int]:
    """Return (width, height) of a PNG or JPEG without external libraries."""
    data = Path(path).read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[12:16] == b"IHDR":
        width, height = struct.unpack(">II", data[16:24])
        return width, height
    if data[:2] == b"\xff\xd8":  # JPEG: scan segments for a start-of-frame
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xFF:
                i += 1
                continue
            marker = data[i + 1]
            if marker in (0xC0, 0xC1, 0xC2):
                height, width = struct.unpack(">HH", data[i + 5 : i + 9])
                return width, height
            length = struct.unpack(">H", data[i + 2 : i + 4])[0]
            i += 2 + length
    raise ValueError(f"Unsupported or unreadable image: {path}")


def check_thumbnail_image(path: str | Path, width: int = 1280, height: int = 720) -> list[str]:
    """Return warnings if an image is not the expected thumbnail size."""
    w, h = image_size(path)
    if (w, h) == (width, height):
        return []
    return [f"Image is {w}x{h}; YouTube thumbnails work best at {width}x{height}."]
