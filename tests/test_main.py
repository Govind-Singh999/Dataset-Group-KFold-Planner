import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

class Tests(unittest.TestCase):
    def test_balance(self):
        self.assertEqual(analyze({'k': 2, 'records': [{'id': 'a', 'group': 'x'}, {'id': 'b', 'group': 'x'}, {'id': 'c', 'group': 'y'}, {'id': 'd', 'group': 'z'}]})['counts'],[2, 2])
    def test_single_group(self):
        with self.assertRaises(ValueError): analyze({'k': 2, 'records': [{'id': 'a', 'group': 'x'}]})
    def test_duplicate(self):
        with self.assertRaises(ValueError): analyze({'k': 2, 'records': [{'id': 'a', 'group': 'x'}, {'id': 'a', 'group': 'y'}]})
    def test_bad_k(self):
        with self.assertRaises(ValueError): analyze({'k': 1, 'records': []})
    def test_two_groups(self):
        self.assertEqual(analyze({'k': 2, 'records': [{'id': 'b', 'group': 'y'}, {'id': 'a', 'group': 'x'}]})['folds'],[[{'group': 'x', 'records': ['a']}], [{'group': 'y', 'records': ['b']}]])
    def test_imbalance(self):
        self.assertEqual(analyze({'k': 2, 'records': [{'id': 'a', 'group': 'x'}, {'id': 'b', 'group': 'x'}, {'id': 'c', 'group': 'y'}]})['imbalance'],1)
    def test_empty(self):
        with self.assertRaises(ValueError): analyze({'k': 2, 'records': []})
    def test_bad_group(self):
        with self.assertRaises(ValueError): analyze({'k': 2, 'records': [{'id': 'a', 'group': None}]})
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,text=True)
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text()))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
