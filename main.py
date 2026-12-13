"""Your fridge light saw everything at 3 a.m.: pick the best witness line."""

import os

# Scoring notes (wit / voice / twist, each out of 5):
# 0: wit 3, voice 4, twist 2 - cheese raid, cute but predictable.
# 1: wit 4, voice 4, twist 3 - midnight cake, decent alibi joke.
# 2: wit 3, voice 3, twist 3 - diet promise, voice is generic.
# 3: wit 5, voice 5, twist 5 - winner: rendang theft, a cat blamed at breakfast, and the lie rehearsed in advance.
# 4: wit 4, voice 3, twist 4 - leftovers label, twist arrives late.
CANDIDATES = [
    "I saw you eat cheese straight from the block at 3 a.m. and whisper that calories sleep at night.",
    "I saw you take one bite of cake, then another, then call the whole slice a rounding error.",
    "I saw you promise the salad tomorrow while finishing the fried chicken tonight, barefoot and unrepentant.",
    "I saw you eat your sister's last rendang at 3 a.m. claiming it would expire, blame the cat at breakfast, but I also saw you rehearse that lie.",
    "I saw you read 'do not eat' on the leftovers, nod respectfully, and eat them standing in my light.",
]

BEST_INDEX = 3


def main():
    line = CANDIDATES[BEST_INDEX]
    assert "\n" not in line
    assert len(line) <= 160
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(line)
    except OSError:
        pass
    print(line)


if __name__ == "__main__":
    main()
