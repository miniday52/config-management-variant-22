"""Командная строка УВМ."""

import argparse
from pathlib import Path

from .assembler import parse_program
from .machine_code import encode_instruction


def assemble(args: argparse.Namespace) -> None:
    """Собрать исходный файл и при необходимости вывести машинный код."""
    instructions = parse_program(args.source.read_text(encoding="utf-8-sig"))
    commands = [encode_instruction(instruction) for instruction in instructions]
    size = args.output.write_bytes(b"".join(commands))
    print(f"Размер: {size} байт")
    if args.test:
        for command in commands:
            print(", ".join(f"0x{byte:02X}" for byte in command))


def main() -> None:
    """Прочитать аргументы и выполнить команду."""
    parser = argparse.ArgumentParser(description="УВМ, вариант 22")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="собрать двоичный файл")
    assembler.add_argument("source", metavar="SOURCE", type=Path)
    assembler.add_argument("output", metavar="OUTPUT", type=Path)
    assembler.add_argument("--test", action="store_true", help="вывести байты")
    args = parser.parse_args()

    try:
        assemble(args)
    except (OSError, ValueError) as error:
        parser.exit(1, f"Ошибка: {error}\n")


if __name__ == "__main__":
    main()
