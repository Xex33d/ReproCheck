import unittest, pathlib, tempfile, shutil, copy
from check import load, verify
from analysis import calculate
ROOT=pathlib.Path(__file__).parent
class Tests(unittest.TestCase):
    def setUp(self):
        self.m=load(ROOT/'manifest.json');self.a=calculate(ROOT/'anscombe.csv')
    def test_published_statistics(self): self.assertTrue(verify(self.m,self.a,ROOT)['pass'])
    def test_repeatability(self): self.assertEqual(self.a,calculate(ROOT/'anscombe.csv'))
    def test_wrong_value(self):
        self.a['I.slope']=.7;self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_missing_claim(self):
        del self.a['II.r'];self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_extra_claim(self):
        self.a['extra']=1;self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_bool(self):
        self.a['I.n']=True;self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_changed_data(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)
            for n in self.m['inputs']: shutil.copy(ROOT/n,p/n)
            with (p/'anscombe.csv').open('a') as f:f.write('\n')
            self.assertFalse(verify(self.m,self.a,p)['pass'])
    def test_nonfinite(self):
        self.a['I.slope']=float('nan');self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_traversal(self):
        self.m['inputs']['../outside']='x';self.assertFalse(verify(self.m,self.a,ROOT)['pass'])
    def test_empty_manifest(self):
        with self.assertRaises(ValueError): verify({"inputs":{},"claims":{}},{},ROOT)
    def test_duplicate_json(self):
        with tempfile.TemporaryDirectory() as d:
            p=pathlib.Path(d)/'dup.json';p.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError): load(p)
if __name__=='__main__': unittest.main()
