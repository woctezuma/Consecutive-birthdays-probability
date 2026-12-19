import unittest
from itertools import pairwise, product
from math import comb

import numpy as np

import get_confidence_interval
import get_solution
import plot_comparison

MAX_PEOPLE = 100
LEGACY_MAX_PEOPLE = 33
GUESS_MAX_PEOPLE = 33
GUESS_TOLERANCE = 0.05  # max observed |guess - exact| is ~0.03 at n=33
LEGACY_TOLERANCE = 1e-9
BRUTE_FORCE_TOLERANCE = 1e-12
NUM_ITER = 10_000
CI_NUM_ITER = 100_000
SEED = 0


def legacy_float_solution(num_people: int, num_days: int = 365) -> float:
    """Previous float implementation, kept as a reference for cross-checks."""
    result = 0
    for k in range(1, num_people + 1):
        my_product = 1 / float(k * pow(num_days, num_people - k))
        for i in range(1, k):
            my_product *= (num_days - (k + i)) / float(num_days * i)
        my_sum = 0
        for j in range(k + 1):
            my_sum += pow(-1, j) * comb(k, j) * pow(k - j, num_people)
        result += my_product * my_sum
    return 1 - result


def brute_force_solution(num_people: int, num_days: int) -> float:
    """Exhaustively enumerate all birthday combinations."""
    positive = 0
    total = 0
    for birthdays in product(range(1, num_days + 1), repeat=num_people):
        total += 1
        days = set(birthdays)
        if any((day % num_days) + 1 in days for day in days):
            positive += 1
    return positive / total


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

    def test_matches_legacy_float_implementation(self):
        for n in range(1, LEGACY_MAX_PEOPLE + 1):
            exact = get_solution.get_correct_solution(n)
            assert abs(exact - legacy_float_solution(n)) < LEGACY_TOLERANCE

    def test_matches_brute_force(self):
        for num_days in (4, 5, 6):
            for n in range(1, num_days + 2):
                exact = get_solution.get_correct_solution(n, num_days)
                expected = brute_force_solution(n, num_days)
                assert abs(exact - expected) < BRUTE_FORCE_TOLERANCE

    def test_guess_close_to_exact(self):
        for n in range(2, GUESS_MAX_PEOPLE + 1):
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
        assert 0.0 <= lower <= upper <= 1.0

    def test_count_consecutive_birthdays(self):
        count = get_confidence_interval.count_consecutive_birthdays
        assert count(np.array([[365, 1]])) == 1
        assert count(np.array([[1, 365]])) == 1
        assert count(np.array([[5, 6]])) == 1
        assert count(np.array([[1, 3]])) == 0
        assert count(np.array([[10, 10]])) == 0


class TestPlotComparisonMethods(unittest.TestCase):
    def test_main(self):
        assert plot_comparison.main() is True


if __name__ == "__main__":
    unittest.main()
