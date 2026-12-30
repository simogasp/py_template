"""Command line interface."""

import argparse
from collections.abc import Sequence

from .core import greet


def main(argv: Sequence[str] | None = None) -> int:
    """Run the command line interface.

    Args:
        argv: Command line arguments, defaults to `sys.argv[1:]`.

    Returns:
        The exit code.
    """
    parser = argparse.ArgumentParser(description="Print a greeting.")
    parser.add_argument("name", nargs="?", default="World", help="who to greet")
    args = parser.parse_args(argv)

    try:
        message = greet(args.name)
    except ValueError as error:
        parser.error(str(error))

    print(message)
    return 0
