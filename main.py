#!/usr/bin/env python3
"""Make.fun text contest entry: the keys' excuse for locking themselves inside.

This entry puts the keys in first-person plural ("we") speaking defensively to
their stranded owner on the other side of the door. Rather than pretending the
lockout was an accident, the keys own the choice and justify it with petty,
relatable domestic comfort.

Generic entries usually rely on worn-out jokes like "I slipped out of your
pocket" or "we needed a vacation," which feel abstract and interchangeable.
Anchoring the punchline in hyper-specific everyday clutter—an entryway bowl,
a dead AA battery, and pocket misery—creates an immediate mental image and
lands the comedic contrast cleanly inside a single tight sentence.
"""

import os
from pathlib import Path

# Revision: tightened the opener ("Look," + "click shut") for sharper door-side
# timing and replaced vague "needed a break / better company" with a concrete
# everyday punchline ("that uncapped lip balm in your coat pocket").
TEXT = (
    "Look, we stayed in the entryway bowl and let the door click shut because "
    "we finally got cozy beside a dead AA battery, far from that uncapped lip "
    "balm in your coat pocket."
)


def check(text: str = TEXT) -> None:
    """Validate contest constraints for the entry text."""
    assert 0 < len(text) <= 200, f"Expected 1..200 chars, got {len(text)}"
    assert "entryway bowl" in text.lower(), "Expected keyword 'entryway bowl' in text"
    assert "we " in text.lower(), "Expected first-person voice from the keys"
    assert text.count(".") == 1 and text.endswith("."), "Expected exactly one sentence"


def main() -> None:
    """Validate TEXT and write it to entry.txt in the configured output directory."""
    check(TEXT)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
