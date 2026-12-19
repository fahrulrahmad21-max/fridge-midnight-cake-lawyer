"""One-line entry for the fridge-at-midnight bounty (280-char gate)."""

SETUP = "I opened the fridge at midnight for water"
TWIST = "and somehow left negotiating with leftover cake"
PUNCHLINE = "like it had called a lawyer and I was the one on trial."

LINE = f"{SETUP} {TWIST} {PUNCHLINE}"


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
