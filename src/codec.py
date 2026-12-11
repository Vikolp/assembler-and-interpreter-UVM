"""Двоичное представление команд УВМ."""

from isa import OPCODE_BITS, Instruction, Op


def encode(instruction):
    """Упаковывает поля от младших битов и выдаёт байты little-endian."""
    word = instruction.op.code
    shift = OPCODE_BITS
    for value, width in zip(instruction.operands, instruction.op.widths):
        word |= value << shift
        shift += width
    return word.to_bytes(instruction.op.size, "little")


OPCODE_MASK = (1 << OPCODE_BITS) - 1
OPS_BY_CODE = {op.code: op for op in Op}


def decode(binary, offset):
    """Декодирует команду по байтовому смещению."""
    op = OPS_BY_CODE.get(binary[offset] & OPCODE_MASK)
    if op is None:
        raise ValueError(f"Неизвестный код команды по смещению {offset}.")
    chunk = binary[offset:offset + op.size]
    if len(chunk) != op.size:
        raise ValueError(f"Неполная команда по смещению {offset}.")
    word = int.from_bytes(chunk, "little") >> OPCODE_BITS
    operands = []
    for width in op.widths:
        operands.append(word & ((1 << width) - 1))
        word >>= width
    if word:
        raise ValueError(f"Ненулевые резервные биты по смещению {offset}.")
    return Instruction(op, tuple(operands))
