import argparse
from contextlib import suppress

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from get_confidence_interval import get_confidence_interval
from get_solution import get_correct_solution, get_my_guess


def plot_comparison(
    max_people: int = 17,
    num_iter: int = 200_000,
    output: str = "comparison.png",
) -> str:
    """Plot exact solution, approximation, and Monte Carlo intervals."""
    people = list(range(1, max_people + 1))
    exact: list[float] = []
    guess: list[float] = []
    lower: list[float] = []
    upper: list[float] = []
    with suppress(OverflowError):
        for n in people:
            exact.append(get_correct_solution(n))
            guess.append(get_my_guess(n))
            lo, hi = get_confidence_interval(n, num_iter=num_iter)
            lower.append(lo)
            upper.append(hi)

    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(people, exact, "o-", label="Exact solution", color="black")
    ax.plot(people, guess, "s--", label="Approximation", color="tab:blue")
    ax.fill_between(
        people,
        lower,
        upper,
        alpha=0.3,
        label="99% CI (Monte Carlo)",
        color="tab:orange",
    )
    ax.set_xlabel("Number of people")
    ax.set_ylabel("Probability of consecutive birthdays")
    ax.set_title("Consecutive birthdays probability")
    ax.legend()
    ax.grid(visible=True, alpha=0.3)
    fig.tight_layout()
    fig.savefig(output, dpi=150)
    print(f"Plot saved to {output}")
    return output


def main() -> bool:
    _ = plot_comparison()
    return True


def cli() -> None:
    parser = argparse.ArgumentParser(
        description="Plot exact vs approximate consecutive birthdays probability.",
    )
    parser.add_argument(
        "--max-people",
        type=int,
        default=17,
        help="Maximum number of people (default: 17).",
    )
    parser.add_argument(
        "--iter",
        type=int,
        default=200_000,
        help="Monte Carlo iterations per point (default: 200000).",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="comparison.png",
        help="Output image path (default: comparison.png).",
    )
    args = parser.parse_args()
    plot_comparison(args.max_people, args.iter, args.output)


if __name__ == "__main__":
    cli()
