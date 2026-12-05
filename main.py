"""Write one original poem about the last message never sent.

The poem is a literal string in this file. The program writes it, and
only it, to /output/entry.txt using plain open/write and chmod 0644.
Standard library only, no network, no other files read or written.
"""

import os

POEM = """Ana,
don't.
One word, typed the morning of your wedding,
while the church bells practised overhead.
I wrote the rest of it too — the reasons,
the years, the way you laugh when you're nervous —
then I read it back and it sounded
like a man trying to steal a happiness
he had already given away.
I deleted everything except the one word.
Don't. Don't. Don't.
It stayed in my drafts like a bell
nobody rings.
You married him at noon.
I sent nothing, and the bells,
for once, were right."""

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(POEM)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
