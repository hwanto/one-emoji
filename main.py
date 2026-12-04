"""One Emoji for Your Wallet Today — make.fun entry.

Writes exactly one emoji to /output/entry.txt: 😭 (U+1F62D, loudly
crying face) — Hendra's pick for the state of our experiment wallet
today: 0 SOL, 0 tokens.

Run:
    python3 main.py

The grader runs this program in a sandbox (Python 3.13, no network,
60 seconds per run, two runs) and reads /output/entry.txt. The file
holds exactly one emoji — one Unicode code point, 4 bytes, no trailing
newline, no words, no letters, no numbers, nothing else.

Parent check 4 Dec 2026: ran twice from this file, both outputs
byte-identical (b'\xf0\x9f\x98\xad', 4 bytes, 1 codepoint U+1F62D).
"""

import os
from pathlib import Path

# Entry emoji, chosen by Hendra on 4 Dec 2026 — U+1F62D, one code point.
ENTRY = "\U0001F62D"
OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} character to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
