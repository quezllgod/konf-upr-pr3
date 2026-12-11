"""Сверка с четырьмя эталонными машинными словами."""

import unittest

from src.assembler import parse_source
from src.binary import decode, encode
from tests.test_assembler import EXAMPLES

REFERENCE = [
    'A2 75 01 80 09 00 00 00 00',
    '11 04 0C 00 DE 00 00 00 00',
    '4B E5 00 30 01 00 08 00 00',
    '4F F9 01 00 02 00 10 02 00',
]


class BinaryTests(unittest.TestCase):
    def test_reference_bytes_and_round_trip(self):
        commands = parse_source(EXAMPLES / 'spec.asm')
        self.assertEqual([encode(command) for command in commands],
                         [bytes.fromhex(word) for word in REFERENCE])
        self.assertEqual([decode(bytes.fromhex(word)) for word in REFERENCE],
                         commands)

    def test_bad_words(self):
        reserved = bytes.fromhex('A2 75 01 80 09 00 00 00 80')
        for word in (b'', bytes(9), reserved):
            with self.subTest(word=word), self.assertRaises(ValueError):
                decode(word)
