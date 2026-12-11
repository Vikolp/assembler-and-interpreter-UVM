"""Проверки кодирования эталонной программы."""

import unittest

from assembler import assemble
from codec import encode
from test_assembler import EXAMPLES


REFERENCE_BYTES = bytes.fromhex("1B020000 8B6E00 3F5900 F80700690000")


class CodecTests(unittest.TestCase):
    def test_reference_bytes(self):
        source = (EXAMPLES / "spec.asm").read_text(encoding="utf-8")
        self.assertEqual(
            b"".join(map(encode, assemble(source))), REFERENCE_BYTES
        )
