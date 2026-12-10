"""Check a text for a forbidden letter.

    python check.py story.md        # default letter: e
    python check.py story.md a
"""
import re
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("story.md"))
letter = (sys.argv[2] if len(sys.argv) > 2 else "e").lower()
text = path.read_text(encoding="utf-8")

bad = [(n, w) for n, line in enumerate(text.splitlines(), 1)
       for w in re.findall(r"[A-Za-z'\-]+", line) if letter in w.lower()]
words = len(re.findall(r"[A-Za-z'\-]+", text))
if bad:
    print(f"{len(bad)} word(s) with '{letter}':")
    for n, w in bad:
        print(f"  line {n}: {w}")
    sys.exit(1)
print(f"Clean: {words} words, no '{letter}'.")
