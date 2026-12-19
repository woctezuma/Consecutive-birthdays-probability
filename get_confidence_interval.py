import argparse
from math import sqrt

import numpy as np

MIN_NUM_PEOPLE = 2
MAX_CHUNK_ELEMENTS = 10_000_000


def count_consecutive_birthdays(samples: np.ndarray, num_days: int = 365) -> int:
    """Count rows with at least two birthdays on consecutive days.

    December 31st and January 1st are considered consecutive.
    The samples array is sorted in place.
    """
    samples.sort(axis=1)
    diffs = np.diff(samples, axis=1)
    is_consecutive = np.any(diffs == 1, axis=1)
    is_a_loop = (samples[:, 0] + num_days - 1) == samples[:, -1]
    return int(np.count_nonzero(is_consecutive | is_a_loop))


def _wilson_score_interval(
    positive: int,
    num_iter: int,
    z: float,
) -> tuple[float, float]:
    """Compute a Wilson score interval for a binomial proportion."""
    proba = positive / num_iter
    denominator = 1 + z * z / num_iter
    center = (proba + z * z / (2 * num_iter)) / denominator
    margin = (
        z
        / denominator
        * sqrt(
            proba * (1 - proba) / num_iter + z * z / (4 * num_iter * num_iter),
        )
    )
    return center - margin, center + margin


def get_confidence_interval(
    num_people: int,
    num_iter: int = 1_000_000,
    z: float = 2.576,
    num_days: int = 365,
    seed: int | None = None,
) -> tuple[float, float]:
    """Compute a 99%-confidence interval for consecutive birthdays probability.

    The simulation runs in chunks to bound memory usage, and the interval is
    a Wilson score interval, which stays reliable for probabilities near 0.
    """
    if num_people < MIN_NUM_PEOPLE:
        lower_bound, upper_bound = 0.0, 0.0
    else:
        rng = np.random.default_rng(seed)
        chunk_size = max(1, MAX_CHUNK_ELEMENTS // num_people)
        positive = 0
        remaining = num_iter
        while remaining > 0:
            size = min(chunk_size, remaining)
            samples = rng.integers(1, num_days + 1, size=(size, num_people))
            positive += count_consecutive_birthdays(samples, num_days)
            remaining -= size
        lower_bound, upper_bound = _wilson_score_interval(positive, num_iter, z)
    print(
        f"Number of people: {num_people}\tLower bound: {lower_bound:2.5%}\tUpper bound: {upper_bound:2.5%}",
    )
    return lower_bound, upper_bound


def main(num_people: int | None = None, num_iter: int = 1_000_000) -> bool:
    people_range = (
        range(num_people, num_people + 1) if num_people is not None else range(1, 18)
    )
    for n in people_range:
        _, _ = get_confidence_interval(n, num_iter=num_iter)

    return True


def cli() -> None:
    parser = argparse.ArgumentParser(
        description="Monte Carlo confidence interval for consecutive birthdays probability.",
    )
    parser.add_argument(
        "--people",
        type=int,
        default=None,
        help="Number of people (default: sweep 1-17).",
    )
    parser.add_argument(
        "--iter",
        type=int,
        default=1_000_000,
        help="Number of Monte Carlo iterations (default: 1000000).",
    )
    args = parser.parse_args()
    main(args.people, args.iter)


if __name__ == "__main__":
    cli()
