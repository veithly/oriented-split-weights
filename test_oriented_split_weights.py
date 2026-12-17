from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb
import random
import unittest

from oriented_split_weights import split_weight, total_weight, score_bounds


def decode(n, seq):
    degree = [1+seq.count(x) for x in range(n)]
    edges = []
    for x in seq:
        a = degree.index(1)
        edges.append((a,x))
        degree[a] -= 1
        degree[x] -= 1
    edges.append(tuple(a for a in range(n) if degree[a] == 1))
    return edges


def explicit_counts(n):
    ans = Counter()
    for seq in product(range(n), repeat=n-2):
        edges = decode(n,seq)
        for chosen, (a, b) in enumerate(edges):
            comp = {a}
            for _ in range(n):
                for k, (x, y) in enumerate(edges):
                    if k == chosen:
                        continue
                    if x in comp:
                        comp.add(y)
                    if y in comp:
                        comp.add(x)
            assert b not in comp
            ans[len(comp)] += 1
            ans[n-len(comp)] += 1
    return ans


class Tests(unittest.TestCase):
    def test_all_small_trees(self):
        for n in range(2,7):
            ex = explicit_counts(n)
            self.assertEqual(dict(ex), {t:split_weight(n,t) for t in range(1,n)})
            self.assertEqual(sum(ex.values()),total_weight(n))

    def test_seeded_fraction_bounds(self):
        rng=random.Random(738119)
        for _ in range(700):
            n=rng.randrange(2,90)
            sel=[rng.randrange(1,n) for _ in range(rng.randrange(0,80))]
            s=rng.randrange(1,10**7)
            a=rng.randrange(0,91)
            actual=Fraction(sum(comb(n,t)*t**(t-1)*(n-t)**(n-t-1)
                                for t in set(sel))*a,total_weight(n))
            b=score_bounds(n,sel,scale=s,multiplier=a)
            self.assertLessEqual(Fraction(b.lower,s),actual)
            self.assertGreaterEqual(Fraction(b.upper,s),actual)
            self.assertLessEqual(b.upper-b.lower,len(set(sel)))
            p=Fraction(rng.randrange(0,201),rng.randrange(1,12))
            if b.proves_at_least(p.numerator,p.denominator):
                self.assertGreaterEqual(actual,p)
            if b.proves_below(p.numerator,p.denominator):
                self.assertLess(actual,p)

    def test_symmetry(self):
        for n in range(2,75):
            for t in range(1,n):
                self.assertEqual(split_weight(n,t),split_weight(n,n-t))

    def test_empty_and_zero(self):
        self.assertEqual(score_bounds(5,[]).upper,0)
        self.assertEqual(score_bounds(5,[2,3],multiplier=0).upper,0)
        self.assertEqual(score_bounds(5,[2,2]),score_bounds(5,[2]))

    def test_domain(self):
        for args in ((1,1),(2,0),(4,4)):
            with self.assertRaises(ValueError):
                split_weight(*args)
        with self.assertRaises(TypeError):
            split_weight(4,"2")
        with self.assertRaises(ValueError):
            total_weight(1)
        with self.assertRaises(ValueError):
            score_bounds(4,[1],scale=0)
        with self.assertRaises(ValueError):
            score_bounds(4,[1],multiplier=-1)
        with self.assertRaises(ValueError):
            score_bounds(4,[1]).proves_below(2,0)
