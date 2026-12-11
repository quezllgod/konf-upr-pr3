"""Точка входа для python -m src и run.sh."""

import sys
from pathlib import Path


def main():
    """Загрузить CLI также при прямом запуске файла."""
    if not __package__:
        sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from src.cli import main as cli_main

    return cli_main()


if __name__ == '__main__':
    raise SystemExit(main())
