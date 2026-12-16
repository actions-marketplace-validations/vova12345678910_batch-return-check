"""Contract tests for the shipped example and its repair."""
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
ARGS = [sys.executable, 'check.py', 'examples/requests.jsonl']
FILES = [name for name in ARGS if name.startswith("examples/")]


class ComparisonTests(unittest.TestCase):
    def compare(self, edits=(), status=1):
        with tempfile.TemporaryDirectory() as work:
            for name in FILES:
                path = Path(work) / name
                path.parent.mkdir(exist_ok=True)
                data = (ROOT / name).read_text(encoding="utf-8")
                if name == FILES[-1]:
                    for old, new in edits:
                        self.assertIn(old, data)
                        data = data.replace(old, new)
                path.write_text(data, encoding="utf-8")
            cmd = [ARGS[0], str(ROOT / ARGS[1]), *ARGS[2:]]
            result = subprocess.run(cmd, cwd=work, capture_output=True, text=True,
                                    env=dict(os.environ, GITHUB_WORKSPACE=work), timeout=10)
        out = result.stdout + result.stderr
        self.assertEqual(result.returncode, status, out)
        return out

    def test_example(self):
        self.assertIn('mixed models', self.compare())

    def test_repair(self):
        self.compare([('example-b', 'example-a')], status=0)

    def test_ambiguous_request(self):
        self.assertIn("duplicate JSON field", self.compare([('"model":"example-b"', '"model":"a","model":"b"')]))

    def test_mixed_routes(self):
        self.assertIn("mixed endpoints", self.compare([('"b","method":"POST","url":"/v1/responses"', '"b","method":"POST","url":"/v1/embeddings"')]))
