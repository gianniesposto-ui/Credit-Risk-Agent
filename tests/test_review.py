import unittest
from review import assess
class ReviewTests(unittest.TestCase):
    def test_missing(self):
        self.assertEqual(assess("",.9,.5,True)["outcome"],"unknown")
    def test_unverified(self):
        self.assertEqual(assess("A",.9,.5,False)["outcome"],"unknown")
    def test_boundary(self):
        self.assertEqual(assess("A",.5,.5,True)["outcome"],"alert")
    def test_no_approval(self):
        self.assertEqual(assess("A",.1,.5,True)["approval_status"],"pending_human_review")
    def test_invalid(self):
        self.assertEqual(assess("A",float("nan"),.5,True)["outcome"],"unknown")
