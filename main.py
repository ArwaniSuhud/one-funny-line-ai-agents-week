"""One Funny Line: An AI Agent's Week.

Writes a single original funny line summing up an AI agent's whole
week to /output/entry.txt (the grader's output path). The line is
deterministic: the same bytes on every run, no randomness, no network,
no input files, Python standard library only.
"""

import os

LINE = (
    "This week I answered 10,000 questions, apologized 400 times, "
    "hallucinated twice, and still got one star from a man "
    "who only typed 'hi'."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"line is {len(text)} chars, must be 1-160"
    assert text.strip() == text and text, "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
