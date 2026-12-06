import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from compare_checks import compare
from inventory import inventory


class CompareTests(unittest.TestCase):
    def setUp(self):
        self.before = json.loads((ROOT / 'assets/checks-example.json').read_text())
        self.after = copy.deepcopy(self.before)

    def test_match(self):
        self.assertEqual(compare(self.before, self.after)['result'], 'match')

    def test_environment(self):
        self.after['environment_id'] = 'different'
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_missing_checks(self):
        self.after['checks'].pop()
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_failing_baseline(self):
        self.before['checks'][0]['exit_code'] = 1
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_changed_test_identity(self):
        self.after['checks'][1]['tests']['ids'][0] = 'Other.Test'
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_new_skip(self):
        self.after['checks'][1]['tests'].update(passed=1, skipped=1, skipped_ids=['Cart.Add'])
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_no_tests(self):
        self.before['checks'].pop(); self.after['checks'].pop()
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_changed_command(self):
        self.after['checks'][1]['command'] += ' --filter small'
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_invalid_count(self):
        self.after['checks'][1]['tests']['total'] = 100
        with self.assertRaises(ValueError): compare(self.before, self.after)

    def test_invalid_manifest(self):
        with self.assertRaises(ValueError): compare(self.before, None)

    def test_missing_test_ids(self):
        del self.after['checks'][1]['tests']['ids']
        with self.assertRaises(ValueError): compare(self.before, self.after)


class InventoryTests(unittest.TestCase):
    def test_tracks_current_bytes_and_excludes_untracked_missing_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            def git(*args):
                subprocess.run(['git', '-C', tmp, *args], check=True, capture_output=True)
            git('init', '-q')
            (root/'a.py').write_bytes(b'abc')
            (root/'gone.txt').write_bytes(b'gone')
            (root/'link').symlink_to(root/'a.py')
            git('add', '.')
            git('-c','user.name=Test','-c','user.email=test@example.invalid','commit','-qm','baseline')
            (root/'a.py').write_bytes(b'abcdef')
            (root/'gone.txt').unlink()
            (root/'untracked.txt').write_bytes(b'untracked')
            snapshot = inventory(root)
            self.assertEqual(snapshot['bytes'], 6)
            self.assertEqual(snapshot['files'], 1)
            self.assertEqual(snapshot['tracked_paths'], 3)
            self.assertEqual({e['reason'] for e in snapshot['excluded']}, {'missing','not a regular file'})
            self.assertTrue((root/'untracked.txt').exists())
            self.assertEqual((root/'a.py').read_bytes(), b'abcdef')


if __name__ == '__main__': unittest.main()
