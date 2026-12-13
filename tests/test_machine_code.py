"""Контроль машинного кода по спецификации варианта 22."""

import unittest
from pathlib import Path

from src.uvm22.assembler import parse_program
from src.uvm22.machine_code import decode_program, encode_instruction

REFERENCE_SOURCE = Path(__file__).with_name("programs") / "spec.asm"
REFERENCE_CODE = [
    bytes.fromhex("23 2C 01 20 70 00 00 00"),
    bytes.fromhex("DD 2B 00 00 08 02 00 00"),
    bytes.fromhex("66 CF 01 00 10 1C 00 00"),
    bytes.fromhex("6D 00 01 00 70 06 00 00 62 01 00 00"),
]


class MachineCodeTest(unittest.TestCase):
    """Сравнить машинный код с байтами из задания."""

    def test_reference_bytes(self):
        instructions = parse_program(REFERENCE_SOURCE.read_text(encoding="utf-8"))
        self.assertEqual(list(map(encode_instruction, instructions)), REFERENCE_CODE)

    def test_decode_reference_bytes(self):
        instructions = parse_program(REFERENCE_SOURCE.read_text(encoding="utf-8"))
        self.assertEqual(list(decode_program(b"".join(REFERENCE_CODE))), instructions)

    def test_decode_invalid_commands(self):
        cases = [
            (b"\x00", "неизвестный код"),
            (REFERENCE_CODE[-1][:-1], "неполная команда"),
        ]
        for tail, message in cases:
            with self.subTest(tail=tail):
                code = REFERENCE_CODE[0] + tail
                with self.assertRaisesRegex(ValueError, f"смещение 8: {message}"):
                    list(decode_program(code))
