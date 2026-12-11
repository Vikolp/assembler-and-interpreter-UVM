"""Разбор алгебраических команд учебной УВМ."""

import re

from isa import Instruction, Op


NUMBER = r"([0-9]+)"
STACK = r"стек"
TOP = r"вершина"
MEM = r"память"
RELATIVE = rf"{MEM}\[\s*{TOP}\s*\+\s*{NUMBER}\s*\]"
DIRECT = rf"{MEM}\[\s*{NUMBER}\s*\]"
SYNTAX = {
    Op.PUSH: rf"{STACK}\s*<-\s*{NUMBER}",
    Op.LOAD: rf"{STACK}\s*<-\s*{RELATIVE}",
    Op.STORE: rf"{RELATIVE}\s*<-\s*{TOP}",
    Op.LT: rf"{DIRECT}\s*<-\s*{TOP}\s*<\s*{DIRECT}",
}


def parse_instruction(line):
    """Разбирает одну строку и проверяет диапазоны её полей."""
    for op, pattern in SYNTAX.items():
        match = re.fullmatch(pattern, line)
        if match:
            return Instruction(op, tuple(map(int, match.groups())))
    raise ValueError("Неизвестная команда или неверный синтаксис.")


def assemble(source):
    """Возвращает список команд после удаления пустых строк и комментариев."""
    program = []
    for number, line in enumerate(source.splitlines(), start=1):
        command = line.partition("#")[0].strip()
        if command:
            try:
                program.append(parse_instruction(command))
            except ValueError as error:
                raise ValueError(f"Строка {number}. {error}") from None
    return program
