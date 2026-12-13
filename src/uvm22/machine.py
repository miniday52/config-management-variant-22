"""Исполнение машинного кода с отдельной памятью данных."""

from typing import TextIO

from .isa import Instruction, Opcode
from .machine_code import decode_program


def execute_instruction(
    instruction: Instruction, memory: dict[int, int]
) -> None:
    """Выполнить команду над памятью данных."""
    match instruction.spec.opcode:
        case Opcode.LOAD:
            value, destination = instruction.operands
            memory[destination] = value
        case Opcode.READ:
            source, destination = instruction.operands
            memory[destination] = memory.get(source, 0)
        case Opcode.WRITE:
            destination, source = instruction.operands
            memory[destination] = memory.get(source, 0)
        case Opcode.MIN:
            left, right, destination = instruction.operands
            memory[destination] = min(memory.get(left, 0), memory.get(right, 0))


def run_program(code: bytes) -> dict[int, int]:
    """Исполнить команды по порядку и вернуть изменённые ячейки памяти."""
    memory: dict[int, int] = {}
    for instruction in decode_program(code):
        execute_instruction(instruction, memory)
    return memory


def write_dump(
    memory: dict[int, int], output: TextIO, start: int, end: int
) -> None:
    """Записать в JSON значения всех адресов в диапазоне от start до end."""
    output.write("{\n")
    for address in range(start, end):
        output.write(f'  "{address}": {memory.get(address, 0)},\n')
    output.write(f'  "{end}": {memory.get(end, 0)}\n}}\n')
