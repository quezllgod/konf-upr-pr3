"""Проверка направления, порядка операндов и расширения знака."""

import unittest

from tests.test_machine import run_example


class ShiftTests(unittest.TestCase):
    def test_signed_shift_and_indirect_store(self):
        machine = run_example('shift')
        self.assertEqual(machine.memory[120], -17)
        self.assertEqual(machine.memory[200], -5)
        self.assertEqual(machine.memory[121], 2)
