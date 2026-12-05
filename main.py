"""Write one original poem about the last message never sent.

The poem is a literal string in this file. The program writes it, and
only it, to /output/entry.txt using plain open/write and chmod 0644.
Standard library only, no network, no other files read or written.
"""

import os

POEM = """Gran,
your recipe card is in my kitchen drawer,
flour on the corner where your thumb used to be.
I meant to call you the week you died
and tell you the bread finally rose.
I typed it instead: It rose, Gran. It rose.
Three words, and I couldn't press send,
because send would mean telling a phone
what the grave already knows.
So I bake it every Sunday now,
and when the kitchen fills with that smell,
I say it out loud to the steam:
it rose, Gran. It rose."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(POEM)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
