from pathlib import Path

LINE = (
    "Refill your empty mug? It's 3 PM; you've picked me up 9 times, "
    "checked inside, and put me down disappointed. Now you know how I feel."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
