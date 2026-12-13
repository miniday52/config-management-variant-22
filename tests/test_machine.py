"""Проверки интерпретатора и JSON-дампа."""

import io
import json
import unittest
from pathlib import Path

from src.uvm22.assembler import parse_program
from src.uvm22.isa import MAX_ADDRESS
from src.uvm22.machine import run_program, write_dump
from src.uvm22.machine_code import encode_instruction

PROGRAMS = Path(__file__).with_name("programs")


def run_source(source: str) -> dict[int, int]:
    """Собрать и исполнить программу для теста."""
    instructions = parse_program(source)
    return run_program(b"".join(map(encode_instruction, instructions)))


class MachineTest(unittest.TestCase):
    """Проверить действия команд над памятью данных."""

    def test_copy_array_and_dump(self):
        memory = run_source((PROGRAMS / "copy.asm").read_text(encoding="utf-8"))
        self.assertEqual(
            [memory[address] for address in range(10, 14)], [6, 17, 0, 43]
        )
        output = io.StringIO()
        write_dump(memory, output, 19, 24)
        self.assertEqual(
            json.loads(output.getvalue()),
            {"19": 0, "20": 6, "21": 17, "22": 0, "23": 43, "24": 0},
        )

    def test_maximum_address_and_unwritten_memory(self):
        memory = run_source(f"load 4194303, {MAX_ADDRESS}\nread 50, 20")
        output = io.StringIO()
        write_dump(memory, output, MAX_ADDRESS, MAX_ADDRESS)
        self.assertEqual(
            json.loads(output.getvalue()), {str(MAX_ADDRESS): 4194303}
        )
        self.assertEqual(memory[20], 0)

    def test_min_stores_the_smaller_or_equal_operand(self):
        source = (PROGRAMS / "min.asm").read_text(encoding="utf-8")
        memory = run_source(source)
        self.assertEqual(
            [memory[address] for address in range(10, 13)], [4, 4, 17]
        )
