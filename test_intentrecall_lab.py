import unittest
from fractions import Fraction as F

from intentrecall_lab import (
    REAL_GAP_PP, SIM_GAP_PP, failure_cut, max_baseline, mcnemar_one_sided,
    mean_gap_masking, min_trials_exact_gap, paired_trials_needed,
    proposed_drop_sim_to_real, sign_p_all_win, success_ratio,
    weight_memory_gb,
)


class TestIntentRecall(unittest.TestCase):
    def test_max_baseline(self):
        self.assertEqual(max_baseline(SIM_GAP_PP), 74)   # "over 26" -> < 74
        self.assertEqual(max_baseline(REAL_GAP_PP), 85)

    def test_sim_failure_cut(self):
        self.assertEqual(failure_cut(SIM_GAP_PP, F(20)), F(65, 2))    # 32,5%
        self.assertEqual(failure_cut(SIM_GAP_PP, F(60)), 65)

    def test_real_failure_cut(self):
        self.assertEqual(failure_cut(REAL_GAP_PP, F(40)), 25)
        self.assertEqual(failure_cut(REAL_GAP_PP, F(80)), 75)

    def test_success_ratio(self):
        self.assertEqual(success_ratio(SIM_GAP_PP, F(20)), F(23, 10))  # 2,3x
        self.assertEqual(success_ratio(REAL_GAP_PP, F(60)), F(5, 4))   # 1,25x

    def test_gap_retained_ratio(self):
        self.assertEqual(REAL_GAP_PP / SIM_GAP_PP, F(15, 26))  # 57,7%

    def test_proposed_drop_depends_on_baselines(self):
        self.assertEqual(proposed_drop_sim_to_real(F(60), F(30)), 41)
        self.assertEqual(proposed_drop_sim_to_real(F(40), F(40)), 11)
        self.assertEqual(proposed_drop_sim_to_real(F(30), F(60)), -19)

    def test_min_trials_exact_real_gap(self):
        self.assertEqual(min_trials_exact_gap(REAL_GAP_PP), (20, 3))

    def test_mcnemar_small_real_trials(self):
        self.assertEqual(mcnemar_one_sided(3, 0), F(1, 8))       # n=20, ròng 3
        self.assertEqual(mcnemar_one_sided(6, 0), F(1, 64))      # n=40, ròng 6
        self.assertGreater(mcnemar_one_sided(8, 2), F(5, 100))   # 0,0547

    def test_paired_trials_needed_real(self):
        self.assertAlmostEqual(paired_trials_needed(REAL_GAP_PP, 0.3), 47.4, places=1)
        self.assertAlmostEqual(paired_trials_needed(REAL_GAP_PP, 0.5), 81.5, places=1)

    def test_paired_trials_needed_sim(self):
        self.assertAlmostEqual(paired_trials_needed(SIM_GAP_PP, 0.5), 24.6, places=1)

    def test_mean_masking_majority_negative(self):
        # 5 môi trường: 2 nơi +80, 3 nơi còn lại -10 -> mean đúng +26
        self.assertEqual(mean_gap_masking(5, F(80), SIM_GAP_PP), -10)

    def test_sign_needs_five(self):
        self.assertGreater(sign_p_all_win(4), F(5, 100))
        self.assertLess(sign_p_all_win(5), F(5, 100))

    def test_weight_memory(self):
        self.assertEqual(weight_memory_gb(F(1), F(2)), 2)   # FP16
        self.assertEqual(weight_memory_gb(F(1), F(1)), 1)   # INT8

    def test_real_gap_rounding_band(self):
        # "15" nguyên: nếu làm tròn, gap thật trong [14,5; 15,5)
        self.assertLess(F(29, 2), REAL_GAP_PP)
        self.assertLess(REAL_GAP_PP, F(31, 2))


if __name__ == "__main__":
    unittest.main()
