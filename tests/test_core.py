import struct
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from thumbcaption.core import (  # noqa: E402
    check_thumbnail_image,
    check_thumbnail_text,
    image_size,
    make_srt,
    split_words,
)


def test_split_words():
    assert split_words("one two three four", 2) == ["one two", "three four"]


def test_make_srt_timing():
    srt = make_srt("one two three four", duration_seconds=4, words_per_caption=2)
    assert "00:00:00,000 --> 00:00:02,000" in srt
    assert "00:00:02,000 --> 00:00:04,000" in srt


def test_thumbnail_text_ok_and_long():
    assert check_thumbnail_text("44 MILLION ONE REVOLUTION?") == []
    assert check_thumbnail_text(" ".join(["word"] * 9)) != []


def test_png_size(tmp_path):
    png = tmp_path / "thumb.png"
    header = b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR"
    header += struct.pack(">II", 1280, 720) + b"\x08\x02\x00\x00\x00"
    png.write_bytes(header)
    assert image_size(png) == (1280, 720)
    assert check_thumbnail_image(png) == []
