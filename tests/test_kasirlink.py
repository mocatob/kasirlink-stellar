import sys, os, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from kasirlink import make_link
DEST = "G" + "A" * 55
class T(unittest.TestCase):
    def test_link(self):
        uri = make_link(DEST, "2.5", "INV-001", "KasirLink demo")
        self.assertTrue(uri.startswith("web+stellar:pay?"))
        self.assertIn("amount=2.5", uri); self.assertIn("memo=INV-001", uri)
    def test_bad(self):
        with self.assertRaises(ValueError): make_link("bad", "1", "INV-1")
        with self.assertRaises(ValueError): make_link(DEST, "1", "X"*29)
        with self.assertRaises(ValueError): make_link(DEST, "0", "INV-1")
if __name__ == "__main__": unittest.main()
