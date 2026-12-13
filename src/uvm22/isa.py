"""Форматы команд и промежуточное представление УВМ."""

from dataclasses import dataclass
from enum import IntEnum

OPCODE_BITS = 7
CONSTANT_BITS = 22
ADDRESS_BITS = 28
MAX_ADDRESS = (1 << ADDRESS_BITS) - 1
SHORT_COMMAND_BYTES = 8
LONG_COMMAND_BYTES = 12


class Opcode(IntEnum):
    """Коды операций из спецификации варианта 22."""

    LOAD = 35
    READ = 93
    WRITE = 102
    MIN = 109


@dataclass(frozen=True)
class CommandSpec:
    """Код операции, размер команды и ширина полей после кода."""

    opcode: Opcode
    size: int
    widths: tuple[int, ...]


TWO_ADDRESSES = (ADDRESS_BITS, ADDRESS_BITS)
SPECS = {
    "load": CommandSpec(
        Opcode.LOAD, SHORT_COMMAND_BYTES, (CONSTANT_BITS, ADDRESS_BITS)
    ),
    "read": CommandSpec(Opcode.READ, SHORT_COMMAND_BYTES, TWO_ADDRESSES),
    "write": CommandSpec(Opcode.WRITE, SHORT_COMMAND_BYTES, TWO_ADDRESSES),
    "min": CommandSpec(
        Opcode.MIN, LONG_COMMAND_BYTES, (*TWO_ADDRESSES, ADDRESS_BITS)
    ),
}


@dataclass(frozen=True)
class Instruction:
    """Одна команда в промежуточном представлении."""

    spec: CommandSpec
    operands: tuple[int, ...]

    def format_fields(self) -> str:
        """Вернуть поля команды в формате контрольного примера."""
        values = (self.spec.opcode.value, *self.operands)
        fields = ", ".join(
            f"{name}={value}" for name, value in zip("ABCD", values)
        )
        return f"({fields})"
