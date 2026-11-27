"""Tiny CLI for local stacking tests."""

import argparse
import sys

from .combine import is_multi_crazy, parse_letters, stack_briefs


def main() -> None:
    p = argparse.ArgumentParser(description="CrazyMesh local stacker")
    p.add_argument("--word", required=True, help="Multi-letter crazy word (AA, CRAZY, …)")
    p.add_argument("--briefs", nargs="*", help="Paths to single-letter brief text files")
    args = p.parse_args()

    if not is_multi_crazy(args.word):
        print("Not a multi-crazy word (need 2–28 letters)", file=sys.stderr)
        sys.exit(1)

    texts = []
    for path in args.briefs or []:
        with open(path, encoding="utf-8") as f:
            texts.append(f.read())

    print(stack_briefs(texts, args.word))
    print(f"\n# letters: {parse_letters(args.word)}", file=sys.stderr)


if __name__ == "__main__":
    main()
