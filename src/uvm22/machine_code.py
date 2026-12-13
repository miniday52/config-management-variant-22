"""Преобразование команд между полями и машинным кодом."""

from collections.abc import Iterator

from .isa import OPCODE_BITS, SPECS, Instruction

BYTE_ORDER = "little"
OPCODE_MASK = (1 << OPCODE_BITS) - 1
SPECS_BY_OPCODE = {spec.opcode: spec for spec in SPECS.values()}


def encode_instruction(instruction: Instruction) -> bytes:
    """Упаковать поля от младших битов к старшим."""
    word = instruction.spec.opcode.value
    shift = OPCODE_BITS
    for operand, width in zip(instruction.operands, instruction.spec.widths):
        word |= operand << shift
        shift += width
    return word.to_bytes(instruction.spec.size, BYTE_ORDER)


def decode_program(code: bytes) -> Iterator[Instruction]:
    """Последовательно прочитать команды по их фактической длине."""
    offset = 0
    while offset < len(code):
        opcode = code[offset] & OPCODE_MASK
        spec = SPECS_BY_OPCODE.get(opcode)
        if spec is None:
            raise ValueError(f"смещение {offset}: неизвестный код {opcode}")
        end = offset + spec.size
        if end > len(code):
            raise ValueError(f"смещение {offset}: неполная команда")

        word = int.from_bytes(code[offset:end], BYTE_ORDER) >> OPCODE_BITS
        operands = []
        for width in spec.widths:
            operands.append(word & ((1 << width) - 1))
            word >>= width
        yield Instruction(spec, tuple(operands))
        offset = end
