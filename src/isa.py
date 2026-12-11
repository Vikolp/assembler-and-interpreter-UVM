"""Набор команд УВМ и разрядность полей варианта 12."""

from dataclasses import dataclass
from enum import Enum


OPCODE_BITS = 5


class Op(Enum):
    """Коды команд, размеры и ширины полей B и C."""

    PUSH = (27, 4, (22,))
    LOAD = (11, 3, (15,))
    STORE = (31, 3, (15,))
    LT = (24, 6, (19, 19))

    @property
    def code(self):
        return self.value[0]

    @property
    def size(self):
        return self.value[1]

    @property
    def widths(self):
        return self.value[2]


@dataclass(frozen=True)
class Instruction:
    """Команда с целочисленными полями B и C."""

    op: Op
    operands: tuple[int, ...]

    def __post_init__(self):
        if len(self.operands) != len(self.op.widths):
            raise ValueError("Неверное количество полей команды.")
        for name, value, width in zip("BC", self.operands, self.op.widths):
            if not 0 <= value < 1 << width:
                maximum = (1 << width) - 1
                raise ValueError(f"Поле {name} вне диапазона 0..{maximum}.")

    def fields(self):
        """Возвращает поля в порядке, принятом в спецификации."""
        values = (self.op.code, *self.operands)
        fields = zip("ABC", values)
        return ", ".join(f"{name}={value}" for name, value in fields)
