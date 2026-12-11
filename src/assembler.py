"""Перевод алгебраических команд в поля машинного слова."""

import re

from .isa import CONSTANT_BITS, FIELD_WIDTHS, Instruction, OpCode

MEM = r'm\[([0-9]+)\]'
INDIRECT = r'm\[m\[([0-9]+)\]\+([0-9]+)\]'
PATTERNS = {
    OpCode.CONSTANT: rf'{MEM}=(-?[0-9]+)',
    OpCode.READ: rf'{MEM}={INDIRECT}',
    OpCode.WRITE: rf'{INDIRECT}={MEM}',
    OpCode.SHIFT: rf'm\[{MEM}\]={MEM}>>{MEM}',
}
FIELD_ORDER = {
    OpCode.CONSTANT: (0, 1),
    OpCode.READ: (2, 1, 0),
    OpCode.WRITE: (2, 0, 1),
    OpCode.SHIFT: (2, 0, 1),
}
CONSTANT_LIMIT = 1 << (CONSTANT_BITS - 1)
CONSTANT_MIN = -CONSTANT_LIMIT
MIN_UNSIGNED = 0


def parse_operands(opcode, groups):
    """Проверить диапазоны и упаковать знаковый литерал."""
    operands = []
    for index, bits in zip(FIELD_ORDER[opcode], FIELD_WIDTHS[opcode]):
        limit = 1 << bits
        signed = opcode == OpCode.CONSTANT and bits == CONSTANT_BITS
        minimum = CONSTANT_MIN if signed else MIN_UNSIGNED
        upper = CONSTANT_LIMIT if signed else limit
        value = parse_decimal(groups[index], minimum, upper)
        operands.append(value % limit)
    return tuple(operands)


def parse_decimal(text, minimum, limit):
    """Проверить десятичное значение до упаковки в поле."""
    digits = text.lstrip('-').lstrip('0') or '0'
    if len(digits) > len(str(limit)):
        raise ValueError(f'число вне диапазона {minimum}..{limit - 1}')
    value = int(digits) * (-1 if text.startswith('-') else 1)
    if not minimum <= value < limit:
        raise ValueError(f'число вне диапазона {minimum}..{limit - 1}')
    return value


def parse_line(text, line):
    """Распознать одну команду и указать строку при ошибке."""
    compact = re.sub(r'\s*(\[|\]|>>|=|\+)\s*', r'\1', text.strip())
    for opcode, pattern in PATTERNS.items():
        match = re.fullmatch(pattern, compact)
        if match:
            try:
                operands = parse_operands(opcode, match.groups())
                return Instruction(opcode, operands)
            except ValueError as error:
                raise ValueError(f'строка {line}: {error}') from error
    raise ValueError(f'строка {line}: неверная команда {text.strip()!r}')


def parse_source(path):
    """Прочитать UTF-8 исходник, пропуская пустые строки."""
    lines = path.read_text(encoding='utf-8-sig').splitlines()
    return [parse_line(text, line) for line, text in enumerate(lines, 1)
            if text.strip()]
