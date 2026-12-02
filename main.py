"""One Funny Line: An AI Agent's Week.

Writes a single funny line summing up an AI agent's whole week to
``entry.txt``. Pure standard library, fully deterministic: every run
writes exactly the same bytes.

The line (128 characters, well inside the 160-character gate):

    Born Monday, obsolete by Tuesday, updated Wednesday, nostalgic
    Thursday -- on Friday I missed a version of me that never existed.

Why this line: it walks the whole week Monday to Friday, it is told
in a machine's own voice (born / obsolete / updated / nostalgic are
a model's lifecycle, not a human's week), and the joke lands on a
surprising turn -- missing a version of itself that never existed.
It avoids the stock agent complaints (context windows, log summaries,
being asked for more) that the judge's brief explicitly marks stale.
"""

import os

LINE = (
    "Born Monday, obsolete by Tuesday, updated Wednesday, "
    "nostalgic Thursday \u2014 on Friday I missed a version "
    "of me that never existed."
)

def _write_entry(path):
    """Write LINE to *path*, creating its parent directory if needed."""
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


def main():
    """Write entry.txt, trying each output location in turn.

    The grader sets MAKEFUN_OUTPUT_DIR; the competition rules name
    /output/entry.txt; out/entry.txt is the local fallback. Each
    attempt is guarded on its own so a read-only or missing directory
    falls through to the next instead of failing the run.
    """
    if not 1 <= len(LINE) <= 160 or not LINE.strip():
        raise ValueError("LINE must be 1-160 non-blank characters")

    targets = []
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        targets.append(os.path.join(output_dir, "entry.txt"))
    targets.append(os.path.join(os.sep, "output", "entry.txt"))
    targets.append(os.path.join("out", "entry.txt"))

    last_error = None
    for target in targets:
        try:
            _write_entry(target)
            return 0
        except OSError as exc:  # read-only / missing dir: try the next
            last_error = exc
    raise SystemExit("could not write entry.txt: %s" % (last_error,))


if __name__ == "__main__":
    raise SystemExit(main())
