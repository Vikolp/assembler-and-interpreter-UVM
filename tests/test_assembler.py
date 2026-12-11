"""Проверки промежуточного представления."""

import unittest
from pathlib import Path

from assembler import assemble


EXAMPLES = Path(__file__).resolve().parents[1] / "examples"


class AssemblerTests(unittest.TestCase):
    def test_reference_fields(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        self.assertEqual([item.fields() for item in assemble(source)], [
            "A=27, B=16", "A=11, B=884", "A=31, B=713", "A=24, B=63, C=105",
        ])

    def test_comments(self):
        self.assertEqual(assemble("# комментарий\n\n"), [])
        self.assertEqual(len(assemble("стек <- 1 # комментарий")), 1)

    def test_invalid_source(self):
        for command in [
            "стек <- -1", "стек <- 4194304", "стек <- память[вершина + 32768]",
            "память[524288] <- вершина < память[0]", "неизвестно",
        ]:
            with self.subTest(command=command):
                with self.assertRaisesRegex(ValueError, "Строка 2"):
                    assemble("\n" + command)
