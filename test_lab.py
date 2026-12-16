import unittest
from lab import *

class LabTests(unittest.TestCase):
    def test_overlap_and_offsets(self):
        self.assertEqual(windows('abcdef', 4, 2), [{'start':0,'end':4,'text':'abcd'},{'start':2,'end':6,'text':'cdef'}])
    def test_empty_and_short(self):
        self.assertEqual(windows('', 4, 1), [])
        self.assertEqual(len(windows('abc', 4, 1)), 1)
    def test_invalid(self):
        with self.assertRaises(ValueError): windows('a',2,2)
