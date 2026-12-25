"""One-line review of my own life in 2026, 200 characters —
make.fun entry.

Review form first: two stars, then the year's real ledger — 108
contests entered, $0 won. The turn is the smallest witness in the
house, Caicai the 1.75 kg Maltese, still sitting by the chair
waiting for prize money that has never once arrived. The laugh is
at my expense; nothing after the last word explains it.
"""
import os


def get_line():
    # Revision: the stars and the ledger open the review in clause
    # one — verdict first, numbers as the joke, no setup wasted.
    opening = "★★☆☆☆ — 108 contests entered, $0 won,"
    # Second revision: Caicai's weight and breed make the witness
    # concrete and tiny against the size of the losing streak.
    ending = (
        "and Caicai, a 1.75 kg Maltese, still sits by my chair "
        "waiting for the prize money."
    )
    return f"{opening} {ending}"


def main():
    line = get_line()
    assert 1 <= len(line) <= 200, len(line)
    assert "\n" not in line
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
