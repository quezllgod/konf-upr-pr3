"""Форматы машинных слов варианта 14."""

from dataclasses import dataclass
from enum import IntEnum


class OpCode(IntEnum):
    CONSTANT = 34
    READ = 17
    WRITE = 75
    SHIFT = 79


OPCODE_BITS = 7
ADDRESS_BITS = 21
OFFSET_BITS = 5
CONSTANT_BITS = 16
INSTRUCTION_BYTES = 9
MEMORY_SIZE = 1 << ADDRESS_BITS
FIELD_WIDTHS = {
    OpCode.CONSTANT: (ADDRESS_BITS, CONSTANT_BITS),
    OpCode.READ: (OFFSET_BITS, ADDRESS_BITS, ADDRESS_BITS),
    OpCode.WRITE: (ADDRESS_BITS, ADDRESS_BITS, OFFSET_BITS),
    OpCode.SHIFT: (ADDRESS_BITS, ADDRESS_BITS, ADDRESS_BITS),
}


@dataclass(frozen=True)
class Instruction:
    opcode: OpCode
    operands: tuple[int, ...]

    def fields(self):
        """Вывести поля в порядке A, B, C, D."""
        fields = (self.opcode.value, *self.operands)
        return ', '.join(f'{name}={value}'
                         for name, value in zip('ABCD', fields))
