"""Командная строка УВМ."""

import argparse
from pathlib import Path

from .assembler import parse_program


def main() -> None:
    """Прочитать аргументы и выполнить команду."""
    parser = argparse.ArgumentParser(description="УВМ, вариант 22")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="разобрать программу")
    assembler.add_argument("source", metavar="SOURCE", type=Path)
    assembler.add_argument("output", metavar="OUTPUT", type=Path)
    assembler.add_argument("--test", action="store_true", help="вывести поля")
    args = parser.parse_args()

    try:
        instructions = parse_program(args.source.read_text(encoding="utf-8-sig"))
        if args.test:
            for instruction in instructions:
                print(instruction.format_fields())
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
