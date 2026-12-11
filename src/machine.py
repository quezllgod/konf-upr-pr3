"""Исполнение команд с раздельной памятью программы и данных."""

from xml.etree import ElementTree

from .binary import decode
from .isa import CONSTANT_BITS, INSTRUCTION_BYTES, MEMORY_SIZE, OpCode

INITIAL_VALUE = 0
SIGN_BIT = 1 << (CONSTANT_BITS - 1)
CONSTANT_MODULUS = 1 << CONSTANT_BITS


def checked_address(address):
    """Проверить адрес, полученный в том числе через указатель."""
    if type(address) is not int or address not in range(MEMORY_SIZE):
        raise ValueError(f'неверный адрес памяти: {address}')
    return address


class Machine:
    def __init__(self, binary):
        """Сохранить программу отдельно от разреженной памяти данных."""
        if len(binary) % INSTRUCTION_BYTES:
            raise ValueError('размер программы должен быть кратен 9 байтам')
        self.program = binary
        self.memory = {}

    def read(self, address):
        """Прочитать ячейку, по умолчанию равную нулю."""
        return self.memory.get(checked_address(address), INITIAL_VALUE)

    def write(self, address, value):
        """Записать число в память данных."""
        self.memory[checked_address(address)] = value

    def run(self):
        """Декодировать и выполнить машинные слова в порядке адресов."""
        offsets = range(0, len(self.program), INSTRUCTION_BYTES)
        for counter, offset in enumerate(offsets):
            try:
                word = self.program[offset:offset + INSTRUCTION_BYTES]
                self.execute(decode(word))
            except ValueError as error:
                raise ValueError(f'адрес команды {counter}: {error}') from error

    def execute(self, instruction):
        """Вызвать операцию, определённую кодом A."""
        handlers = {
            OpCode.CONSTANT: self.load_constant,
            OpCode.READ: self.read_indirect,
            OpCode.WRITE: self.write_indirect,
            OpCode.SHIFT: self.shift_right,
        }
        handler = handlers[instruction.opcode]
        handler(*instruction.operands)

    def load_constant(self, address, encoded):
        """Интерпретировать C как 16-битное знаковое значение."""
        value = encoded - CONSTANT_MODULUS if encoded & SIGN_BIT else encoded
        self.write(address, value)

    def read_indirect(self, offset, pointer, destination):
        """Скопировать ячейку по косвенному адресу с прибавлением смещения."""
        self.write(destination, self.read(self.read(pointer) + offset))

    def write_indirect(self, source, pointer, offset):
        """Записать значение по косвенному адресу со смещением."""
        self.write(self.read(pointer) + offset, self.read(source))

    def shift_right(self, count_address, pointer, value_address):
        """Выполнить арифметический сдвиг с сохранением знака."""
        count = self.read(count_address)
        if count < INITIAL_VALUE:
            raise ValueError(f'отрицательное количество бит сдвига: {count}')
        self.write(self.read(pointer), self.read(value_address) >> count)

    def dump(self, path, start, end):
        """Сохранить включительный диапазон ячеек в XML."""
        checked_address(start)
        checked_address(end)
        if start > end:
            raise ValueError('начало диапазона больше конца')
        root = ElementTree.Element('memory')
        for address in range(start, end + 1):
            cell = ElementTree.SubElement(root, 'cell', address=str(address))
            cell.text = str(self.read(address))
        ElementTree.indent(root, space='  ')
        ElementTree.ElementTree(root).write(path, encoding='utf-8',
                                           xml_declaration=True)
