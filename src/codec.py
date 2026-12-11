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
