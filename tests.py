import unittest
from itertools import pairwise

import get_confidence_interval
import get_solution
import plot_comparison

MAX_PEOPLE = 33  # the exact formula overflows at 34 people
NUM_ITER = 10_000
CI_NUM_ITER = 100_000
GUESS_TOLERANCE = 0.05  # max observed |guess - exact| is ~0.03 at n=33
SEED = 0


class TestGetSolutionMethods(unittest.TestCase):
    def test_main(self):
        assert get_solution.main() is True

    def test_single_person(self):
        assert get_solution.get_correct_solution(1) == 0.0

    def test_probability_increases(self):
        probs = [get_solution.get_correct_solution(n) for n in range(2, MAX_PEOPLE + 1)]
        for prev, curr in pairwise(probs):
            assert curr >= prev

    def test_probability_bounds(self):
        for n in range(1, MAX_PEOPLE + 1):
            proba = get_solution.get_correct_solution(n)
            assert 0.0 <= proba <= 1.0

    def test_guess_close_to_exact(self):
        for n in range(2, MAX_PEOPLE + 1):
            exact = get_solution.get_correct_solution(n)
            guess = get_solution.get_my_guess(n)
            assert abs(exact - guess) < GUESS_TOLERANCE


class TestGetConfidenceIntervalMethods(unittest.TestCase):
    def test_main(self):
        assert get_confidence_interval.main(num_iter=NUM_ITER) is True

    def test_single_person_zero(self):
        lower, upper = get_confidence_interval.get_confidence_interval(
            1,
            num_iter=NUM_ITER,
            seed=SEED,
        )
        assert lower == 0.0
        assert upper == 0.0

    def test_interval_contains_exact(self):
        for n in (5, 10, 15):
            exact = get_solution.get_correct_solution(n)
            lower, upper = get_confidence_interval.get_confidence_interval(
                n,
                num_iter=CI_NUM_ITER,
                seed=SEED,
            )
            assert lower <= exact <= upper

    def test_interval_ordered(self):
        lower, upper = get_confidence_interval.get_confidence_interval(
            10,
            num_iter=NUM_ITER,
            seed=SEED,
        )
        assert lower <= upper


class TestPlotComparisonMethods(unittest.TestCase):
    def test_main(self):
        assert plot_comparison.main() is True


if __name__ == "__main__":
    unittest.main()
