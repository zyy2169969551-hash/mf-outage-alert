"""Three-word outage alert, with the oath we broke before lunch."""

import os
import sys

HEADLINE = "Friday Deploy Again"
ASIDE = "(we swore an oath, framed it, and broke it before lunch)"
ALERT = f"{HEADLINE} {ASIDE}"
LIMIT = 140


def alert() -> str:
    if len(HEADLINE.split()) != 3:
        sys.exit("the alert itself is three words")
    if len(ALERT) > LIMIT:
        sys.exit(f"{len(ALERT)} chars, limit {LIMIT}")
    if "Friday" not in HEADLINE:
        sys.exit("it is always Friday")
    return ALERT


def main() -> None:
    folder = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(alert() + "\n")
    print(alert())


if __name__ == "__main__":
    main()
