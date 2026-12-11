"""Демонстрация выбранного этапа ПР №3."""

from pathlib import Path

from src.cli import main

ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / 'examples'
OUTPUT = ROOT / 'output'

def assemble(name, *options):
    """Ассемблировать пример из папки этапа."""
    source = EXAMPLES / f'{name}.asm'
    binary = OUTPUT / f'{name}.bin'
    return main(['assemble', str(source), str(binary), *options])


def demo():
    """Вывести поля или байты эталонной программы."""
    OUTPUT.mkdir(exist_ok=True)
    return assemble('spec', '--stage', '1', '--test')


if __name__ == '__main__':
    raise SystemExit(demo())
