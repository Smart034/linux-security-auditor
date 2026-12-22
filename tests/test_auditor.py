import unittest
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class TestAuditor(unittest.TestCase):

    def test_fixtures(self):

        cases = {
            "ssh-secure.conf": ["PASS", "UNKNOWN", "UNKNOWN"],
            "ssh-insecure.conf": ["FAIL", "UNKNOWN", "UNKNOWN"],
            "ssh-unknown.conf": ["UNKNOWN", "UNKNOWN", "UNKNOWN"],
            "ssh-multiline.conf": ["PASS", "UNKNOWN", "UNKNOWN"],
            "ssh-mixed.conf": ["PASS", "FAIL", "PASS"]
        }

        for filename, expected in cases.items():
            with self.subTest(fixture=filename):

                result = subprocess.run(
                    [
                        sys.executable,
                        str(ROOT / "auditor.py"),
                        str(ROOT / "tests" / "fixtures" / filename)
                    ],
                    capture_output=True,
                    text=True,
                    check=True
                )

                actual = [
                    line.split(":")[0]
                    for line in result.stdout.splitlines()
                ]

                self.assertEqual(actual, expected)


if __name__ == "__main__":
    unittest.main()
