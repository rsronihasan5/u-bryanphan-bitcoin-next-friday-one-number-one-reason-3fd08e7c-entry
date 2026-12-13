"""Bitcoin Next Friday: One Number, One Reason.

Writes one exact BTC price call for Friday 18 Dec 2026, with the single
market reason behind it, to /output/entry.txt (no trailing newline).
Standard library only.
"""

import os
import re
import shutil
import sys

ENTRY = (
    "BTC, Fri 18 Dec 2026: $49,730 \u2014 nine red weeks and Thu\u2013Fri "
    "ETF outflows washed out positioning, leaving shorts to cover into "
    "thin holiday books."
)

MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Enforce the gate: 1-160 chars, one line, non-blank, no controls."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError("entry length %d outside %d-%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if not text.strip():
        raise ValueError("entry is only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        if ord(ch) < 32 or ord(ch) == 127:
            raise ValueError("entry contains a control character")
    text.encode("utf-8")  # must be valid UTF-8 text
    # The brief in one check: a dated call carrying exactly one dollar
    # figure, so the number a reader checks afterwards is unambiguous.
    if "Fri 18 Dec 2026" not in text:
        raise ValueError("entry must name the Friday it prices")
    figures = re.findall(r"\$[0-9][0-9,]*", text)
    if len(figures) != 1:
        raise ValueError("entry must carry exactly one dollar figure, got %r" % figures)
    return text


def clean_contents(directory):
    """Remove only the CONTENTS of directory, never the directory itself.

    Symlinks are unlinked, never followed, so a planted link cannot make
    the cleanup delete anything outside the output directory.
    """
    for name in os.listdir(directory):
        path = os.path.join(directory, name)
        if os.path.islink(path) or os.path.isfile(path):
            os.unlink(path)
        elif os.path.isdir(path):
            shutil.rmtree(path)
        else:
            os.unlink(path)


def main():
    text = validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    clean_contents(output_dir)

    payload = text.encode("utf-8")  # exact line, no trailing newline
    staging = os.path.join(output_dir, ".entry.txt.tmp")
    with open(staging, "wb") as handle:
        handle.write(payload)
        handle.flush()
        os.fsync(handle.fileno())
    target = os.path.join(output_dir, "entry.txt")
    os.replace(staging, target)

    with open(target, "rb") as handle:
        written = handle.read()
    if written != payload:
        raise RuntimeError("readback mismatch: %r != %r" % (written, payload))
    if sorted(os.listdir(output_dir)) != ["entry.txt"]:
        raise RuntimeError("output directory must hold only entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
