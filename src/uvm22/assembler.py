"""Разбор исходного текста ассемблера."""

from .isa import SPECS, Instruction


def parse_operand(token: str, width: int) -> int:
    """Прочитать десятичное или шестнадцатеричное поле нужной ширины."""
    token = token.strip()
    base = 16 if token.lower().startswith("0x") else 10
    try:
        value = int(token, base)
    except ValueError:
        raise ValueError(f"некорректное число {token!r}") from None

    limit = (1 << width) - 1
    if not 0 <= value <= limit:
        raise ValueError(f"значение {value} вне диапазона 0..{limit}")
    return value


def parse_instruction(line: str) -> Instruction:
    """Разобрать одну строку без комментария."""
    mnemonic, *arguments = line.split(maxsplit=1)
    spec = SPECS.get(mnemonic.lower())
    if spec is None:
        raise ValueError(f"неизвестная команда {mnemonic!r}")

    operands = arguments[0].split(",") if arguments else []
    if len(operands) != len(spec.widths):
        raise ValueError(f"для {mnemonic} нужно операндов: {len(spec.widths)}")
    values = tuple(
        parse_operand(token, width)
        for token, width in zip(operands, spec.widths)
    )
    return Instruction(spec, values)


def parse_program(source: str) -> list[Instruction]:
    """Преобразовать текст программы в список команд."""
    instructions = []
    for line_number, raw_line in enumerate(source.splitlines(), start=1):
        line = raw_line.partition(";")[0].strip()
        if not line:
            continue
        try:
            instructions.append(parse_instruction(line))
        except ValueError as error:
            raise ValueError(f"строка {line_number}: {error}") from None
    return instructions
