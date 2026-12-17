"""Exact oriented cut-size weights for uniformly labelled unrooted trees."""
from dataclasses import dataclass
from math import comb
from collections.abc import Iterable


def split_weight(size: int, first: int) -> int:
    """Number of oriented edge cuts whose first component has first vertices."""
    if not isinstance(size,int) or not isinstance(first,int):
        raise TypeError("size and first must be integers")
    if not 1 <= first < size:
        raise ValueError("a cut has two nonempty sides")
    other = size - first
    return comb(size, first) * first**(first-1) * other**(other-1)


def total_weight(size: int) -> int:
    """All oriented edge cuts across all trees of the given size."""
    if not isinstance(size,int):
        raise TypeError("size must be an integer")
    if size < 2:
        raise ValueError("a cut requires at least two vertices")
    return 2 * (size-1) * size**(size-2)


@dataclass(frozen=True)
class Bounds:
    """Inclusive bounds for a nonnegative rational score, in units of 1/scale."""
    lower: int
    upper: int
    scale: int

    def proves_at_least(self, numerator: int, denominator: int = 1) -> bool:
        """A sufficient check, not a negative decision when False."""
        if denominator <= 0:
            raise ValueError("denominator must be positive")
        return self.lower * denominator >= self.scale * numerator

    def proves_below(self, numerator: int, denominator: int = 1) -> bool:
        """A sufficient strict upper-bound check, not an exact comparison."""
        if denominator <= 0:
            raise ValueError("denominator must be positive")
        return self.upper * denominator < self.scale * numerator


def score_bounds(size: int, first_sizes: Iterable[int], *, scale: int = 10**9,
                 multiplier: int = 1) -> Bounds:
    """Sum selected normalized weights with downward/upward integer rounding."""
    total = total_weight(size)
    if not isinstance(scale, int) or not isinstance(multiplier, int):
        raise TypeError("scale and multiplier must be integers")
    if scale <= 0 or multiplier < 0:
        raise ValueError("need a positive scale and nonnegative multiplier")
    lower = upper = 0
    for first in sorted(set(first_sizes)):
        q, r = divmod(scale * multiplier * split_weight(size, first), total)
        lower += q
        upper += q + bool(r)
    return Bounds(lower, upper, scale)
