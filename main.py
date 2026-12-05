"""One Emoji for the Market Today — make.fun entry.

Writes entry.txt: exactly one emoji and nothing else — no words, no other
characters, NO trailing newline. The pick is the roller coaster: Bitcoin's
round trip $59,642 -> $41,034 -> $43,355 in 45 hours (6 Dec 2026 ~01:55 WIB,
CoinGecko). Never reads /input. Deterministic: same bytes on every run.
"""

# Measured from entry.txt: exactly 1 emoji, 4 bytes, no trailing newline.
# Gate: exactly ONE emoji and nothing else.

import os

ENTRY = "🎢"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
