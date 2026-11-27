"""Entry point for make.fun news-image-20261126 (b8, numbers variant).

The entry image is rendered at build time by gen.py (Pillow) and shipped in
this repository as entry.png. This program does one thing only: copy that
shipped image into the grader's output directory.

Why a copy, not a re-render: the grader runs with the Python standard
library only (nothing is installed before it runs), so this program imports
nothing beyond os and shutil. Pillow is a build-time dependency only; it is
never imported here, and never needed at grade time.

Contract (from the bounty rules):
  - The program runs twice, and both runs must write the same bytes.
    Copying a fixed shipped file satisfies that by construction.
  - The output path is MAKEFUN_OUTPUT_DIR/entry.png, defaulting to
    ./out/entry.png when the variable is unset, exactly as the rules ask.
  - The image is at most 1024x1024 pixels and at most 1 MiB; the shipped
    file is checked against both caps before submit (see README.md).

What the image sums up (Thursday 26 November 2026, 50 stories):
  - Hero trio: Macy's 100th Thanksgiving parade postponed by storm (first
    weather postponement ever); IRGC claim of 2 tankers hit by mines in the
    Strait of Hormuz (supertanker, 2m barrels); global markets rebound as
    the new Trump tariffs look milder than feared.
  - Ten cards: Gaza, Kyiv, Bogor, Netanyahu, North Korea, SpaceX Starmind,
    UK migration, Russia budget, Bangkok oil depot, Germany arrests.
  - ALSO column: 37 more stories from the same day, each tagged [C]
    confirmed, [R] reported, or [CL] claim, with a two-line DATE CHECK
    strip naming the near-miss stories that are NOT 26 November news
    (COP31 22 Nov, Shenzhou-24 25 Nov, Cairo tanker 25 Nov, and others).

Layout (V6): masthead on top; staggered heroes (big Macy's left, Hormuz
and tariffs stacked right); cards 2 rows x 5; schematic world map left
with numbered pins and a legend; ALSO column right; sources footer.

No network, no secrets, no environment reads beyond MAKEFUN_OUTPUT_DIR.
The destination directory is created if it does not exist yet. The copy is
verified by byte size after writing, so a truncated write fails loudly
instead of submitting a short file.
"""
import os
import shutil

# The shipped image lives next to this file in the repository.
_SRC_NAME = "entry.png"

# Output file name required by the bounty.
_DST_NAME = "entry.png"


def _repo_dir():
    """Absolute directory of this file (the read-only repo at grade time)."""
    return os.path.dirname(os.path.abspath(__file__))


def _output_path():
    """MAKEFUN_OUTPUT_DIR/entry.png, defaulting to ./out/entry.png."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    return os.path.join(out_dir, _DST_NAME)


def main():
    src = os.path.join(_repo_dir(), _SRC_NAME)
    dst = _output_path()
    parent = os.path.dirname(dst)
    if parent:
        os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    # Both grader runs must write the same bytes; a fixed shipped file
    # already guarantees that, but verify the copy landed whole anyway.
    if os.path.getsize(src) != os.path.getsize(dst):
        raise RuntimeError("entry.png copy is incomplete")
    return dst


if __name__ == "__main__":
    print(main())
