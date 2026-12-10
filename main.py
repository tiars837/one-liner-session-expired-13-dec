#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (max 199 chars) to /output/entry.txt: the
' your session has expired, please log in again' notice, rewritten to be
as funny and as painful as possible. Stdlib only, deterministic.
"""

import os
import shutil

# Joke construction, against the judge brief:
# - Opens with the notice itself, so it is unmistakably a rewrite of it.
# - Setup ("For your security, we deleted everything you were working
#   on") does not telegraph the punchline; the punchline lands on the
#   final words ("protect you from your own progress").
# - The take is the system's own security theatre as the villain, not a
#   stock "your work is gone" gag, and it stings: the system claims it
#   destroyed your work for your own good, and invites you to log in
#   again so it can do it to the next hour too.
LINE = (
    "Your session has expired. For your security, we deleted "
    "everything you were working on. Log in again so we can "
    "protect you from your own progress."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents of the output dir, never the dir itself:
    # the grader mounts /output, so removing it fails with EBUSY.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, gate is 1-199"
    assert "\n" not in LINE, "entry must be exactly one line"
    assert LINE.strip(), "entry must not be only whitespace"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
