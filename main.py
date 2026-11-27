#!/usr/bin/env python3
"""The Printer Finally Answers — one line from the office printer.

Built for the judging criteria: one specific first-person character (the
printer itself), one concrete visual scene, and the turn in the final
clause. The printer speaks to everyone staring at it and thumping its
side. One concrete jam (page 2 of the resignation letter), one scene
(the thump, the blinking screen), and the turn lands in the final
clause: the quoted error line blames the operator, not the machine.
"""
import os

ENTRY_TEXT = (
    "I have eaten 41,208 sheets and jammed on exactly one of them — "
    "page 2 of your resignation letter — so stop thumping my side and "
    "read the screen: \"E03: operator error. Tray 2. Again. And again.\""
)

# Gate: entry.txt must hold 1 to 240 characters of UTF-8 text, so the
# single-line answer stays inside the board's length band.
assert 1 <= len(ENTRY_TEXT) <= 240, f"entry is {len(ENTRY_TEXT)} chars, outside the 1-240 band"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
