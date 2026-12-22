import random
from fractions import Fraction
rng = random.Random(20116)
for _ in range(5000):
    M = Fraction(rng.randint(50, 2000), 1); e = Fraction(rng.randint(30, 95), 100)
    c0 = Fraction(rng.randint(10, 50), 100); c1 = c0 + Fraction(rng.randint(1, 49), 100)
    assert M * (1 - e * c0) - M * (1 - e * c1) == M * e * (c1 - c0) > 0
    B = Fraction(rng.randint(1000, 20000), 1); p1 = Fraction(rng.randint(20, 100), 1); p0 = p1 + Fraction(rng.randint(10, 250), 1)
    assert B / p1 - B / p0 == (B * (p0 - p1)) / (p0 * p1) > 0
assert Fraction(10000, 100) - Fraction(10000, 250) == 60
print("HLTH-20116 VERIFY_ALL_PASS (5000 trials)")
