import argparse
from pathlib import Path
import os
import csv
import sys


def parse_args(sys_args) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog="dictionary-generator",
        description="Generate a Grammalecte usable JSON dictionary from TSV file.",
    )
    parser.add_argument("input", type=Path, help="Path to the TSV file.")
    parser.add_argument(
        "output",
        type=Path,
        nargs="?",
        default=Path("./custom_dict.json"),
        help='Path to the custom JSON file created Default is "./custom_dict.json" ',
    )

    parser.add_argument(
        "--grammalecte-dir",
        "-gd",
        type=Path,
        default=Path(Path(os.getenv("GRAMMALECTE_DIR", ""))),
        help="Path to Grammalecte. Default uses $GRAMMALECTE_DIR",
    )

    args = parser.parse_args(sys_args)
    if args.grammalecte_dir == Path(""):
        parser.error(
            "The environnement variable $GRAMMALECTE_DIR is not defined and you did not specify --grammalecte-dir"
        )

    return args


def main() -> int:
    args = parse_args(sys.argv[1:])

    sys.path.append(str(args.grammalecte_dir))
    from grammalecte.graphspell.dawg import DAWG  # ty: ignore

    with open(args.input) as csvfile:
        reader = csv.reader(csvfile, delimiter="\t")

        entries = [row for row in reader]

    dictionary = DAWG(entries, "S", "fr", "Français", "custom", "Custom dictionary")

    dictionary.writeAsJSObject(str(args.output))
    return 0
