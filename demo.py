"""Демонстрация выбранного этапа ПР №3."""

from pathlib import Path

from src.cli import main

ROOT = Path(__file__).resolve().parent
EXAMPLES = ROOT / 'examples'
OUTPUT = ROOT / 'output'

SCENARIOS = (
    ('vector-positive', '200:206', 'Положительные числа'),
    ('vector-signed', '200:206', 'Отрицательные числа'),
    ('vector-boundary', '200:206', 'Нулевой и большой сдвиг'),
)


def assemble(name, *options):
    """Ассемблировать пример из папки этапа."""
    source = EXAMPLES / f'{name}.asm'
    binary = OUTPUT / f'{name}.bin'
    return main(['assemble', str(source), str(binary), *options])


def show_memory(name, bounds, title):
    """Выполнить пример и вывести сохранённый XML."""
    print(f'\n{title}', flush=True)
    status = assemble(name)
    if status:
        return status
    binary = OUTPUT / f'{name}.bin'
    dump = OUTPUT / f'{name}.xml'
    status = main(['run', str(binary), str(dump), '--range', bounds])
    if not status:
        print(dump.read_text(encoding='utf-8'), flush=True)
    return status


def demo():
    """Запустить программы для защиты."""
    OUTPUT.mkdir(exist_ok=True)
    for scenario in SCENARIOS:
        status = show_memory(*scenario)
        if status:
            return status
    return 0


if __name__ == '__main__':
    raise SystemExit(demo())
