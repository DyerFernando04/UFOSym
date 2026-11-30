"""Command-line interface for UFOSym."""

import argparse

from . import __version__


def main(argv: list[str] | None = None) -> int:

    parser = argparse.ArgumentParser(
        prog="ufosym",
        description=(
            "Reconstruct Abelian rephasing symmetries "
            "of UFO models."
        ),
    )

    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    parser.parse_args(argv)
    parser.print_help()

    return 0
