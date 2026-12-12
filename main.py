"""Your Session Has Expired: The One-Line Version That Hurts.

make.fun bounty entry: writes exactly one line, at most 199 characters,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when set, for
local testing outside the grader's container).

The line rewrites the 'your session has expired, please log in again'
notice so it hurts funny:

- It keeps the site's own notice nearly verbatim: "Your session
  expired after 15 idle minutes. Please log in again".
- The reversal is causal, not decorative: the one idle minute that
  killed the session was spent waiting on the site's own security
  step. You were "idle" for 16 minutes waiting for their 2FA code —
  one minute longer than the timeout their code was supposed to
  satisfy.
- The numbers do the work: 15 versus 16. The security mechanism
  itself caused the expiry it was guarding against, and the
  punchline lands on the final words, "our 2FA code".

Deterministic, no network, no input files, no dependencies.
"""

import os
from pathlib import Path

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))

ENTRY = (
    "Your session expired after 15 idle minutes. Please log in "
    "again — you were idle waiting 16 minutes for our 2FA code."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert "\n" not in ENTRY
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
