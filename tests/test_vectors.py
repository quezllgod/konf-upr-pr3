"""Проверка трёх векторов и записи результата на месте."""

import unittest

from tests.test_machine import run_example


class VectorTests(unittest.TestCase):
    def test_three_in_place_vectors(self):
        examples = {
            'vector-positive': ([1, 2, 3, 0, 2, 4, 8],
                                [45, 11, 4, 7, 25, 15, 1]),
            'vector-signed': ([2, 1, 3, 0, 4, 1, 16],
                              [-5, -2, -8, -5, -8, 3, -1]),
            'vector-boundary': ([0, 15, 16, 40, 4, 1, 7],
                                [0, 0, 0, -1, 1, -50, 1]),
        }
        for name, (shifts, output) in examples.items():
            with self.subTest(name=name):
                memory = run_example(name).memory
                self.assertEqual([memory[i] for i in range(100, 107)],
                                 shifts)
                self.assertEqual([memory[i] for i in range(200, 207)],
                                 output)
