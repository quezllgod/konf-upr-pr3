"""Интеграционные проверки памяти и двоичного цикла."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

from src.assembler import parse_source
from src.binary import encode
from src.machine import Machine
from tests.test_assembler import EXAMPLES


def run_example(name):
    """Ассемблировать и исполнить пример."""
    program = parse_source(EXAMPLES / f'{name}.asm')
    machine = Machine(b''.join(map(encode, program)))
    machine.run()
    return machine


class MachineTests(unittest.TestCase):
    def test_copy_and_xml(self):
        machine = run_example('copy')
        with TemporaryDirectory() as directory:
            dump = Path(directory) / 'copy.xml'
            machine.dump(dump, 200, 202)
            cells = ElementTree.parse(dump).getroot().findall('cell')
        self.assertEqual([(cell.attrib['address'], cell.text)
                          for cell in cells],
                         [('200', '11'), ('201', '29'), ('202', '37')])

    def test_invalid_indirect_address(self):
        word = bytes.fromhex('11 04 0C 00 DE 00 00 00 00')
        machine = Machine(word)
        machine.memory[192] = 2097151
        with self.assertRaisesRegex(ValueError, 'адрес команды 0'):
            machine.run()

    def test_truncated_program(self):
        with self.assertRaises(ValueError):
            Machine(b'123')

    def test_program_and_data_are_separate(self):
        program = bytes.fromhex('A2 75 01 80 09 00 00 00 00')
        machine = Machine(program)
        self.assertEqual(machine.memory.get(0, 0), 0)
        machine.run()
        self.assertEqual(machine.memory[747], 152)
        self.assertEqual(machine.program, program)
