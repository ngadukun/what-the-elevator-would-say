"""One-line entry: What the Elevator Would Say."""

LINE = "Going up. Please hold the handrail, your regrets, and that third-floor burrito."

MAX_CHARS = 120


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise SystemExit(f"line is {len(LINE)} chars, cap is {MAX_CHARS}")
    print(LINE)


if __name__ == "__main__":
    main()
