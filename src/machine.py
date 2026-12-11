"""Исполнение программы со стеком и разреженной памятью данных."""

from codec import decode
from isa import Op


class Machine:
    """Состояние отдельного запуска УВМ."""

    def __init__(self):
        self.stack = []
        self.memory = {}
        self.handlers = {
            Op.PUSH: self.push,
            Op.LOAD: self.load,
            Op.STORE: self.store,
        }

    def push(self, value):
        """Помещает значение на стек."""
        self.stack.append(value)

    def pop(self):
        """Снимает вершину стека или сообщает о пустом стеке."""
        if not self.stack:
            raise ValueError("Стек пуст.")
        return self.stack.pop()

    def read(self, address):
        """Читает ячейку, по умолчанию содержащую ноль."""
        return self.memory.get(address, 0)

    def load(self, offset):
        """Заменяет вершину содержимым ячейки по адресу со смещением."""
        self.push(self.read(self.pop() + offset))

    def store(self, offset):
        """Снимает значение, затем базу, и записывает значение в память."""
        value = self.pop()
        self.memory[self.pop() + offset] = value

    def execute(self, binary):
        """Декодирует и выполняет команды до конца файла."""
        offset = 0
        while offset < len(binary):
            instruction = decode(binary, offset)
            handler = self.handlers.get(instruction.op)
            if handler is None:
                raise ValueError(f"Команда не реализована по адресу {offset}.")
            try:
                handler(*instruction.operands)
            except ValueError as error:
                raise ValueError(f"Смещение {offset}. {error}") from None
            offset += instruction.op.size
