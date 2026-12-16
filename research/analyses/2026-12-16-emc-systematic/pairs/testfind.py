import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "search"))
from blind import items


def candidate(text):
    return all(
        re.search(q, text, re.IGNORECASE)
        for q in ["median", "%|percent", r"surviv|\b[A-Z]{0,3}(?:FS|OS|SS)\b"]
    )


if __name__ == "__main__":
    for n, (p, t, a) in enumerate(items(Path(sys.argv[1])), 1):
        if candidate(t + " " + a):
            print(n, p, t, "|", a)
