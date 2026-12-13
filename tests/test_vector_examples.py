"""Сборка и запуск трёх готовых программ через CLI."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CLI = (sys.executable, "-X", "utf8", "-m", "src.uvm22")
VECTORS = {
    "vector_mixed": [12, 49, 81, 3, 100, 50],
    "vector_below": [0, 1, 7, 18, 42, 48],
    "vector_above": [50, 71, 100, 255, 65535, 4194303],
}
VECTOR_START = 100
SCALAR_ADDRESS = 200
RESULT_START = 300
THRESHOLD = 49


class VectorExampleTest(unittest.TestCase):
    """Проверить содержимое исходного и нового вектора в дампе."""

    def test_examples(self):
        for name, vector in VECTORS.items():
            with (
                self.subTest(program=name),
                tempfile.TemporaryDirectory() as tmp,
            ):
                source = ROOT / "examples" / f"{name}.asm"
                binary = Path(tmp) / "program.bin"
                dump = Path(tmp) / "memory.json"
                subprocess.run(
                    (*CLI, "assemble", source, binary),
                    cwd=ROOT, check=True, capture_output=True,
                )
                subprocess.run(
                    (*CLI, "run", binary, dump, "100", "305"),
                    cwd=ROOT, check=True, capture_output=True,
                )

                memory = json.loads(dump.read_text(encoding="utf-8"))
                self.assertEqual(memory[str(SCALAR_ADDRESS)], THRESHOLD)
                for index, value in enumerate(vector):
                    self.assertEqual(memory[str(VECTOR_START + index)], value)
                    self.assertEqual(
                        memory[str(RESULT_START + index)], min(value, THRESHOLD)
                    )
