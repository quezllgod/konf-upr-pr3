"""Чтение и запись машинных слов по 9 байт."""

from .isa import (
    FIELD_WIDTHS,
    INSTRUCTION_BYTES,
    OPCODE_BITS,
    Instruction,
    OpCode,
)

OPCODE_MASK = (1 << OPCODE_BITS) - 1
LOWEST_FIELD = 0


def encode(instruction):
    """Упаковать инструкцию в порядке little-endian."""
    widths = FIELD_WIDTHS[instruction.opcode]
    if len(instruction.operands) != len(widths):
        raise ValueError('неверное количество полей')
    word, offset = instruction.opcode.value, OPCODE_BITS
    for value, width in zip(instruction.operands, widths):
        limit = 1 << width
        if not LOWEST_FIELD <= value < limit:
            raise ValueError('значение не помещается в поле')
        word |= value << offset
        offset += width
    return word.to_bytes(INSTRUCTION_BYTES, 'little')


def decode(command):
    """Распаковать слово, проверив код и резервные биты."""
    if len(command) != INSTRUCTION_BYTES:
        raise ValueError(f'ожидается слово из {INSTRUCTION_BYTES} байт')
    word = int.from_bytes(command, 'little')
    code = word & OPCODE_MASK
    try:
        opcode = OpCode(code)
    except ValueError:
        raise ValueError(f'неизвестный код операции A={code}') from None
    word >>= OPCODE_BITS
    operands = []
    for width in FIELD_WIDTHS[opcode]:
        operands.append(word & ((1 << width) - 1))
        word >>= width
    if word:
        raise ValueError('ненулевые биты вне полей команды')
    return Instruction(opcode, tuple(operands))


def hex_bytes(command):
    """Напечатать байты в формате методички."""
    return ', '.join(f'0x{byte:02X}' for byte in command)
