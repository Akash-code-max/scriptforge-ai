"""Check contiguous Markdown beats. Only VO lines count as speech."""
import argparse
import math
import re
from pathlib import Path


def seconds(stamp):
    fields = stamp.split(":")
    if not re.fullmatch(r"(?:\d+:)?\d+:[0-5]\d", stamp) or (
        len(fields) == 3 and int(fields[1]) >= 60
    ):
        raise ValueError(f"Invalid timestamp {stamp}")
    total = 0
    for field in fields:
        total = total * 60 + int(field)
    return total


def check(text, wpm=140, target=None):
    if not math.isfinite(wpm) or wpm <= 0:
        raise ValueError("Use a positive finite pace")
    beats = []
    end = 0
    for line in map(str.strip, text.splitlines()):
        if line.startswith("## "):
            span = line.split()[1]
            start, stop = map(seconds, span.split("-"))
            if start != end or stop <= start:
                raise ValueError(f"Expected next beat at {end}s, got {span}")
            beats.append([span, stop-start, 0, 0])
            end = stop
        elif line.startswith(("VO:", "Pause:")):
            if not beats:
                raise ValueError("Missing beat heading")
            value = line.split(":", 1)[1].strip()
            if line.startswith("VO:"):
                beats[-1][2] += sum(any(c.isalnum() for c in w) for w in value.split())
            else:
                pause = float(value)
                if not math.isfinite(pause) or pause < 0:
                    raise ValueError("Invalid pause")
                beats[-1][3] += pause
    if not beats or not any(b[2] for b in beats):
        raise ValueError("No timed speech found")
    if target is not None and target != end:
        raise ValueError(f"Timeline ends at {end}s, expected {target}s")
    for span, duration, _, pause in beats:
        if pause > duration:
            raise ValueError(f"{span} reserved time exceeds beat length")
    return [(span, words, duration - pause - words*60/wpm)
            for span, duration, words, pause in beats]


def advice(spare, wpm):
    """Give a rounded-up edit budget, preserving reserved time."""
    if spare >= -1e-8:
        return ""
    cuts = math.ceil(-spare * wpm / 60 - 1e-10)
    return f" | trim about {max(1, cuts)} words or extend by {-spare:.2f}s"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--target", type=int, help="Required timeline length in seconds")
    parser.add_argument("--wpm", type=float, default=140)
    args = parser.parse_args()
    try:
        rows = check(args.file.read_text(encoding="utf-8-sig"), args.wpm, args.target)
    except (ValueError, OSError) as error:
        parser.error(str(error))
    for span, words, spare in rows:
        print(f"{span}  {words} words  {spare:+.2f}s remaining{advice(spare, args.wpm)}")
    print(f"{len(rows)} beats | {sum(r[1] for r in rows)} spoken words")
    raise SystemExit(int(any(row[2] < -1e-8 for row in rows)))
