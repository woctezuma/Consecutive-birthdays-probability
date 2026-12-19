import argparse
from math import sqrt

import numpy as np


def get_confidence_interval(
    num_people: int,
    num_iter: int = 1_000_000,
    percentile: float = 2.576,
    num_days: int = 365,
    seed: int | None = None,
) -> tuple[float, float]:
    """Compute a 99%-confidence interval for consecutive birthdays probability."""
    rng = np.random.default_rng(seed)
    samples = rng.integers(1, num_days + 1, size=(num_iter, num_people))
    samples.sort(axis=1)
    diffs = np.diff(samples, axis=1)
    is_consecutive = np.any(diffs == 1, axis=1)
    is_a_loop = (samples[:, 0] + num_days - 1) == samples[:, -1]
    is_positive = (is_consecutive | is_a_loop).astype(np.float64)
    mean = float(np.mean(is_positive))
    sd = float(np.std(is_positive, ddof=1))
    margin = percentile * sd / sqrt(num_iter)
    lower_bound = mean - margin
    upper_bound = mean + margin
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
