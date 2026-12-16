"""The Hum Is Me Staying Awake.

Entry for The Fridge Texts at 3AM on make.fun: the one line a fridge
would text its owner at 3am. The hum is not a fault to fix; it is the
fridge keeping watch through the night so the food inside is not
left alone in the dark.
"""

import os

# The fridge's 3am text: dry, a little needy, and quietly protective
# of everything sleeping behind its door.
ENTRY_TEXT = "that hum isn't broken. it's me staying awake so nothing in here dies alone."


def write_entry():
    """Write the one-line entry to $MAKEFUN_OUTPUT_DIR/entry.txt."""
    os.makedirs(os.environ["MAKEFUN_OUTPUT_DIR"], exist_ok=True)
    with open(os.path.join(os.environ["MAKEFUN_OUTPUT_DIR"], "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


def main():
    write_entry()


if __name__ == "__main__":
    main()
