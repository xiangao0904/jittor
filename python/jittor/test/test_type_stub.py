import re
import unittest
from pathlib import Path


class TestTypeStub(unittest.TestCase):
    def test_transpose_uses_variadic_signature(self):
        stub_path = Path(__file__).resolve().parents[1] / "__init__.pyi"
        content = stub_path.read_text(encoding="utf8")
        self.assertRegex(content, r"def transpose\(x: Var, \*dim\)-> Var:")
        self.assertRegex(content, r"def transpose\(self, \*dim\)-> Var:")
        self.assertNotRegex(content, r"def transpose\(x: Var, axes: Tuple\[int\]=\(\)\)-> Var:")
        self.assertNotRegex(content, r"def transpose\(self, axes: Tuple\[int\]=\(\)\)-> Var:")


if __name__ == "__main__":
    unittest.main()
