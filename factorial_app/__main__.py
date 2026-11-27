"""Command line interface: python -m factorial_app N [--sequence]."""

import argparse
import sys

from .factorial import factorial, factorial_sequence


def main(argv=None):
    parser = argparse.ArgumentParser(
        prog="factorial_app", description="Calculate the factorial of a number."
    )
    parser.add_argument("n", type=int, help="non-negative integer")
    parser.add_argument(
        "--sequence", action="store_true", help="print 0! .. n! instead of n! only"
    )
    args = parser.parse_args(argv)
    try:
        if args.sequence:
            for i, value in enumerate(factorial_sequence(args.n)):
                print(f"{i}! = {value}")
        else:
            print(f"{args.n}! = {factorial(args.n)}")
    except ValueError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
