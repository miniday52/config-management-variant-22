"""Преобразование команд между полями и машинным кодом."""

from .isa import OPCODE_BITS, Instruction

BYTE_ORDER = "little"


def encode_instruction(instruction: Instruction) -> bytes:
    """Упаковать поля от младших битов к старшим."""
    word = instruction.spec.opcode.value
    shift = OPCODE_BITS
    for operand, width in zip(instruction.operands, instruction.spec.widths):
        word |= operand << shift
        shift += width
    return word.to_bytes(instruction.spec.size, BYTE_ORDER)
