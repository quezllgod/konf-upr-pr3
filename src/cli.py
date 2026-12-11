"""Команды ассемблера и интерпретатора."""

import argparse
import sys
from pathlib import Path

from .assembler import parse_source
from .binary import encode, hex_bytes

FIELDS_STAGE, BINARY_STAGE = 1, 2
SUCCESS, ERROR_STATUS = 0, 2


def build_parser():
    """Описать параметры команд."""
    parser = argparse.ArgumentParser(description='УВМ, вариант 14')
    commands = parser.add_subparsers(dest='command', required=True)
    assembler = commands.add_parser('assemble', help='ассемблировать')
    assembler.add_argument('source', type=Path, help='исходная программа .asm')
    assembler.add_argument('output', type=Path, help='выходное машинное слово')
    assembler.add_argument('--test', action='store_true', help='тестовый вывод')
    assembler.add_argument('--stage', type=int,
                           choices=(FIELDS_STAGE, BINARY_STAGE),
                           default=BINARY_STAGE)
    return parser


def assemble(args):
    """Перевести исходник в поля или записать машинный код."""
    instructions = parse_source(args.source)
    print(f'Команд: {len(instructions)}')
    if args.stage == FIELDS_STAGE:
        if args.test:
            print('\n'.join(item.fields() for item in instructions))
        return
    commands = [encode(item) for item in instructions]
    data = b''.join(commands)
    args.output.write_bytes(data)
    print(f'Размер двоичного файла: {len(data)} байт')
    if args.test:
        print('\n'.join(map(hex_bytes, commands)))


def main(arguments=None):
    """Запустить CLI и вывести понятную ошибку вместо трассировки."""
    args = build_parser().parse_args(arguments)
    try:
        assemble(args)
    except (OSError, ValueError) as error:
        print(f'Ошибка: {error}', file=sys.stderr)
        return ERROR_STATUS
    return SUCCESS
