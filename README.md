# Consecutive birthdays probability

[![Build status][Build image]][Build]
[![Code coverage][Codecov image]][Codecov]

  [Build]: <https://github.com/woctezuma/Consecutive-birthdays-probability/actions>
  [Build image]: <https://github.com/woctezuma/Consecutive-birthdays-probability/workflows/Python package/badge.svg?branch=master>

  [PyUp]: https://pyup.io/repos/github/woctezuma/Consecutive-birthdays-probability/
  [Dependency image]: https://pyup.io/repos/github/woctezuma/Consecutive-birthdays-probability/shield.svg
  [Python3 image]: https://pyup.io/repos/github/woctezuma/Consecutive-birthdays-probability/python-3-shield.svg

  [Codecov]: https://codecov.io/gh/woctezuma/Consecutive-birthdays-probability
  [Codecov image]: https://codecov.io/gh/woctezuma/Consecutive-birthdays-probability/branch/master/graph/badge.svg

## Usage

Requires Python 3.11+ (tested on 3.11, 3.12, 3.13, and 3.15). Install dependencies:

```bash
pip install -r requirements.txt
```

Compute the exact probability and the approximation for a given number of people:

```bash
python get_solution.py --people 23
```

Or sweep the default range (1-33 people):

```bash
python get_solution.py
```

> Note: the exact formula involves huge alternating terms and raises `OverflowError` for 34 people or more,
> so the default sweep stops at 33 people.

Run the Monte Carlo simulation to get a 99%-confidence interval:

```bash
python get_confidence_interval.py --people 23 --iter 1000000
```

Generate a comparison plot (exact vs approximation vs simulation):

```bash
python plot_comparison.py --max-people 17 --iter 200000 --output comparison.png
```

Run the tests:

```bash
pytest tests.py
```

## Theory

Let n be a number of people. At least two of them may be born on the same day of the year with probability:

> 1 − ∏_{i=0}^{n−1} (365−i)/365

But what is the probability that at least two of them are born on two consecutive days of the year (considering December
31st and January 1st also consecutive)? Simulating pseudo-random integers with Python, we get a 99%-confidence interval
for any number of people. It seems a good approximation is:

> (1 − (n−1)(2×365+n−1)) × (1 − ∏_{i=0}^{n−1} (365−2*i)/365)

Here is the correct formula:

> 1 − ∑_{k=1}^{n} 1/((365^(n−k))*k) × (∏_{i=1}^{k−1} (365−(k+i))/(365×i)) × (∑_{j=0}^{k−1}(−1)^j C_j^k (k−j)^n)

An explanation can be found [here](http://math.stackexchange.com/questions/18268/consecutive-birthdays-probability/18363#18363).
