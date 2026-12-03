import argparse
from contextlib import suppress


def choose(n: int, k: int) -> int:
    """A fast way to calculate binomial coefficients by Andrew Dalke (contrib)."""
    if 0 <= k <= n:
        ntok = 1
        ktok = 1
        for t in range(1, min(k, n - k) + 1):
            ntok *= n
            ktok *= t
            n -= 1
        return ntok // ktok
    return 0


def get_my_guess(num_people: int, num_days: int = 365) -> float:
    """Compute my initial guess of the consecutive birthdays probability."""
    left_result = 1 - (num_people - 1) / float(2 * num_days + num_people - 1)
    right_result = 1.0
    for i in range(num_people):
        right_result *= (num_days - 2 * i) / float(num_days)
    guess = left_result * (1 - right_result)
    print(f"Number of people: {num_people}\tMy guess: {guess:2.5%}")
    return guess


def get_correct_solution(
    num_people: int,
    num_days: int = 365,
    limit_overflow: float = 1e42,
) -> float:
    """Compute the consecutive birthdays probability."""
    result = 0.0
    for k in range(1, num_people + 1):
        my_product = 1 / float(k * pow(num_days, num_people - k))
        for i in range(1, k):
            my_product *= (num_days - (k + i)) / float(num_days * i)
        my_sum = 0.0
        for j in range(k + 1):
            my_sum += pow(-1, j) * choose(k, j) * pow(k - j, num_people)
        result += my_product * my_sum
        if my_sum > limit_overflow:
            raise OverflowError
    proba = 1 - result
    print(f"Number of people: {num_people}\tSolution: {proba:2.5%}")
    return proba


def main(num_people: int | None = None) -> bool:
    with suppress(OverflowError):
        people_range = (
            range(num_people, num_people + 1)
            if num_people is not None
            else range(1, 34)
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
        help="Number of people (default: sweep 1-33).",
    )
    args = parser.parse_args()
    main(args.people)


if __name__ == "__main__":
    cli()
