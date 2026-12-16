"""A first Python script: greet, count words and print a small table."""

from collections import Counter


def word_counts(text: str) -> Counter[str]:
    """Count how often each word appears, ignoring case and punctuation."""
    words = (word.strip(".,!?").lower() for word in text.split())
    return Counter(word for word in words if word)


def main() -> None:
    print("Hello from Python on Cove!")
    text = "The cove is calm. The water is clear, and the code is calm too."
    for word, count in word_counts(text).most_common(5):
        print(f"{word:>6} {'#' * count}")


if __name__ == "__main__":
    main()

# Tip: pass a name as the first argument, e.g. `python3 hello.py Cove`
import sys
if len(sys.argv) > 1:
    print(f"Hello, {sys.argv[1]}!")
