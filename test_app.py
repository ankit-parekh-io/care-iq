from main import *
import unittest
class Checks(unittest.TestCase):
    def test_denial(self):
        s=Store('test')
        self.assertIn('Denied',access(s,'Accounts','F01','clinical'))
        self.assertFalse(s.packs)
    def test_unknown(self):
        self.assertIn('Denied',access(Store('test'),'Guest','F01','clinical'))
    def test_matrix(self):
        rows=run(Store('test'))['decisions']
        self.assertEqual((len(rows),sum(d['allowed'] for d in rows)),(27,9))
    def test_flags(self):
        d=run(Store('test'))['decisions']
        self.assertEqual(sum('missing' in r['result'] for r in d),1)
        self.assertEqual(sum('Human review' in r['result'] for r in d),1)
