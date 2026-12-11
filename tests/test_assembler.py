"""Проверки алгебраического синтаксиса варианта 14."""

import unittest
from pathlib import Path

from src.assembler import parse_source, parse_line

EXAMPLES = Path(__file__).resolve().parents[1] / 'examples'


class AssemblerTests(unittest.TestCase):
    def test_reference_fields(self):
        actual = [instruction.fields()
                  for instruction in parse_source(EXAMPLES / 'spec.asm')]
        self.assertEqual(actual, [
            'A=34, B=747, C=152', 'A=17, B=8, C=192, D=111',
            'A=75, B=458, C=19, D=4', 'A=79, B=1010, C=32, D=264',
        ])

    def test_spaces_and_signed_literal(self):
        command = parse_line(' m [ 2 ] = -32768 ', 1)
        self.assertEqual(command.fields(), 'A=34, B=2, C=32768')

    def test_invalid_operands(self):
        cases = ['m[2097152] = 0', 'm[0] = 32768', 'm[0] = -32769',
                 'm[1] = m[m[0] + 32]', 'm[m[0] + 32] = m[1]',
                 'm[1] = m[2]', 'unknown']
        for line in cases:
            with self.subTest(line=line), self.assertRaisesRegex(
                    ValueError, 'строка 7'):
                parse_line(line, 7)
