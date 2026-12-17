# Oriented Split Weights

Count oriented edge cuts in uniformly labelled trees by the size of the
first component. Compute exact integer score bounds for any selected set of
component sizes, without floating-point error.

    >>> from oriented_split_weights import split_weight, total_weight, score_bounds
    >>> [split_weight(4, t) for t in (1, 2, 3)]
    [36, 24, 36]
    >>> total_weight(4)
    96
    >>> b = score_bounds(4, [1, 3], scale=100)
    >>> (b.lower, b.upper)
    (74, 76)
    >>> b.proves_at_least(7, 10), b.proves_below(4, 5)
    (True, True)

There are `choose(n,t)` choices for the first set of vertices. Choose a
tree and a distinguished vertex on both sides, then join those vertices.
Cayley’s count for rooted labelled trees yields `t^(t-1) (n-t)^(n-t-1)`;
both orientations are counted. The total is twice the number of edges
per tree times the number of labelled trees.

Repeated sizes count once. The optional multiplier is applied before
rounding. The two threshold methods certify inequalities only if the
respective directed bounds are decisive. A false return can mean the
interval straddles the threshold. Increase scale or use exact weights in
that case. Exact powers and binomials may be expensive for very large sizes.

Run tests with `python -m unittest -q` and the examples with
`python -m doctest README.md`. Tests independently enumerate labelled
trees from Prüfer sequences through size six. Python 3.10+, standard library
only. MIT license.
