"""Select practice questions from a small original question bank."""

from random import Random
import argparse


QUESTION_BANK = (
    "Why do two functions with the same name need different scopes?",
    "Sketch a velocity-time graph for an object that slows down uniformly.",
    "Write a question about a fictional shop using 'how many'.",
    "Draw two rectangles with the same perimeter but different areas.",
    "Explain which information a program would need to group books by genre.",
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--count", type=int, choices=range(1, len(QUESTION_BANK) + 1), default=3)
    parser.add_argument("--seed", type=int, help="Reuse a seed to reproduce the selection.")
    args = parser.parse_args()
    for number, question in enumerate(Random(args.seed).sample(QUESTION_BANK, args.count), 1):
        print(f"{number}. {question}")


if __name__ == "__main__":
    main()
