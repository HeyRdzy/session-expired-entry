"""Your Session Has Expired: The One-Line Version That Hurts.

make.fun bounty entry: writes exactly one line, at most 199 characters,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local testing outside the grader's container).

The line rewrites the 'your session has expired, please log in again'
notice so it hurts funny:

- It opens with the site's own excuse, "For your security," then assigns
  blame in active voice: WE expired your session, WE deleted the form.
- The lost work is specific and counted: a 47-field form, gone.
- The exact notice survives in the middle: "Please log in again".
- The punchline is withheld until the final three words. The setup
  never mentions cookies, so "our 214 tracking cookies never logged
  out" reverses the security claim at the last possible moment: the
  one party the site protected you from was you, while 214 trackers
  kept their session forever.

Deterministic, no network, no input files, no dependencies.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

ENTRY = (
    "For your security, we expired your session and deleted your "
    "47-field form. Please log in again — our 214 tracking cookies "
    "never logged out."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
