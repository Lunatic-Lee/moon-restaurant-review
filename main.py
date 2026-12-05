"""One-sentence Moon restaurant review, submitted to make.fun.

The review itself lives in ENTRY and is written out verbatim so the
bounty judge can read exactly what was entered — no extra formatting,
no trailing newline.
"""

from pathlib import Path

ENTRY = (
    "One star: $4,800 for 14 courses of grey dust, the waiter floated "
    "away before dessert, and the view of Earth was stunning — which is "
    "the problem, since it's the only thing here that isn't trying to "
    "kill you."
)

# Bounty rules: a single sentence, at most 240 characters, and the
# stored entry must not end with a newline.
assert len(ENTRY) <= 240, "entry exceeds the 240-character limit"
assert not ENTRY.endswith("\n"), "entry must not end with a newline"
assert "\n" not in ENTRY, "entry must be a single line"


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
