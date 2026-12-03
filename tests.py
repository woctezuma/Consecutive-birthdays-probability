import unittest
from contextlib import suppress
from itertools import pairwise

import get_confidence_interval
import get_solution
import plot_comparison


class TestGetSolutionMethods(unittest.TestCase):
    def test_main(self):
        assert get_solution.main() is True

    def test_single_person(self):
        assert get_solution.get_correct_solution(1) == 0.0

    def test_probability_increases(self):
        probs = [get_solution.get_correct_solution(n) for n in range(2, 20)]
        for prev, curr in pairwise(probs):
            assert curr >= prev

    def test_probability_bounds(self):
        for n in range(1, 30):
            with suppress(OverflowError):
                proba = get_solution.get_correct_solution(n)
                assert 0.0 <= proba <= 1.0

    def test_guess_close_to_exact(self):
        for n in range(2, 25):
            with suppress(OverflowError):
                exact = get_solution.get_correct_solution(n)
                guess = get_solution.get_my_guess(n)
                assert abs(exact - guess) < 0.02


class TestGetConfidenceIntervalMethods(unittest.TestCase):
    def test_main(self):
        assert get_confidence_interval.main(num_iter=10_000) is True

    def test_single_person_zero(self):
        lower, upper = get_confidence_interval.get_confidence_interval(
            1, num_iter=10_000
        )
        assert lower == 0.0
        assert upper == 0.0

    def test_interval_contains_exact(self):
        for n in (5, 10, 15):
            with suppress(OverflowError):
                exact = get_solution.get_correct_solution(n)
                lower, upper = get_confidence_interval.get_confidence_interval(
                    n, num_iter=100_000
                )
                assert lower <= exact <= upper

    def test_interval_ordered(self):
        lower, upper = get_confidence_interval.get_confidence_interval(
            10, num_iter=10_000
        )
        assert lower <= upper


class TestPlotComparisonMethods(unittest.TestCase):
    def test_main(self):
        assert plot_comparison.main() is True


if __name__ == "__main__":
    unittest.main()
