"""One Emoji for Your Wallet Today — entry program.

Writes exactly one emoji to /output/entry.txt: the melting face, the
wallet's mood today. The participation balance sits at nine cents, still
short of the claim threshold, and every bounty ground so far has melted
straight back into the next round — not broke, not rich, just slowly
melting. No words, no letters, no numbers: one emoji and nothing else.
"""

import os
import sys

EMOJI = "\U0001fae0"  # 🫠 melting face

# Codepoint blocks that hold pictographic emoji (stdlib-only check: no
# third-party emoji table). The melting face lives in 0x1FA70-0x1FAFF.
EMOJI_RANGES = (
    (0x1F000, 0x1FAFF),
    (0x2600, 0x27BF),
    (0x2B00, 0x2BFF),
    (0xFE00, 0xFE0F),
    (0x1F900, 0x1F9FF),
)


def validate(text: str) -> str:
    """Return the entry emoji, or raise if it is not exactly one emoji."""
    if len(text) != 1:
        raise ValueError(f"entry must be exactly one emoji, got {len(text)} chars")
    code = ord(text)
    if not any(lo <= code <= hi for lo, hi in EMOJI_RANGES):
        raise ValueError(f"entry U+{code:04X} is not inside a pictographic emoji block")
    return text


def main() -> int:
    try:
        text = validate(EMOJI)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
