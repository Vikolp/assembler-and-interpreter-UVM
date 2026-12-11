"""Интерфейс командной строки УВМ."""

import argparse
import sys
from pathlib import Path

from assembler import assemble
from codec import encode
from dump import address_range, write_dump
from machine import Machine


def assemble_file(args):
    """Собирает программу и записывает двоичный файл."""
    program = assemble(args.input.read_text(encoding="utf-8"))
    chunks = [encode(instruction) for instruction in program]
    binary = b"".join(chunks)
    args.output.write_bytes(binary)
    if args.test:
        for chunk in chunks:
            print(", ".join(f"0x{byte:02X}" for byte in chunk))
    if args.fields:
        for instruction in program:
            print(instruction.fields())
    print(f"Размер двоичного файла: {len(binary)} байт.")


def interpret_file(args):
    """Выполняет бинарную программу и сохраняет дамп данных."""
    start, end = address_range(args.range)
    machine = Machine()
    machine.execute(args.input.read_bytes())
    write_dump(machine, args.output, start, end)


def main():
    """Разбирает параметры и запускает выбранную команду."""
    parser = argparse.ArgumentParser(description="Инструменты УВМ, вариант 12")
    commands = parser.add_subparsers(dest="command", required=True)
    assembler = commands.add_parser("assemble", help="собрать программу")
    assembler.add_argument("-i", "--input", type=Path, required=True)
    assembler.add_argument("-o", "--output", type=Path, required=True)
    assembler.add_argument("--test", action="store_true", help="показать байты")
    assembler.add_argument(
        "--fields", action="store_true", help="показать поля"
    )
    assembler.set_defaults(handler=assemble_file)
    interpreter = commands.add_parser("run", help="выполнить байткод")
    interpreter.add_argument("-i", "--input", type=Path, required=True)
    interpreter.add_argument("-o", "--output", type=Path, required=True)
    interpreter.add_argument("--range", metavar="НАЧАЛО:КОНЕЦ", required=True)
    interpreter.set_defaults(handler=interpret_file)
    args = parser.parse_args()
    try:
        args.handler(args)
    except (OSError, ValueError) as error:
        print(f"Ошибка. {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
