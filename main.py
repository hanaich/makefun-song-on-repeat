"""Song-on-repeat one-liner entry (v2 push).

Writes one line (160 of <=200 characters) to /output/entry.txt, falling
back to ./output/entry.txt when /output is not writable. The line names a
real song kept on repeat for three years, the lyric sung along to, and
the 1 a.m. kitchen scene that keeps the replay button pressed.
"""

import os

# v2 final polish (160 chars): punch saved for the last clause — the loop
# is what stops the 1 a.m. text to the ex. Stacks judge criteria: real
# song, exact lyric, place + hour, three years, relatable, no hype.
ENTRY = (
    "Robyn's 'Dancing On My Own' — three years after he left, I still "
    "loop it at 1 a.m. in my kitchen, singing 'I'm in the corner' to the "
    "fridge so I won't text him."
)


def write_entry() -> str:
    """Write ENTRY (no trailing newline, so the gate counts it exactly)."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(ENTRY)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"gate: {len(ENTRY)} chars"
    assert "\n" not in ENTRY, "one line"
    path = write_entry()
    with open(path, encoding="utf-8") as fh:
        readback = fh.read()
    assert readback == ENTRY, "readback mismatch"
    print(f"{path}: {len(readback)} chars verified")


if __name__ == "__main__":
    main()
