# ThumbCaption Helper

A small, dependency-free Python tool for documentary and history video
creators. It helps with two jobs that come up on every upload:

1. **Captions** — turn a voiceover script into an `.srt` subtitle file,
   timed evenly across the audio length, ready to refine in an editor.
2. **Thumbnail checks** — warn when a thumbnail headline is too long to
   read on a phone, and when a thumbnail image is not 1280×720.

Built from a real creator workflow: 15-minute narrated documentaries where
captions must follow the voice and thumbnail text must stay short and bold.

## Install

Requires Python 3.9+. No external packages.

```bash
pip install .
```

Or run it without installing:

```bash
PYTHONPATH=src python -m thumbcaption.cli --help
```

## Usage

Make captions from a script (900 = a 15-minute voiceover in seconds):

```bash
thumbcaption srt examples/sample-script.txt --duration 900 -o captions.srt
```

Check a thumbnail headline before designing around it:

```bash
thumbcaption check-text "44 MILLION ONE REVOLUTION?"
# OK
```

Check a thumbnail image size (PNG or JPEG):

```bash
thumbcaption check-image thumbnail.jpg
# OK   (or a WARNING with the actual size)
```

## Development

```bash
pip install pytest
pytest
```

## Roadmap

- Word-timing import from common TTS tools for exact caption sync
- Devanagari and other script-aware word counting
- Thumbnail contrast check

## License

MIT — see [LICENSE](LICENSE).
