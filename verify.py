#!/usr/bin/env python3
"""Independent verification (Python stdlib only) for the a(9) <= 87178 bound.

1. Checks the four 9-translations exactly (Fraction arithmetic).
2. Brute-force control: DP logic vs subset enumeration on a small variable set.
3. Negative controls: tampered translation is rejected; removing x=9 changes
   small-range coverage.
4. Full independent DP (Python integer bitmasks, different implementation from
   dp_coverage.cpp) proving every m in [87179, 378367] has a representation
   with denominators >= 9 dividing 27720; compares FNV-1a coverage hash with
   the C++ program's output c13fb05187ade5d1.
"""
from fractions import Fraction
import itertools, sys, time

N = 27720
B = 378367
L = 87178
EXPECTED_FNV = 0xc13fb05187ade5d1

TRANSLATIONS = [
    [9, 10, 11, 15, 21, 33, 45, 55, 77],
    [9, 11, 14, 15, 21, 33, 35, 45, 55, 77],
    [10, 11, 13, 15, 21, 33, 39, 45, 55, 77, 117],
    [11, 13, 14, 15, 21, 33, 35, 39, 45, 55, 77, 117],
]

def check_translation(Y):
    assert len(set(Y)) == len(Y), "not distinct"
    assert min(Y) >= 9
    assert sum(Fraction(1, y) for y in Y) == Fraction(1, 2), "reciprocal sum"
    # disjointness from {2x : x >= 9}: every y is < 18 or odd
    assert all(y < 18 or y % 2 == 1 for y in Y), "collision condition"
    return sum(y * y for y in Y)

def dp_coverage(xs, bound):
    """Bitmask of attainable sums of squares with sum N/x = N, x in xs."""
    dp = [0] * (N + 1)
    dp[0] = 1
    mask = (1 << (bound + 1)) - 1
    for x in xs:
        assert N % x == 0
        w = N // x
        s = x * x
        for r in range(N - w, -1, -1):
            if dp[r]:
                dp[r + w] |= (dp[r] << s) & mask
    return dp[N]

def fnv1a(cov, bound):
    h = 14695981039346656037
    data = cov.to_bytes((bound + 8) // 8, "little")
    for byte in range(bound // 8 + 1):
        h ^= data[byte]
        h = (h * 1099511628211) & ((1 << 64) - 1)
    return h

def main():
    shifts = [check_translation(Y) for Y in TRANSLATIONS]
    assert shifts == [13036, 14357, 28334, 29655], shifts
    assert sorted(s % 4 for s in shifts) == [0, 1, 2, 3]
    assert 4 * L + max(shifts) == B
    print("translations OK, shifts", shifts)

    # Negative control: tampered translation must be rejected.
    bad = TRANSLATIONS[0][:-1] + [78]
    try:
        check_translation(bad)
        raise SystemExit("FAIL: tampered translation accepted")
    except AssertionError:
        print("negative control OK: tampered translation rejected")

    # Brute-force control on a small variable set containing a representation:
    # Y0 (reciprocal sum 1/2) union Z (reciprocal sum 1/2, disjoint from Y0),
    # giving a 9-representation of 13036 + 13437 = 26473.
    Y0 = TRANSLATIONS[0]
    Z = [12, 14, 18, 20, 22, 24, 30, 35, 36, 40, 44, 66]
    assert not set(Y0) & set(Z)
    assert sum(Fraction(1, z) for z in Z) == Fraction(1, 2)
    xs_small = sorted(set(Y0) | set(Z))
    bound_small = sum(x * x for x in xs_small)
    brute = 0
    def dfs(i, r, s):
        nonlocal brute
        if r == N:
            brute |= 1 << s
            return
        if i == len(xs_small) or r > N:
            return
        dfs(i + 1, r, s)
        dfs(i + 1, r + N // xs_small[i], s + xs_small[i] ** 2)
    dfs(0, 0, 0)
    cov_small = dp_coverage(xs_small, bound_small)
    assert cov_small == brute, "DP != brute force on small set"
    assert (cov_small >> 26473) & 1, "known representation 26473 missing"
    print("brute-force control OK: DP matches subset enumeration,",
          bin(brute).count("1"), "covered values")

    # Negative control: removing x=9 changes coverage in a small range.
    xs_20k = [x for x in range(9, 142) if N % x == 0]
    cov_with = dp_coverage(xs_20k, 20000)
    cov_without = dp_coverage([x for x in xs_20k if x != 9], 20000)
    assert cov_with != cov_without
    print("negative control OK: removing x=9 changes coverage")

    # Full independent DP.
    xs = [x for x in range(9, int(B ** 0.5) + 1) if N % x == 0]
    assert len(xs) == 60, len(xs)
    t0 = time.time()
    cov = dp_coverage(xs, B)
    gaps = [m for m in range(L + 1, B + 1) if not (cov >> m) & 1]
    last_gap = max(m for m in range(B + 1) if not (cov >> m) & 1)
    h = fnv1a(cov, B)
    print(f"full DP: vars={len(xs)} gaps_from_{L+1}={len(gaps)} "
          f"last_gap={last_gap} fnv1a={h:016x} time={time.time()-t0:.1f}s")
    assert gaps == []
    assert last_gap == L
    assert h == EXPECTED_FNV, hex(h)
    print("PASS: every m in [87179, 378367] is 9-representable "
          "(denominators dividing 27720); hash matches C++ DP")
    return 0

if __name__ == "__main__":
    sys.exit(main())
