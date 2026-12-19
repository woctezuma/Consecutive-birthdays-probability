import argparse
from fractions import Fraction
from math import factorial


def get_my_guess(num_people: int, num_days: int = 365) -> float:
    """Compute my initial guess of the consecutive birthdays probability."""
    left_result = 1 - (num_people - 1) / float(2 * num_days + num_people - 1)
    right_result = 1.0
    for i in range(num_people):
        right_result *= (num_days - 2 * i) / float(num_days)
    guess = left_result * (1 - right_result)
    print(f"Number of people: {num_people}\tMy guess: {guess:2.5%}")
    return guess


def _stirling_second_kind(num_people: int) -> list[int]:
    """Return the Stirling numbers of the second kind S(n, k) for k = 0..n."""
    previous = [1] + [0] * num_people
    for i in range(1, num_people + 1):
        current = [0] * (num_people + 1)
        for k in range(1, i + 1):
            current[k] = k * previous[k] + previous[k - 1]
        previous = current
    return previous


def get_correct_solution(num_people: int, num_days: int = 365) -> float:
    """Compute the exact consecutive birthdays probability.

    The alternating sum of the original formula equals k! * S(n, k), where
    S(n, k) is a Stirling number of the second kind. Combined with exact
    rational arithmetic, this avoids the float cancellation and the overflow
    of the original implementation, for any number of people. Terms with
    k >= num_days are spurious (their gap factors turn negative) and are
    excluded from the sum.
    """
    stirling = _stirling_second_kind(num_people)
    result = Fraction(0)
    for k in range(1, min(num_people, num_days - 1) + 1):
        term = Fraction(
            factorial(k) * stirling[k],
            k * pow(num_days, num_people - k),
        )
        for i in range(1, k):
            term *= Fraction(num_days - (k + i), num_days * i)
        result += term
    proba = float(1 - result)
    print(f"Number of people: {num_people}\tSolution: {proba:2.5%}")
    return proba


def main(num_people: int | None = None) -> bool:
    people_range = (
        range(num_people, num_people + 1) if num_people is not None else range(1, 51)
    )
    for n in people_range:
        _ = get_correct_solution(n)
        _ = get_my_guess(n)

    return True


def cli() -> None:
    parser = argparse.ArgumentParser(
        description="Compute the consecutive birthdays probability.",
    )
    parser.add_argument(
        "--people",
        type=int,
        default=None,
        help="Number of people (default: sweep 1-50).",
    )
    args = parser.parse_args()
    main(args.people)


if __name__ == "__main__":
    cli()
