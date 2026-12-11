"""Интерфейс командной строки УВМ."""

import argparse
import sys
from pathlib import Path

from assembler import assemble


def assemble_file(args):
    """Читает программу и показывает поля промежуточного представления."""
    program = assemble(args.input.read_text(encoding="utf-8"))
    if args.test:
        for instruction in program:
            print(instruction.fields())


def main():
    """Разбирает параметры и запускает выбранную команду."""
    parser = argparse.ArgumentParser(description="Инструменты УВМ, вариант 12")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="собрать программу")
    assembler.add_argument("-i", "--input", type=Path, required=True)
    assembler.add_argument("-o", "--output", type=Path, required=True)
    assembler.add_argument("--test", action="store_true", help="показать поля")
    assembler.set_defaults(handler=assemble_file)
    args = parser.parse_args()
    try:
        args.handler(args)
    except (OSError, ValueError) as error:
        print(f"Ошибка. {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
