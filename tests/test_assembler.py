"""Проверки разбора команд и эталонных полей из задания."""

import unittest
from pathlib import Path

from src.uvm22.assembler import parse_program

PROGRAMS = Path(__file__).with_name("programs")


class AssemblerTest(unittest.TestCase):
    """Проверить синтаксис ассемблера."""

    def test_reference_fields(self):
        source = (PROGRAMS / "spec.asm").read_text(encoding="utf-8")
        instructions = parse_program(source)
        self.assertEqual(
            [instruction.format_fields() for instruction in instructions],
            [
                "(A=35, B=600, C=897)",
                "(A=93, B=87, C=65)",
                "(A=102, B=926, C=898)",
                "(A=109, B=512, C=206, D=708)",
            ],
        )

    def test_comments_hex_and_uppercase(self):
        source = "; пропуск\n\n LOAD\t0X2a , 004 ; в ячейку 4\n"
        instruction, = parse_program(source)
        self.assertEqual(instruction.operands, (42, 4))

    def test_invalid_operands_report_source_line(self):
        cases = {
            "jump 1": "неизвестная команда",
            "load 1": "нужно операндов",
            "load 1,": "некорректное число",
            "load -1, 0": "вне диапазона",
            "load 4194304, 0": "вне диапазона",
            "min 0, 0, 268435456": "вне диапазона",
        }
        for source, message in cases.items():
            with self.subTest(source=source):
                pattern = f"строка 2: .*{message}"
                with self.assertRaisesRegex(ValueError, pattern):
                    parse_program(f"; ошибка в следующей строке\n{source}")
