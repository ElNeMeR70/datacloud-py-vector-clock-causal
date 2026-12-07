import unittest, core
class T(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(core.happens_before({'n1': 1}, {'n1': 2, 'n2': 1}))
if __name__=='__main__': unittest.main()
