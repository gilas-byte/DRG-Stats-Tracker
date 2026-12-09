import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from core.save_reader import UnstableSaveError, read_stable_save
from drg_save_parser import parse_save


class SaveReaderTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "test_Player.sav"
        self.data = b"GVAS" + bytes(64)
        self.path.write_bytes(self.data)

    def test_reads_without_modifying_file(self):
        before = self.path.stat()
        self.assertEqual(read_stable_save(self.path), self.data)
        self.assertEqual(self.path.read_bytes(), self.data)
        self.assertEqual(self.path.stat().st_mtime_ns, before.st_mtime_ns)

    def test_missing_file_raises(self):
        with self.assertRaises(FileNotFoundError):
            read_stable_save(self.path.with_name("missing.sav"), attempts=1)

    def test_invalid_retry_policy(self):
        with self.assertRaises(ValueError):
            read_stable_save(self.path, attempts=0)

    def test_retries_when_metadata_changes(self):
        # A mock signature makes the race deterministic across operating systems.
        with patch("core.save_reader._signature", side_effect=[
            (1,), (2,),
            (3,), (3,), (3,), (3,)
        ]), patch("core.save_reader.time.sleep") as sleep:
            self.assertEqual(read_stable_save(self.path), self.data)
            sleep.assert_called_once()

    def test_rejects_observed_concurrent_write(self):
        with patch("core.save_reader._signature", side_effect=[(1,), (2,)]):
            with self.assertRaises(UnstableSaveError):
                read_stable_save(self.path, attempts=1)

    def test_parser_rejects_non_gvas(self):
        self.path.write_bytes(b"not a game save")
        with self.assertRaisesRegex(ValueError, "GVAS"):
            parse_save(str(self.path))


if __name__ == "__main__":
    unittest.main()
