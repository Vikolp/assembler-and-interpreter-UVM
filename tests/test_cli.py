"""Сквозная проверка CLI и результатов в XML."""

import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree as ET

from test_assembler import EXAMPLES


RUN = EXAMPLES.parent / "run.sh"


class CliTests(unittest.TestCase):
    def test_vectors(self):
        cases = {
            "mixed": [1, 0, 1, 0, 0, 0, 0, 1],
            "equal": [0] * 8,
            "limits": [1] * 8,
        }
        with TemporaryDirectory() as directory:
            for name, result in cases.items():
                with self.subTest(name=name):
                    self.check_vector(Path(directory), name, result)

    def check_vector(self, directory, name, expected):
        binary = directory / "program.bin"
        xml = directory / "memory.xml"
        source = EXAMPLES / f"vector-{name}.asm"
        built = self.run_cli("assemble", "-i", source, "-o", binary)
        self.assertIn(f"{binary.stat().st_size} байт", built.stdout)
        self.run_cli("run", "-i", binary, "-o", xml, "--range", "30:37")
        root = ET.parse(xml).getroot()
        self.assertEqual(root.attrib, {"start": "30", "end": "37"})
        cells = [(int(cell.attrib["address"]), int(cell.text)) for cell in root]
        self.assertEqual(cells, list(zip(range(30, 38), expected)))

    def run_cli(self, *args):
        return subprocess.run(
            [RUN, *args], capture_output=True, encoding="utf-8", check=True,
        )
