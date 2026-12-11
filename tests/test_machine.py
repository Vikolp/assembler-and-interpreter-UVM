"""Проверки памяти, стека и ошибок выполнения."""

import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from assembler import assemble
from codec import encode
from dump import address_range, write_dump
from machine import Machine
from test_assembler import EXAMPLES


def run_example(name):
    """Ассемблирует и исполняет программу из каталога примеров."""
    source = (EXAMPLES / name).read_text(encoding="utf-8")
    machine = Machine()
    machine.execute(b"".join(map(encode, assemble(source))))
    return machine


class MachineTests(unittest.TestCase):
    def test_copy_and_dump(self):
        machine = run_example("copy.asm")
        self.assertEqual(machine.stack, [])
        self.assertEqual([machine.read(i) for i in range(10, 14)],
                         [8, 0, 27, 4194303])
        with TemporaryDirectory() as directory:
            path = Path(directory) / "dump.xml"
            write_dump(machine, path, *address_range("19:23"))
            root = ET.parse(path).getroot()
        self.assertEqual(root.attrib, {"start": "19", "end": "23"})
        self.assertEqual(
            {int(cell.attrib["address"]): int(cell.text) for cell in root},
            {19: 0, 20: 8, 21: 0, 22: 27, 23: 4194303},
        )

    def test_scalar_comparison(self):
        machine = run_example("compare.asm")
        self.assertEqual(machine.stack, [])
        self.assertEqual(machine.read(100), 7)
        self.assertEqual([machine.read(i) for i in range(200, 203)], [1, 0, 0])

    def test_invalid_bytecode(self):
        for binary, message in [
            (bytes.fromhex("00"), "Неизвестный"),
            (bytes.fromhex("1B02"), "Неполная"),
            (bytes.fromhex("1B020080"), "резервные"),
            (bytes.fromhex("0B0000"), "Стек пуст"),
        ]:
            with self.subTest(binary=binary):
                with self.assertRaisesRegex(ValueError, message):
                    Machine().execute(binary)

    def test_invalid_ranges(self):
        for value in ["-1:0", "7:1", "1", "1:2:3"]:
            with self.subTest(value=value):
                with self.assertRaises(ValueError):
                    address_range(value)
