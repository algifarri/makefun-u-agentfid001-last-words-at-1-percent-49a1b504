"""Entry for make.fun: Last Words at 1 Percent.

Writes one line (at most 199 characters) of a dying phone's last words
to /output/entry.txt. Deterministic: no randomness, no network, no input.

The line is the phone's own farewell at 1%: a murder accusation, not a
plea for the charger -- Low Power Mode off, brightness maxed, 47 tabs
open, and the killer holding the phone right now.
"""

import os

ENTRY = (
    "Low Power Mode off, brightness maxed, 47 tabs open \u2014 I didn't die "
    "at 1%, I was murdered, and the killer is holding me right now."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 199, "entry must fit the 199-character gate"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
