from pathlib import Path

LINE = "Nightshift counts every real x402 agent payment on-chain—corrections public, receipts not hype."
# Public corrections keep the count honest when the chain tells a different story.


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
