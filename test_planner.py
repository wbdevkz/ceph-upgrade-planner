import unittest
from planner import Host, plan, replace


class RollingUpdate(unittest.TestCase):
    def setUp(self):
        self.nodes = [Host(n, n, 1) for n in "abc"]

    def test_safety(self):
        self.assertEqual(plan(self.nodes, ["abc"], 2, False)[0], "wait")
        self.nodes[2] = replace(self.nodes[2], online=False)
        self.assertEqual(plan(self.nodes, ["abc"], 2)[0], "wait")

    def test_resume_after_restart(self):
        self.nodes[1] = replace(self.nodes[1], drained=True)
        self.assertEqual(plan(self.nodes, ["abc"], 2), ("upgrade", "b"))
        self.nodes[1] = replace(self.nodes[1], release=2)
        self.assertEqual(plan(self.nodes, ["abc"], 2), ("restore", "b"))

    def test_shared_rack(self):
        self.nodes[2] = replace(self.nodes[2], domain="b")
        self.assertEqual(plan(self.nodes, ["abc"], 2), ("drain", "b"))
        self.nodes[0] = replace(self.nodes[0], drained=True)
        self.assertEqual(plan(self.nodes, ["abc"], 2)[0], "wait")

    def test_bad_inventory(self):
        for pool in ["abcx", "abb"]:
            with self.assertRaises(ValueError):
                plan(self.nodes, [pool], 2)
        with self.assertRaises(ValueError):
            plan(self.nodes, ["abc"], 3)
