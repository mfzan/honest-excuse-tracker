"""Emit a single deadline excuse to /output/entry.txt.

The confession is deliberately small and workplace-specific: the
speaker did not lose the week to some disaster, they spent part of
it making a progress tracker look reassuring -- then fell for their
own status update. That last turn is the joke, so the line stops
right after it instead of explaining or apologising further.
"""

import os

# Second pass, tightened: "bumped" admits the fudge outright, and
# ending flat on "I believed my own update" lands harder than
# trailing off with "had started believing".
EXCUSE = (
    "Sorry I missed it — Tuesday I bumped the tracker to 90% so "
    "it'd look under control, and by Friday I believed my own update."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    os.chmod("/output", 0o755)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
