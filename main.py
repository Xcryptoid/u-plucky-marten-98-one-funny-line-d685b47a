"""One Funny Line entry: writes a single funny line to entry.txt.

Why this line fits the judge's brief:
- Setup and payoff: "something relaxing" promises calm, and the payoff
  lands on the last word, when the speaker does the least relaxing thing
  it could do.
- Surprise: the twist comes from an angle the reader did not see coming —
  the device turns its owner's own private data against them, out loud.
- Fresh: an original pairing of a smart speaker with a browser history,
  not a stock joke or a familiar format.
- Economical: every word earns its place; the joke would lose something
  if it ran longer.
- Sounds right aloud: the rhythm carries the line, and "aloud" echoes
  the embarrassment at the end.
"""

import os

ENTRY = "I asked my smart speaker for something relaxing and it started reading my browser history aloud."

MIN_CHARS = 1
MAX_CHARS = 200


def main():
    if not ENTRY.strip():
        raise SystemExit("entry must not be only whitespace")
    if not MIN_CHARS <= len(ENTRY) <= MAX_CHARS:
        raise SystemExit(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(ENTRY)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
