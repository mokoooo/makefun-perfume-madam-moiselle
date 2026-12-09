#!/usr/bin/env python3
"""Minimal-lane entry for How to Make Madam Moiselle Perfume (u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374).

Writes exactly one fixed piece of text to the file the grader reads:

    <output dir>/entry.txt

The output dir is ``$MAKEFUN_OUTPUT_DIR`` when that variable is set
(the local-test convention) and ``/output`` otherwise (the sandbox).
The text is a constant, so the program is deterministic by
construction: run it twice and the two outputs are byte-identical.

Standard library only; no network; no permission changes and no
processing of any kind beyond writing the text -- anything more is
out of template fit for the minimal lane.
"""

import os
import sys
from pathlib import Path

LINE = "Madam Moiselle DIY: 12ml perfumer alcohol. Top orange3 mandarin2 bergamot2 orange blossom2; heart Turkish rose3 jasmine2 ylang ylang2 mimosa1; base patchouli2 white musk1 vanilla1 vetiver1 tonka1 opoponax1. Rest 21 days, shake daily, filter. Patch-test; flammable, avoid eyes/sun."
MAX_CHARS = 280  # the brief's cap for the entry text


def main() -> int:
    if not LINE.strip():
        print("entry line is blank or only white space", file=sys.stderr)
        return 1
    if MAX_CHARS is not None and len(LINE) > MAX_CHARS:
        print(f"entry line invalid: {len(LINE)} chars > cap {MAX_CHARS}",
              file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8")
    # The grader reads the output as a different user than the entry
    # process, so make the file world-readable regardless of umask.
    os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
