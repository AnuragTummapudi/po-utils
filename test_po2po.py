import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class PoTranslationTests(unittest.TestCase):
    def test_preserves_translations_and_target_line_endings(self):
        script = Path(__file__).resolve().with_name('po2po.py')
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            (root / 'source.po').write_bytes(
                b'msgid "One"\r\nmsgstr "Uno"\r\n\r\n'
                b'msgid "Two"\nmsgstr "Dos"\n\n'
                b'msgid "Three"\nmsgstr "Tres"'
            )
            (root / 'target.po').write_bytes(
                b'msgid "One"\r\nmsgstr ""\r\n\r\n'
                b'msgid "Three"\nmsgstr ""\n\n'
                b'msgid "Two"\nmsgstr "2"'
            )

            subprocess.run([sys.executable, script, 'source.po', 'target.po'],
                           cwd=root, check=True)

            self.assertEqual(
                (root / 'tmp.po').read_bytes(),
                b'msgid "One"\r\nmsgstr "Uno"\r\n\r\n'
                b'msgid "Three"\nmsgstr "Tres"\n\n'
                b'msgid "Two"\nmsgstr "2"'
            )


if __name__ == '__main__':
    unittest.main()
