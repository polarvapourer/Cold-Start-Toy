# @Author: Ibrahim Bashir
# @Date: 9 December 2026
# @Version: 1.0.0
# This script checks that cold_start.py still behaves as expected.

import math
import unittest

from cold_start import logit, sigmoid, steps_to_escape, wait_before_closing


class ColdStartTests(unittest.TestCase):

    # logit and sigmoid should undo each other.
    def test_logit_and_sigmoid_are_opposites(self):
        for p in [0.000001, 0.1, 0.5, 0.9]:
            self.assertTrue(math.isclose(sigmoid(logit(p)), p))

    # Higher commitment should never take more steps than lower commitment.
    def test_more_commitment_escapes_faster(self):
        q_one = steps_to_escape(1)
        q_three_quarters = steps_to_escape(0.75)
        q_half = steps_to_escape(0.5)
        self.assertLess(q_one, q_three_quarters)
        self.assertLess(q_three_quarters, q_half)

    # The fast cases should match the numbers this program printed when the tutorial was tested.
    def test_known_step_counts(self):
        self.assertEqual(steps_to_escape(1), 15)
        self.assertEqual(steps_to_escape(0.75), 126)
        self.assertEqual(steps_to_escape(0.5), 2005)

    # A starting point already above the target needs no steps.
    def test_already_there(self):
        self.assertEqual(steps_to_escape(0, p_start=0.6), 0)

    # Run with python (not the .exe), the program must not stop and wait for Enter.
    def test_no_pause_outside_the_exe(self):
        self.assertIsNone(wait_before_closing())


if __name__ == "__main__":
    unittest.main()