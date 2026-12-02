"""Sell sunscreen to a vampire: write the one-line entry."""

import os

ENTRY = (
    "Vampire, this sunscreen won't make you mortal, just punctual: "
    "SPF 100 for a front-row seat at your daughter's 10 a.m. recital, "
    "before she spends 80 years calling Dad allergic to mornings."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"{len(ENTRY)} chars -> {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
